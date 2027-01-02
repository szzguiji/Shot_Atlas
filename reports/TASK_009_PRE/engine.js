function createAtlas(base,cards,lines,rank){
const list=Object.values(base).flat(),by=new Map(cards.map(c=>[c.id,c]))
const cues=[
/高速|飞驰|飞快|速度感|冲刺|风驰|拼了命|一闪而过|狂奔|追逐|急速|跑得快|眼花缭乱/,
/痕迹|脚印|鞋印|去向|车辙|往哪|水迹|泥点|留下.*线索/,
/机位固定|固定机位|镜头不动|不动镜头|别动|原地等|留在原地|静止机位|不运镜|不跟拍|锁机/,
/两个人.*近|两人.*近|距离.*近|空隙|一掌宽|间距|挨近|贴近彼此|相拥|靠近对方|越走越近/,
/危险|逼近|身后|背后.*车|刹不住|蒙在鼓里|先[看到瞧发].{0,9}(见|现)|还不知道|毫不知情|火苗|潜伏/,
/投影|斜影|墙上.*人形|剪影|倒影|灯下.*影|影子/,
/局部.*整体|小零件|巨轮|微观|宏观|放宽|拉远|由近及远|完整面貌|全貌/,
/第三[次回下]|两回|前两|一遍又|再三|两遍|又一次|一再|一模一样|相同动作/,
/下一格|漫画|纸的哪|跨页|对开|页末/,
/打法|战斗|对打|反制|反击|挡住|交手|战术|拆招|比武|格挡|防守/,
/破坏|断面|裂纹|崩塌|碎石|破损|弹坑|坍塌/,
/眼神.*身体|不情愿|表演|不愿|发抖|抖动|紧张|假装|掩饰|逞强|心虚|犹豫|恐惧|说谎|撒谎|嘴硬|心事|强装|胆小|颤|装作|心口不一|害怕/,
/庆祝|比赛.*[结束赢]|赢了|比分|散场|终场|赛后|领.*奖|告别|握手|和解|夺冠|余韵/,
/重画|修订|画错|联查|返修|改稿|修改.*格/,
/近景.*全景|回到全景|退步|退回|第一步|回头.*走|切出|往回走/,
/喜剧|滑稽|偷吃|尴尬|好笑|可笑|弄巧成拙|适得其反|搞笑|出糗|闹笑话|临时改变主意/,
/变成|化作|变为|切换世界|时空|视觉转换|无缝|转场|过渡到|匹配剪辑/,
/时限|赶不及|争分夺秒|两地|分秒|最后几秒|来不及|同时发生|限时|时间.*不够|只剩.*秒|赶末班/,
/空椅|空位|等不到|没人来|空无一人|没来|无人回应|想念|没上台|空座|遗物|思念/,
/耳朵|铃响|声响|脚步声|声音|噪声|雷声|先声|敲门|音乐|响起|音效/,
/踏上|着地|落地|落下|承重|坠落|支点|升降|高台|高处|跳台|滚向|接住|摔下/,
/利用|反过来|借助|只能用|只能使用|用.{0,10}(赶走|吓退|逃生|脱身)|变废为宝|就地|断路|过河|借力|反败为胜/,
/救|保护|避开|拦下|赶走|挽救|逃生|逃脱|不碎|护住|挡在/,
/打击|一拳|力度|撞击|冲击|落拳|碰撞|命中|接触帧|打中|重击/]
const rules=lines.trim().split('\n').map((line,i)=>{let [name,key,ask,ids,method,risk]=line.split('|');return {name,key,ask,ids:ids.split(' '),method,risk,re:cues[i]}})
if(rules.length!==cues.length||!rules.every(r=>r.ids.every(k=>by.has(k))))throw Error('bad references')
const norm=s=>s.replace(/[，。？！、“”\s]/g,'')
const tokens=s=>{let a=norm(s);return new Set(Array.from(a.slice(1),(_,i)=>a.slice(i,i+2)))}
const corpus=cards.map(c=>tokens([c.title,c.act,c.proof].join(' '))),freq=new Map()
for(let s of corpus)for(let k of s)freq.set(k,(freq.get(k)||0)+1)
function find(input){
let q=input.trim().slice(0,500),exact=by.get(q)||by.get(q.toUpperCase())
if(exact)return {exact:true,tasks:[],hits:[exact],constraints:[],old:[],near:[]}
if(!q)return {tasks:[],hits:[],constraints:[],old:[],near:[]}
let old=rank(base,list,q).slice(0,3).map(([x])=>x.id),constraints=[]
const banSound=/无声|静音|不[要用加].{0,2}音效|不能用声音/.test(q),fixed=!/不要固定机位|不要镜头不动/.test(q)&&/固定机位|机位固定|镜头不动|锁死|不要运镜|禁止运镜|不跟拍/.test(q),one=/一镜到底|不切镜|不能切|不要切/.test(q)
if(banSound)constraints.push('静音：用可见变化承担提示')
if(fixed)constraints.push('定机：先比较演员调度')
if(one)constraints.push('连续：保持同一镜头')
if(/无对白|不说话|无台词/.test(q))constraints.push('不靠台词解释')
const noShade=/(?:别|不要|不能|不用|禁止|避免)(?:再)?(?:使用|用|靠|拍|出现)?(?:影子|投影)/.test(q)
if(noShade)constraints.push('排除投影主方案')
let clean=q.replace(/不要固定机位|不要镜头不动/g," ").replace(/不(?:要|能|需|用|想)|禁止|避免|不许/g,'!').replace(/!(?:再)?(?:高速|追逐|速[度感]+|使用影子|用影子|靠影子|影子|转场|运镜|切镜|打斗|喜剧|声音|音效|跟拍|慢动作|投影|固定机位|镜头不动|靠声音)/g,' ')
let tasks=[]
for(let r of rules){
 let m=clean.match(r.re)?.[0]|| (clean.includes(r.key)?r.key:'')
 if(!m||noShade&&r.name==='投影'||r.name==='声音'&&banSound||r.name==='切回'&&one||r.name==='定机'&&/不要固定机位/.test(q))continue
 let score=2+Math.min(4,m.length)*.2+(r.name==='定机'?-1:0)
 if(r.name==='投影'&&/用.*影|墙上/.test(q)||r.name==='余波'&&/两人|两个人|搭档/.test(q)||r.name==='速度'&&/脸|眉|眼|认得/.test(q)||r.name==='表演'&&/不愿|发抖/.test(q))score+=1
 let method=r.method
 if(one&&r.name==='时限')method='在同一镜头的前后景同时保留两处进展，让距离或时间参照不断变化。'
 if((fixed||one)&&r.name==='放宽')method='让遮挡物离开或让主体后退，在同一画框内交代全貌。'
 if(one&&r.name==='危险')method='让危险从后景进入，等人物转身后再让他靠近镜头。'
 tasks.push({name:r.name,ask:r.ask,cue:m,method,risk:r.risk,score,ids:r.ids})
}
tasks.sort((a,b)=>b.score-a.score)
const blocked=id=>noShade&&['CP-25','009-07'].includes(id)||fixed&&['CP-03','CP-25','CP-12','CP-14','CP-08','CP-26','CP-23','007-06','006-06','SQ-14','006-07'].includes(id)||one&&['007D','I19','SQ-14','007-06','006-07','SQ-15','007B'].includes(id)
let terms=tokens(clean),lex=cards.map((c,i)=>{let score=0;for(let k of terms)if(corpus[i].has(k))score+=Math.log(433/(freq.get(k)+1))*(c.title.includes(k)?2:1)
return [c.id,score]}).filter(([id,v])=>v>=5&&!blocked(id)).sort((a,b)=>b[1]-a[1])
let ids=[],add=id=>{if(id&&!blocked(id)&&!ids.includes(id))ids.push(id)}
for(let a of tasks.slice(0,3))add(a.ids.find(k=>!blocked(k)))
for(let j=0;j<3;j++)for(let a of tasks.slice(0,3))add(a.ids[j])
if(!tasks.length&&lex[0]?.[1]>8)add(lex[0][0])
if(!tasks.length&&!constraints.length)old.forEach(add)
lex.slice(0,3).forEach(x=>add(x[0]))
return {tasks:tasks.slice(0,3).map(a=>({...a,ids:a.ids.filter(x=>!blocked(x))})),constraints,hits:ids.slice(0,6).map(k=>by.get(k)),old,near:lex.slice(0,3).map(x=>x[0])}
}
return {find,rules}
}
if(typeof module!=='undefined')module.exports=createAtlas
