function director(q,find){
q=q.trim().slice(0,500)
const base=find(q),evidence=[],hit=(label,re)=>{let m=q.match(re);if(m)evidence.push([label,m[0]]);return !!m}
const excuse=hit('已有具体解释',/(因为|为了|原来是|只是想|只是要|是要|好腾出).{1,14}/)
const loss=hit('资源转移',/(?:推|让|留|递|分)给.{1,5}|把.{1,9}(?:盖在|披在|塞给|让给|留给).{1,6}/)
const deny=hit('口头否认',/(?:说|称|道|笑着|摆手|摇头).{0,8}(?:不[重沉累疼痛冷饿怕急烫]|没事|没关系|没[有费]|不着急|不用帮|不在乎|吃饱|不需要|还好|不紧张|能行)/)
const repeat=hit('动作代价',/换了?.{0,5}手|按了?.{0,5}(?:次|遍)|缩进|缩回|发抖|打颤|揉.{0,3}(肩|腕|手)|龇牙|喘气|一瘸一拐|攥紧|握紧|直冒汗|不停地?看|反复|一次又一次/)
const audience=hit('同伴与视线',/哥哥|弟弟|伙伴|同[桌伴]|妹妹|姐姐|朋友|看过来|转身|没人看|背过身|趁.{1,5}不注意/)
const exit=hit('主体已离开',/(?:离开|出门|走后|走远|人走了|不见了|人已走|空无一人)/)
const trace=hit('仍在变化',/还.{0,7}(?:晃|摇|转|滴|亮|响|热|冒气)|余温|没停/)
const unseen=hit('尚未察觉',/没看见|没发现|不知道|浑然不觉|毫无察觉|打盹|蒙在鼓里/)
const hazard=hit('画内风险',/火苗|冒烟|白烟|浓烟|逼近|滑落|失控|漏水/)
const hide=hit('主动避开',/躲到|藏在|转头就跑|躲了起来/)
const deliver=hit('留下信号',/塞在|放在|写下|递出|敲了|送到/)
const obstacle=hit('预期失效',/却.{0,7}(?:干了|熄灭|停了|断了|没水|打不开|消失|没电)/)
const made=hit('改变用途',/折成|改成|做成|剪成|当成/)
let name='保留',why='动作不足以确定内心。',other='可能只是日常习惯。',test='保留前因和动作后果，先不加情绪特写。',ids=[],route=''
function set(...args){[name,why,other,test,ids,route]=args}
const people=/哥哥|弟弟|姐姐|妹妹|妈妈|爸爸|姐姐|他|她|小孩|孩子|爷爷|奶奶/g
const speaker=q.split(/说|称|道/)[0].match(people)?.at(-1)
const subject=q.match(/[，。；,]\s*(哥哥|弟弟|姐姐|妹妹|妈妈|爸爸|他|她|小孩|孩子|爷爷|奶奶)(?:却|又|反而|才|还|正|一直|把|在|换|缩|揉)/)?.[1]
const separate=deny&&repeat&&speaker&&subject&&speaker!==subject
const negated=repeat&&/(?:没有|并未|没|从未|不曾)(?:再|去|一直)?(?:揉|换|缩|按|发抖|喘|反复|握紧)/.test(q)
const weak=/反复检查|反复确认/.test(q)&&/没事|还好/.test(q)
if(separate){why='说话与做动作的可能是两个人，先分别确认。';evidence.push(['主体可能变化',speaker+' → '+subject])}
else if(negated)why='动作被否定，不能拿来证明人物正在掩饰。'
else if(weak)why='反复检查也可能是职责或习惯，缺少和平时不同的表现。'
else if(excuse)why='文本给出了动作的实际理由，不再额外指定隐情。'
else if(hazard&&unseen)set('危险','人物和观众掌握的信息可能不同。','若人物已经察觉，等候也可能出于判断。','让风险在后景发生变化，前景人物继续手里的事。观察第一次停手。',['CP-14','007C'],'危险')
else if(loss&&audience)set('让给对方','可能想照顾同伴，又不想让对方觉得欠情。','也可能真的不需要这件东西。','让赠予者的手在松开前停一下。对方回望时，先移开视线，再松手。',['L11','007E'],'表演')
else if(deny&&repeat)set('掩饰','嘴上的轻松可能掩盖了身体的负担。'+(audience?'试拍给同伴看的轻松。':'还不知道想瞒谁。'),'也可能只是换个更舒服的姿势，或随口安慰自己。',audience?'让身体先泄底。同伴看过来后才恢复轻松，视线移开再松下来。':'让否认和重复动作同框。没有旁观者依据，暂不添加反应镜头。',['L11','007E','007D'],'表演')
else if(exit&&trace)set('缺席','物体仍在动，离开的人可能刚刚还在。','风或机械惯性也能造成同样的变化。','离开前交代人与物的接触。人走后，留在原处看运动慢下来。',['SP-11','S23'],'缺席')
else if(hide&&deliver)set('试探','可能想知道对方的反应，又怕当面看到。','也可能在准备惊喜。','藏好之后保留一个能偷看的缝隙。对方靠近时，是凑近还是缩回？',['CP-29','007C'],'表演')
else if(made&&obstacle)set('反用','已经做好的工具失去了使用条件。','场景也可能只想表现落空。','先等一次没有发生的运动。若想让人物继续行动，保留材料，重新设计用途。',['N13'],'反用')
if(!ids.length&&repeat&&!excuse&&!negated&&!separate&&!weak)other='能看见费力或重复，还缺少刻意隐瞒的依据。'
if((negated||separate||weak||excuse)&&!ids.length){other='保留字面读法。若要主张另一种动机，还需要独立证据。';test='先拍清谁说了什么、谁做了什么，避免剪辑制造错误因果。'}
if(base.constraints.some(s=>s.startsWith("连续")))ids=ids.filter(id=>id!=="007D")
if(base.constraints.some(s=>s.startsWith("定机")))ids=ids.filter(id=>id!=="CP-14")
return {name,why,other,test,ids,route,evidence,original:base.tasks.map(x=>x.name),constraints:base.constraints}
}
if(typeof module!=='undefined')module.exports=director
