from pathlib import Path
s=Path('base.cjs').read_text().split('for(let j=0;j<(extra?')[0]
s=s.replace("const extra=process.argv[2]==='X',mode=extra?'C':process.argv[2]","const extra=true,mode='C'").replace('e(9.56,10.5)','e(9.56,10)').replace('after=extra?e(10.27,11.62)','after=extra?e(10,11.35)')
s+="""
const narrow=process.argv[2]==='N'
for(let j=0;j<336;j++){
 t=j/24;c.save();c.lineCap='round'
 if(narrow&&j>=229&&j<=240)cam(480,270,1.58)
 if(t>=5.84)split();else booth()
 c.restore();fs.writeFileSync(1,cv.toBuffer('image/jpeg',94))
}
"""
Path('photo.cjs').write_text(s)
