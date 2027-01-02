from pathlib import Path
import csv,json
def text(p):return Path(p).read_text(encoding='utf8')
def dump(p,o):Path(p).write_text(json.dumps(o,ensure_ascii=False),encoding='utf8')
d=json.loads(text('page.html').split('const D=')[1].splitlines()[0].rstrip(';'))
keys='patterns principles camera taxonomy motion combinations methods'.split()
db={k:d[k] for k in keys}
dump('base.json',db)
cards=[]
def put(i,g,title,act,proof,risk,path):
 cards.append(dict(id=i,g=g,title=title,act=act,proof=proof,risk=risk,path=path))
for k in keys:
 for a in db[k]:
  def pick(s):return next((a[n] for n in s.split() if a.get(n)),'')
  put(a['id'],'镜头',pick('title name zh') or a['id'],pick('camera rule use method sequence effect definition'),pick('condition check goal purpose relation when information')+' '+','.join(x['id'] for x in a.get('refs',[])),pick('failure risk confusion confuse cost'),'reports/TASK_003/KNOWLEDGE_LIBRARY.html#'+a['id'])
for n in range(1,11):
 s=f'{n:03}';case=json.loads(text('source/cases/'+s+'/cards.json'))
 for a in case['cards']:put(a['id'],'影视',a['question'],a['sequence'],case['source']+' · '+a['evidence_and_conditions'],a['tradeoff'],f'cases/{s}/cards.json')
for group,code,prefix,file,cols in [
 ('战术','005H','H','rounds',['单元','行动 应对','起格 止格 条件','结果 后续影响']),
 ('时间','005I','I','cases',['标题','剪辑建议','证据格','读法']),
 ('空间','005J','J','map',['单元','空间参照','起格 止格','']),
 ('特效','005K','K','effects',['招式','建议','接触 余波','读取']),
 ('表演','005L','L','acting_cases',['标题','表演 声音','人物 参考格 可见','解释']),
 ('伏笔','005M','M-','threads',['线索','建议','格号链','观察']),
 ('分镜','005N','N','N_rules',['目标','行动 摄影 衔接','前置 原作类比','代价 失效条件']),
 ('体育','006A','S','nodes',['title','application','ids observed','interpretation'])]:
 path=f'reports/TASK_{code}/{file}.csv'
 for j,a in enumerate(csv.DictReader(open('source/'+path,encoding='utf-8-sig')),1):
  put(f'{prefix}{j:02}',group,*[' · '.join(a[n] for n in s.split() if a[n]) for s in cols],path)
for i,title,act,proof,risk,file in [
('005G','翻页藏答案','让提问停在翻页前，把答案留在下一张纸。','第 01 节，卷内 97 次翻页。','跨中缝仍可能被提前看见。','TASK_005G.md'),
('005N5','局部改稿与联查','标明每格依赖哪些先前姿态，仅重画失败格，复核受牵连格。','第 5 格换姿势会影响第 8 格。','改变拳路时需重新判定裂纹的依赖关系。','annotations.json'),
('007B','高速镜头前后复看','退到候选切点前看短插镜，闪光后追到稳定表情。','六段视频中两种方法各靠近 23 个标记中的 12 个。','靠近关键帧无法证明读懂了动机。','TASK_007B.html'),
('007C','观众先知或延迟揭示','让两者同框，观众可以先发现落后者。先看回头者的脸则可延迟揭示。','三版同一动作。','晚揭示会丢掉原先同行的关系。','TASK_007C.html'),
('007D','第一步之前回全景','退步前先让观众重新看清两个人的静止距离。','第 100 帧回到全景，约第 107 帧起步。','切得过早会牺牲反应。','README.md'),
('007E','喜剧中的假装好意','被发现后，手的改向与两人眼神同时可见。','第 102–153 帧双人版多保留 52 帧同框。','单人反应更醒目，代价是另一人的迟疑出画。','README.md')]:
 put(i,'试验' if i.startswith('007') else '分镜',title,act,proof,risk,'reports/TASK_'+i+'/'+file)
assert len(set(a['id'] for a in cards))==len(cards)
print(len(cards),[(a['id'],a['act']) for a in cards if not a['act'] or not isinstance(a['act'],str)][:10])
dump('cards.json',cards)
