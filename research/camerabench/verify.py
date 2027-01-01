"""Read-only integrity checks, plus an ephemeral loopback HTTP smoke test."""
from bench import *
from serve import resources,Handler
from evaluate import freeze
import http.server, urllib.request, urllib.error
from PIL import Image
import zipfile

def check():
    items=read(OUT/'catalog.json')
    assert len(items)==len({r['id'] for r in items})==1071
    assert not set(r['source'] for r in items if r['split']=='dev')&set(r['source'] for r in items if r['split']=='val')
    assert read(REPORT/'evaluation_lock.json')==freeze()
    assert sum(d['frames'] for d in items)==85699
    for d in items:
        i=d['id']
        assert src(i).stat().st_size==d['size']
        with Image.open(OUT/'stills'/(i+'.jpg')) as s:
            s.verify()
        detail=(OUT/'detail'/(i+'.js')).read_text(encoding='utf8')
        key,a,b,p=json.loads(detail.removeprefix('showDetail(').removesuffix(');'))
        assert key==i
        assert len(a['rows'])==len(a['acc'])
        assert len(a['ms'])==len(a['pts'])==len(b['layout'])
        elapsed=0
        for dt,t in zip(a['ms'],a['pts']):
            assert abs(t-elapsed/1000)<.001
            elapsed+=dt
        for raw in [a,b]:
            prev=0
            for row in raw['rows']:
                assert len(row)==len(raw['columns'])
                assert row[0]==prev and row[1]>row[0] and row[2]==a['pts'][prev]
                assert row[3]==a['pts'][row[1]]
                assert (row[5] is None)==(row[4] not in ('fit','identical'))
                prev=row[1]
            assert prev==len(a['ms'])-1
        prev=0
        for phase in p['phases']:
            assert phase['start']==prev and phase['end']>prev
            prev=phase['end']
        assert prev==a['pts'][-1]
    cards=read(REPORT/'CAMERA_MOTION_PATTERNS.json')
    assert len(cards)==len({c['id'] for c in cards})==33
    assert all(len(c['times'])==5 and c['labels']==annotations('dev')[c['id']]['labels'] for c in cards)
    with zipfile.ZipFile(OUT/'film_demo/review.zip') as archive:
        assert archive.testzip() is None and 'camera_v22.json' in archive.namelist()
    print('PASS all assets, PTS, schema, stage spans, grouping, cards, model hashes, ZIP',flush=True)

def service():
    with http.server.ThreadingHTTPServer(('127.0.0.1',0),Handler) as server:
        server.files=resources()
        thread=threading.Thread(target=server.serve_forever,daemon=True)
        thread.start()
        base=f'http://127.0.0.1:{server.server_port}/'
        open_url=urllib.request.build_opener(urllib.request.ProxyHandler({})).open
        try:
            for p in [REPORT/'index.html',REPORT/'atlas.js',OUT/'library.js',OUT/'cards.js',
                      OUT/'detail/ash8vDNcJBs.2.0.js',src('ash8vDNcJBs.2.0')]:
                with open_url(base+p.relative_to(ROOT).as_posix(),timeout=8) as response:
                    assert response.read()==p.read_bytes()
            try:
                open_url(base+'film/film.py',timeout=3)
                raise AssertionError('file outside allowlist')
            except urllib.error.HTTPError as err:
                assert err.code==404
        finally:
            server.shutdown()
    print('PASS HTTP')

if __name__=='__main__':
    check()
    service()
