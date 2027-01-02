let find=require('./query.cjs'),infer=require('./infer.js')
let a=['两只麻雀落在露天茶桌上，桌上只剩一小块面包。','她说已经吃过了。等门关上，才把桌上的面包屑捡起来吃。','小鸟假装没看见，偷偷改变主意把面包推回去。','两只鸟相同动作重复两回，第三次面包自己走了。'].map(q=>({q,reading:infer(q,find),hits:find(q).hits.slice(0,3)}));require('fs').writeFileSync('retrieved.json',JSON.stringify(a,null,2));console.log(a.map(x=>[x.reading.name,x.hits.map(c=>c.id)]))
