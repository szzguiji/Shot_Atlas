const fs=require('fs'),assert=require('assert'),tags={},document={getElementById(k){return tags[k]??={children:[],append(b){this.children.push(b)},pause(){},value:''}},createElement(){return {classList:{toggle(){}},click(){}}}}
eval(fs.readFileSync('test.js','utf8')+`
for(let j=0;j<6;j++){vid.onplay();assert(vid.src.length>10000);$('answer').value='review '+id;nextClip()}
assert(historySeen.length===6);assert($('answer').value==='review '+id);console.log(historySeen)
`)
