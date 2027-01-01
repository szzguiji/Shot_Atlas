"""Shot Atlas · local, offline film preparation. Python 3.9+ and FFmpeg."""
import argparse
import array
import camera
import bisect
import base64
import csv
import json
import math
import motion as screening
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
VIDEO = ['-map', '0:V:0', '-an', '-sn', '-dn']
SCALE = 'settb=AVTB,scale=320:-2:flags=fast_bilinear,format=yuv420p'


def binary(name):
    local = HERE / (name + ('.exe' if sys.platform == 'win32' else ''))
    exe = str(local) if local.exists() else shutil.which(name)
    if not exe:
        packaged = Path(sys.prefix)/'Lib/site-packages/ffmpeg/binaries/bin'/(name+'.exe')
        if packaged.is_file():
            return str(packaged)
        if name=='ffmpeg':
            try:
                import imageio_ffmpeg
                return imageio_ffmpeg.get_ffmpeg_exe()
            except ImportError:
                pass
        raise ValueError(f'找不到 {name}，请放入 film 目录或加入 PATH')
    return exe


def run(src, *args, cwd=None, before=()):
    cmd = [binary('ffmpeg'), '-nostdin', '-hide_banner', '-loglevel', 'error',
           '-y', *before, '-i', str(src), *args]
    subprocess.run(cmd, cwd=cwd, check=True)


def probe(src):
    return json.loads(subprocess.check_output([
        binary('ffprobe'), '-v', 'error', '-show_streams', '-show_format',
        '-of', 'json', str(src)]))


def dump(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding='utf8')


def write_csv(path, header, rows):
    with path.open('w', newline='', encoding='utf-8-sig') as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def metadata(path):
    row = {}
    with path.open(encoding='utf8') as f:
        for line in f:
            if line.startswith('frame:'):
                if row:
                    yield row
                m = re.match(r'frame:\s*(\d+)\s+pts:\s*(-?\d+)', line)
                if not m:
                    raise ValueError('视频时间戳无法解析')
                row = {'frame': int(m[1]), 't': int(m[2]) / 1000000}
            elif line.startswith('lavfi.'):
                key, value = line.strip().split('=', 1)
                row[key.rsplit('.', 1)[-1]] = float(value)
    if row:
        yield row


def detect(src, tmp, threshold):
    run(src, '-filter_complex', '[0:V:0]'+SCALE+
        ',scdet,metadata=print:file=change.txt,split=2[a][b];'
        '[a]scale=48:28:flags=area,format=gray[small];'
        '[b]scale=128:72:flags=area,format=gray[track]',
        '-map','[small]','-threads','1','-fps_mode','passthrough','-f','rawvideo','small.raw',
        '-map','[track]','-threads','1','-fps_mode','passthrough','-f','rawvideo','track.raw',cwd=tmp)
    pts, cuts, motion, scores = [], [], {}, []
    for r in metadata(tmp / 'change.txt'):
        t = max(0, r['t'])
        if pts and t < pts[-1]:
            raise ValueError('视频时间戳倒退，建议先转为连续时间轴的 MP4')
        if not pts or (r['score'] >= threshold and t > pts[-1]):
            cuts.append((len(pts), r['score']))
        scores.append((r["mafd"],r["score"]))
        pts.append(t)
        pair = motion.setdefault(int(t), [0, 0])
        pair[0] += r['mafd']
        pair[1] += 1
    if not pts:
        raise ValueError('没有可读取的视频帧')
    return pts, cuts, scores, {s: round(a/n, 3) for s, (a, n) in motion.items()}


def plan(pts, cuts, end, gap):
    import bisect
    frames, shots = [], []
    for i, (n, score) in enumerate(cuts):
        stop = cuts[i+1][0] if i+1 < len(cuts) else len(pts)
        a, b = pts[n], pts[stop] if stop < len(pts) else end
        count = max(1, math.ceil((b-a)/gap))
        picks = set()
        for j in range(count):
            mid = a + (j + .5) * (b-a) / count
            idx = bisect.bisect_left(pts, mid, n, stop)
            if idx == stop or (idx > n and mid-pts[idx-1] <= pts[idx]-mid):
                idx -= 1
            picks.add(idx)
        shots.append([i+1, a, b, round(b-a, 6), n, stop, score, len(picks)])
        frames.extend((f, i+1) for f in sorted(picks))
    return shots, frames


def select_expr(indices):
    # Balanced conditional keeps the per-frame cost logarithmic on long films.
    if len(indices) == 1:
        return f'eq(n,{indices[0]})'
    mid = len(indices)//2
    return f'if(lt(n,{indices[mid]}),{select_expr(indices[:mid])},{select_expr(indices[mid:])})'


def thumbnails(src, tmp, pts, picks):
    expr = select_expr([n for n, _ in picks])
    vf = f"settb=AVTB,select='{expr}'," + SCALE + ',signalstats,metadata=print:file=color.txt'
    (tmp / 'choose.txt').write_text(vf, encoding='ascii')
    run(src, *VIDEO, '-filter_script:v', 'choose.txt', '-fps_mode', 'passthrough',
        '-q:v', '5', '-threads', '2', '%06d.jpg', cwd=tmp)
    colors = list(metadata(tmp / 'color.txt'))
    if len(colors) != len(picks):
        raise ValueError('代表帧数量不一致，请检查 FFmpeg 日志')
    rows = []
    for i, ((n, shot), r) in enumerate(zip(picks, colors), 1):
        if abs(max(0, r['t']) - pts[n]) > .001:
            raise ValueError('两次解码的时间戳不一致')
        rows.append([i, shot, pts[n], n] + [round(r[k+'AVG'], 2) for k in 'YUV'])
    return rows


def levels(src, tmp, track):
    # Preserve start offsets and fill gaps, then measure 1 s bins.
    run(src, '-map', f'0:a:{track}', '-vn', '-ac', '1', '-af',
        'aresample=8000:async=1:first_pts=0', '-f', 's16le', 'sound.raw', cwd=tmp)
    values = []
    with (tmp / 'sound.raw').open('rb') as f:
        while True:
            data = f.read(16000)
            if not data:
                break
            samples = array.array('h', data)
            if sys.byteorder != 'little':
                samples.byteswap()
            rms = math.sqrt(sum(x*x for x in samples)/len(samples))
            values.append(round(20*math.log10(max(1, rms)/32768), 1))
    return values


def seconds(s):
    h, m, t = s.replace(',', '.').split(':')
    return round(3600*int(h)+60*int(m)+float(t), 3)


def subtitles(src, streams, tmp, side, track):
    if side is None and track is None:
        side = next((src.with_suffix(ext) for ext in ('.srt','.ass','.vtt')
                     if src.with_suffix(ext).is_file()), None)
    if side:
        run(side, '-map', '0:s:0', 'text.srt', cwd=tmp)
        label = side.name
    else:
        if track is None:
            track = next((i for i, s in enumerate(streams) if s['codec_name'] in
                          ('subrip','mov_text','ass','ssa','webvtt','text')), None)
        if track is None:
            return [], '没有可用文本字幕'
        run(src, '-map', f'0:s:{track}', 'text.srt', cwd=tmp)
        label = f'内封字幕 {track}'
    rows = []
    for block in re.split(r'\n\s*\n', (tmp/'text.srt').read_text(encoding='utf-8-sig').strip()):
        lines = block.splitlines()
        if len(lines) >= 3 and '-->' in lines[1]:
            a, _, b = lines[1].split()[:3]
            rows.append([seconds(a), seconds(b), re.sub('<[^>]*>', '', ' '.join(lines[2:]))])
    return sorted(rows), label


def analyze_camera(src, pts, raw, aspect, shots, extra, rules=False):
    import optics
    import trajectory
    trained={}
    if not rules:
        try:
            trained=trajectory.models()
        except (ImportError, OSError, ValueError, AttributeError, EOFError) as exc:
            print(f'本地分类器不可用，改用规则。{exc}',flush=True)
    data=optics.extract(src,pts,raw,binary('ffmpeg'),aspect)
    starts=[r[0] for r in data['rows']]
    results=[]
    for shot,a,b,_,lo,hi,*_ in shots:
        left=bisect.bisect_left(starts,lo)
        right=bisect.bisect_left(starts,hi-1)
        rows=data['rows'][left:right]
        result=trajectory.classify(rows,trained)
        result.update(shot=shot,first=left,stop=right)
        results.append(result)
        if result['axes']:
            candidates=[p for p in result['phases'] if p['axes']]
            peak=max(candidates,key=lambda p:p.get('speed',0)*(p['end']-p['start']))
            for t in [a,peak['start'],peak['end'],pts[hi-1]]:
                extra.setdefault(bisect.bisect_left(pts,t),set()).add('trajectory')
    data.update(shots=results,trained=bool(trained))
    return data


def prepare(src, out, tmp, args):
    info = probe(src)
    streams = info['streams']
    vid = next(s for s in streams if s['codec_type']=='video'
               and not s.get('disposition',{}).get('attached_pic'))
    audio = [s for s in streams if s['codec_type']=='audio']
    subs = [s for s in streams if s['codec_type']=='subtitle']
    print('1/4 逐帧扫描画面变化', flush=True)
    pts, raw, scores, motion = detect(src, tmp, args.threshold)
    step = pts[-1]-pts[-2] if len(pts)>1 else 1/25
    end = round(pts[-1]+max(.001, step), 6)
    if vid.get('duration'):
        known = pts[0]+float(vid['duration'])
        if pts[-1] < known <= end+1:
            end = round(known, 6)
    features, spikes = screening.features(tmp/'small.raw',len(pts))
    (tmp/'small.raw').unlink()
    cuts, extra, events, decisions, profile = screening.analyze(
        pts, raw, scores, features, spikes, args.mode, end)
    shots, base = plan(pts, cuts, end, args.gap)
    print('估计画面轨迹与视野变化',flush=True)
    cam = camera.track(tmp/'track.raw', pts, raw, vid['width']/vid['height'])
    (tmp/'track.raw').unlink()
    seg = camera.segments(cam)
    for start, stop, *_ in seg:
        for t in (start, (start+stop)/2, stop):
            extra.setdefault(bisect.bisect_left(pts,t),set()).add('camera')
    analysis=None
    try:
        analysis=analyze_camera(src,pts,raw,vid['width']/vid['height'],shots,extra,args.rules)
    except ImportError as exc:
        print(f'缺少图像依赖，仅输出基础轨迹。{exc}',flush=True)
    picks = screening.enrich(base,shots,extra)
    print(f'原始变化 {len(raw)-1}，疑似边界 {len(cuts)-1}，瞬变 {len(spikes)}，高变化秒格 {sum(r[-1] for r in profile)}', flush=True)
    print(f'2/4 提取 {len(picks)} 张代表帧，含长段补采', flush=True)
    frames = thumbnails(src, tmp, pts, picks)
    for r in frames:
        n = r[3]
        r.extend(['+'.join(sorted(extra.get(n,()))) or 'base', *features[n][1:]])
    print('3/4 整理字幕与声音', flush=True)
    db = levels(src, tmp, args.audio) if audio else []
    captions, label = subtitles(src, subs, tmp, args.srt, args.sub)
    stats = [[s, motion.get(s), db[s] if s < len(db) else None, *profile[s]] for s in range(math.ceil(end))]
    meta = dict(version='2.2', camera_mode=('local' if analysis['trained'] else 'rules') if analysis else 'basic',
                camera_segments=len(seg), mode=args.mode, raw_changes=len(raw)-1, transients=len(spikes),
                active_seconds=sum(row[-1] for row in profile), name=src.name, width=vid['width'], height=vid['height'],
                avg_fps=vid.get('avg_frame_rate'), duration=end, decoded=len(pts),
                threshold=args.threshold, gap=args.gap, subtitles=label,
                audio=args.audio if audio else None, candidates=len(cuts)-1, images=len(frames))
    out.mkdir(parents=True, exist_ok=True)
    dump(out/'film.json', meta)
    if analysis:
        dump(out/'camera_v22.json',analysis)
    write_csv(out/'camera.csv',camera.HEADER,cam)
    dump(out/'camera_segments.json',dict(columns=['start_s','end_s','image_pattern','dx_sum_pct',
         'dy_sum_pct','scale_net_pct','roll_sum_deg','max_speed_pct_s'],segments=seg))
    # Merge nearby high-change seconds. Split at 20 seconds for handy review.
    ranges = []
    for sec, row in enumerate(profile):
        if row[-1]:
            if ranges and ranges[-1][1] >= sec and sec-ranges[-1][0] < 20:
                ranges[-1][1] = min(end,sec+1)
            else:
                ranges.append([sec,min(end,sec+1)])
    dump(out/'action_ranges.json',dict(name=src.name,audio=meta['audio'],ranges=ranges))
    write_csv(out/'changes.csv',['frame','time_s','score','classification'],decisions)
    write_csv(out/'events.csv',['event','kind','first_frame','end_exclusive','start_s','end_s',
        'strip_first','strip_end_exclusive','strip_start_s','strip_end_s'],events)
    write_csv(out/'motion.csv',['frame','time_s','mafd','score','mean_gray','changed_fraction',
        'cx','cy','dx','dy','tiles'],([i,t,*scores[i],*features[i]] for i,t in enumerate(pts)))
    write_csv(out/'shots.csv', ['id','start_s','end_s','duration_s','first_frame','end_exclusive','score','samples'], shots)
    write_csv(out/'frames.csv', ['image','shot','time_s','frame','Y','U','V','sampling','changed_fraction','cx','cy','dx','dy','tiles'], frames)
    write_csv(out/'seconds.csv', ['second','mean_frame_change','mono_rms_dbfs','boundaries','active_frames','shift_frames','high_change'], stats)
    write_csv(out/'subtitles.csv', ['start_s','end_s','text'], captions)
    print('4/4 生成离线看片页和 AI 资料包', flush=True)
    render(out, tmp, meta, shots, frames, stats, captions, events, cam, seg,analysis)
    print(out/'index.html', flush=True)


def render(out, tmp, meta, shots, frames, stats, captions, events, cam, seg,analysis=None):
    # Large inline galleries exhaust browser memory before the first page.
    external = len(frames)>2400
    if external:
        (out/'thumbs').mkdir(exist_ok=True)
    data = dict(external=external, meta=meta, shots=shots, frames=frames, stats=stats, captions=captions, events=events, cam=cam, seg=seg, trajectory=analysis)
    head, tail = (HERE/'viewer.html').read_text(encoding='utf8').split('/*DATA*/')
    with (out/'index.html').open('w', encoding='utf8') as page:
        page.write(head)
        page.write('const data=' + json.dumps(data, ensure_ascii=False).replace('<', r'\u003c') + ';\n')
        page.write('const photos=[\n')
        for i, *_ in frames:
            if external:
                shutil.copyfile(tmp/f'{i:06d}.jpg',out/'thumbs'/f'{i:06d}.jpg')
                continue
            jpg = (tmp/f'{i:06d}.jpg').read_bytes()
            page.write('"' + base64.b64encode(jpg).decode() + '",\n')
        page.write('];\n' + tail)
    with zipfile.ZipFile(out/'review.zip', 'w', zipfile.ZIP_DEFLATED) as z:
        if analysis:
            z.write(out/'camera_v22.json','camera_v22.json')
        for name in ['film.json','shots.csv','frames.csv','seconds.csv','subtitles.csv','motion.csv','changes.csv','events.csv','camera.csv','camera_segments.json','action_ranges.json']:
            z.write(out/name, name)
        z.write(HERE/'REVIEW.md', 'REVIEW.md')
        for i, _, t, *_ in frames:
            z.write(tmp/f'{i:06d}.jpg', f'part_{int(t//600)+1:03d}/{i:06d}_{t:010.3f}s.jpg')


def export(src, out, requests, track):
    out.mkdir(parents=True, exist_ok=True)
    manifest = []
    for i, pair in enumerate(requests, 1):
        a, b = map(float, pair)
        if not (math.isfinite(b) and 0 <= a < b):
            raise ValueError('请检查片段起止秒数')
        name = f'clip_{i:03d}_{a:.3f}-{b:.3f}.mp4'
        run(src, '-t', str(b-a), '-map', '0:V:0', '-map', f'0:a:{track}?',
            '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18',
            '-vf', 'pad=ceil(iw/2)*2:ceil(ih/2)*2', '-pix_fmt', 'yuv420p',
            '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', str(out/name),
            before=['-ss', str(a)])
        if not any(s['codec_type']=='video' for s in probe(out/name)['streams']):
            raise ValueError('片段超出可用视频范围')
        manifest.append([name, a, b])
        print(out/name)
    write_csv(out/'clips.csv', ['file','source_start_s','source_end_s'], manifest)


def main():
    p = argparse.ArgumentParser(description='Shot Atlas · 电影预处理')
    p.add_argument('source', nargs='?', type=Path)
    p.add_argument('-o','--out', type=Path)
    p.add_argument('--mode',choices=('mixed','general','action'),default='mixed')
    p.add_argument('--threshold', type=float, default=8)
    p.add_argument('--gap', type=float, default=5)
    p.add_argument('--audio', type=int, default=0)
    p.add_argument('--rules',action='store_true',help='不加载分类器，使用本地几何规则')
    sub = p.add_mutually_exclusive_group()
    sub.add_argument('--srt', type=Path)
    sub.add_argument('--sub', type=int)
    action = p.add_mutually_exclusive_group()
    action.add_argument('--clip', nargs=2, type=float, action='append')
    action.add_argument('--ranges', type=Path)
    args = p.parse_args()
    if not args.source:
        from tkinter import Tk, filedialog
        root = Tk()
        root.withdraw()
        selected = filedialog.askopenfilename(title='选择电影或看片页导出的 JSON')
        root.destroy()
        if not selected:
            return
        args.source = Path(selected)
    if args.source.suffix.lower()=='.json' and not args.ranges:
        args.ranges = args.source
        from tkinter import Tk, filedialog
        root = Tk()
        root.withdraw()
        selection = filedialog.askopenfilename(title='选择对应原片')
        root.destroy()
        if not selection:
            return
        args.source = Path(selection)
    src = args.source.resolve(strict=True)
    if not 0 < args.threshold <= 100 or not .1 <= args.gap <= 3600:
        p.error('阈值取 (0,100]，补采间隔取 0.1 至 3600 秒')
    if args.srt:
        args.srt = args.srt.resolve(strict=True)
    out = (args.out or src.with_name(src.stem + '_AtlasV2_2')).resolve()
    if args.ranges:
        request = json.loads(args.ranges.read_text(encoding='utf-8-sig'))
        args.clip = request['ranges']
        if request.get('name') and request['name'] != src.name:
            p.error('时间单与原片文件名不一致')
        if request.get('audio') is not None:
            args.audio = request['audio']
        if not args.clip:
            p.error('时间单中没有片段')
    if args.clip:
        export(src, out/'clips', args.clip, args.audio)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            prepare(src, out, Path(tmp), args)


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, subprocess.CalledProcessError, StopIteration, KeyError) as exc:
        sys.exit(f'处理失败，请检查输入文件和所选轨道。{exc}')
