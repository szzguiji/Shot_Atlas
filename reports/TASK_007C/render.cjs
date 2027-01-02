const {createCanvas,Path2D}=require('@napi-rs/canvas'),fs=require('fs'),can=createCanvas(1280,720),document={querySelector:()=>can}
eval(fs.readFileSync('scene.js','utf8')+`
if(process.argv[2]){
let v=+process.argv[2]
for(let j=0;j<240;j++){draw(j/24,v);fs.writeFileSync(1,cv.toBuffer('image/jpeg',95))}
}else for(let v=0;v<3;v++)[0,2.8,4.3,5,6.9,9.6].forEach((t,j)=>{draw(t,v);fs.writeFileSync('/tmp/f'+v+j+'.jpg',cv.toBuffer('image/jpeg',94))})`)
