"""Build the report reader and a bounded, portable review archive."""
from pathlib import Path
import html,re,zipfile
here=Path(__file__).resolve().parent
root=here.parents[1]
book=root/'reports/TASK_003'
def read(p):return p.read_text(encoding='utf8')
def block(t):
    s=[]
    table=False
    for l in t.splitlines():
        l=html.escape(l.strip())
        if l.startswith('|'):
            if not table:s.append('<div class="scroll"><table>')
            table=True
            if not re.fullmatch(r'[|\-: ]+',l):s.append('<tr>'+''.join('<td>'+a+'</td>' for a in l.strip('|').split('|'))+'</tr>')
            continue
        if table:s.append('</table></div>')
        table=False
        if not l:continue
        l=re.sub(r'\[([^]]+)\]\((https://[^)]+)\)',r'<a href="\2">\1</a>',l)
        if l.startswith('# '):s.append('<h2>'+l[2:]+'</h2>')
        elif l.startswith('## '):s.append('<h3>'+l[3:]+'</h3>')
        else:s.append('<p>'+l+'</p>')
    if table:s.append('</table></div>')
    return ''.join(s)
names='FINAL_REPORT CINESCALE_INTEGRATION SCALE_KNOWLEDGE_REVIEW CAMERA_SCALE_INTEGRATION MULTI_SHOT_DESIGN_METHOD CREATIVE_VALIDATION EXISTING_CASE_REVIEW'.split()
labels='交付结论 数据复算 景别与节奏 机位选择 设计步骤 分镜验证 旧例复核'.split()
nav=''.join(f'<a class="chip" href="#{k}">{v}</a>' for k,v in zip(names,labels))
body=''.join(f'<section id="{k}">{block(read(book/(k+".md")))}<a href="#top">返回目录 ↑</a></section>' for k in names)
page=f'''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Shot Atlas · 景别与时间</title><style>{read(here/'style.css')}
body{{max-width:1110px}}section{{padding:clamp(16px,3vw,40px)}}h3{{color:#ffc07e;margin-top:23px}}tr:first-child{{color:#90e1cc}}p{{margin:14px 0}}.hero a{{display:block}}.hero a:hover{{background:#22383c}}</style>
<header id="top"><b>SHOT ATLAS　/　TASK 003</b><small>FILM V2.2　·　CINESCALE V1</small></header>
<h1>回到同一个画框，多看见了什么？</h1><p>110 部影片的尺度记录　/　35 条运镜关联　/　13 组分镜实验</p>
<div class="pair hero"><a class="chip" href="KNOWLEDGE_LIBRARY.html"><h2>01　景别与运镜 ↗</h2><p>按目的查拍法，比较 18 种组合。</p></a>
<a class="chip" href="CREATIVE_APPLICATION_TEST.html"><h2>02　同题分镜 ↗</h2><p>看门将扑球、手影反转与 12 秒连续调度。</p></a></div><nav>{nav}</nav>{body}</html>'''
(book/'index.html').write_text(page,encoding='utf8')
paths=[root/k for k in ['METHOD.md','FILM.md','templates/analysis.md','templates/film.md']]
for d in (book,here,root/'knowledge/scale',root/'knowledge/camera'):
    paths.extend(p for p in d.iterdir() if p.is_file() and p.suffix in {'.md','.json','.html','.py','.txt','.js','.cjs','.css'})
dest=root/'TASK_003_REVIEW.zip'
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED) as z:
    z.writestr('index.html','<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=reports/TASK_003/index.html"><a href="reports/TASK_003/index.html">进入 Shot Atlas 评审包</a>')
    z.writestr('README.txt','解压完整目录，双击 index.html。七篇报告已嵌入研究入口。两个应用各自内嵌脚本与数据。未含外部数据集、历史页面、原视频、完整缓存与测试环境。方法文档中的历史项目链接仅供仓库定位。')
    for p in sorted(paths):z.write(p,p.relative_to(root).as_posix())
with zipfile.ZipFile(dest) as z:
    assert z.testzip() is None
    assert all(not k.startswith(('datasets/','outputs/','.venv/')) for k in z.namelist())
    print(len(z.namelist()),dest,dest.stat().st_size)
