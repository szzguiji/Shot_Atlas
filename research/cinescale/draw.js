const mint='#90e1cc', amber='#ffbd70', dark='#132129', light='#e6e7d8', sky='#38505c'
function line(d,c=light,w=2){return `<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`}
function fill(d,c){return `<path d="${d}" fill="${c}"/>`}
function rect(x,y,w,h,c){return `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${c}"/>`}
function dot(x,y,r,c){return `<circle cx="${x}" cy="${y}" r="${r}" fill="${c}"/>`}
function move(x,y,s,v,flip=1,angle=0){return `<g transform="translate(${x} ${y}) rotate(${angle}) scale(${s*flip} ${s})">${v}</g>`}
function arrow(x,y,a,b,c=amber){return line(`M${x} ${y}L${a} ${b}`,c,2)+move(a,b,1,fill('M0 0L-8 -4V4Z',c),1,Math.atan2(b-y,a-x)*180/Math.PI)}
function svg(v,h=180){return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 ${h}" aria-label="构图示意">${rect(0,0,320,h,dark)}${v}</svg>`}
function person(x,y,s=1,pose=0,dir=1,c=mint,angle=0){
  const arms=['M-7 -66L-13 -49L-9 -34M7 -66L13 -46L22 -39','M-6 -65L7 -50L28 -52M7 -65L23 -65L41 -60','M-7 -66L-24 -55L-7 -42M7 -65L23 -57L38 -74','M-7 -66L-24 -78L-18 -96M7 -66L26 -81L39 -96','M-7 -65L-23 -55L-31 -39M7 -66L26 -59L43 -48','M-6 -65L9 -51L29 -42M7 -65L30 -53L46 -42']
  arms.push('M-6 -65L7 -52L27 -52')
  const legs=pose===2||pose===4?'M-5 -38L-14 -14L-39 -20M6 -38L28 -30L38 -3H47':'M-5 -38L-10 -16L-12 0H-5M6 -38L12 -20L15 0H22'
  return move(x,y,s,line(legs,c,8)+fill('M-7 -72Q0 -76 9 -70L12 -38L-10 -36L-12 -61Z',c)+line('M0 -72V-80',c,8)+dot(1,-84,11,c)+fill('M10 -88L15 -82L9 -81Z',c)+dot(7,-86,1.6,dark)+(pose===7?'':line(arms[pose],c,6))+line('M-8 -42L10 -44',dark,2),dir,angle)
}
function room(){
 return rect(0,0,320,100,sky)+fill('M0 0H320L224 44H96Z','#243942')+rect(96,44,128,56,'#456170')+[-180,-60,60,160,260,380,500].map(x=>line(`M${x} 180L${160+(x-160)*.26} 100`,sky,1)).join('')+line('M0 149H320M0 118H320M0 100H320',sky,1)
}
function scaleFrame(k){
 const s=[1,10,2.85,2.25,1.82,1.48,1.24,.53,1][+k]
 return svg(room()+person(157,17+94*s,s,1)+ (k==='0'?person(21,368,3.55,0,1,'#0a131a'):k==='8'?rect(0,0,320,180,sky)+line('M0 131L121 112L174 69',mint,39)+dot(181,66,28,amber)+line('M181 65L280 36M266 42L270 53',amber,8):''))
}
const labels=k=>[...k].map(a=>tax[a].id).join(' → ')
function curve(k){
 const x=i=>22+i*276/Math.max(1,k.length-1),y=a=>a==='0'||a==='8'?80:10+(+a-1)*9
 return svg([1,4,7].map(a=>line(`M8 ${y(a)}H312`,sky,1)).join('')+[...k].map((a,i)=>(i&&y(a)<80&&y(k[i-1])<80?line(`M${x(i-1)} ${y(k[i-1])}L${x(i)} ${y(a)}`,mint):'')+dot(x(i),y(a),4,amber)+`<text x="${x(i)}" y="99" text-anchor="middle" fill="${light}" font-size="11">${tax[a].id}</text>`).join(''),107)
}
function timeline(times){return `<div class="time">${times.map(t=>`<span style="flex:${t}">${t}s</span>`).join('')}</div>`}
