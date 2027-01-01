const fs=require('fs'), assert=require('assert');
const js=fs.readFileSync(process.argv[2],'utf8').split('<script>')[1].split('</script>')[0];
class Element{
  constructor(){this.value='';this.children=[];this.classList={toggle(){}}}
  append(...els){this.children.push(...els)}
  replaceChildren(){this.children=[]}
  get valueAsNumber(){return Number(this.value)}
  getContext(){return {clearRect(){},fillRect(){},beginPath(){},moveTo(){},lineTo(){},stroke(){}}}
  pause(){} scrollIntoView(){} add(o){this.append(o)} showModal(){this.open=true}close(){this.open=false}
}
const els={},document={createElement:()=>new Element,getElementById:id=>els[id]??=new Element}, Image=Element,Option=Element;
document.getElementById('block').value='-1';
eval(js+`
assert.equal(filtered.length,frames.length);
assert.equal($('grid').children.length,48);
$('next').onclick();assert.equal(page,1);
for(let f of $('filters').children){f.onclick();console.log(f.textContent,filtered.length)}
$('query').value='00:01:26';$('query').oninput();assert(dlg.open);
$('add').onclick();assert.equal(queue.length,1);assert.equal(dlg.open,false);
$('list').children[0].onclick();assert.equal(queue.length,0);
assert.equal(frames.length,m.images);
assert.equal(photos.length,data.external?0:m.images);
assert(frames.every((r,i)=>i===0||r[3]>frames[i-1][3]));
for(let i=0;i<data.seg.length;i++){
 $('cam').value=String(i+1);$('cam').onchange();assert.equal($('camPics').children.length,3);
 $('reviewCam').onclick();assert.equal(Number($('startS').value),data.seg[i][0]);
 assert.equal(Number($('endS').value),data.seg[i][1]);$('close').onclick()
}
for(const e of data.events){
 $('events').value=String(e[0]);$('events').onchange();
 assert.equal($('strip').children.length,e[7]-e[6]);
 $('strip').children[0].onclick();assert.equal(filtered[pos][3],e[6]);$('close').onclick();
}
console.log('OK',data.events.length);
`);
