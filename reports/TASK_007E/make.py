import cv2 as cv,json,base64
from pathlib import Path
log=json.load(open('log.json'));cards='';times='';videos={}
for k,v in log.items():
 p=k+'.mp4';videos[k]='data:video/mp4;base64,'+base64.b64encode(Path(p).read_bytes()).decode()
 j=[231,132,14][int(k[0])-1];a=cv.VideoCapture(p);a.set(1,j);im=a.read()[1];a.release()
 img=base64.b64encode(cv.imencode('.jpg',cv.resize(im,(480,360),interpolation=cv.INTER_AREA))[1]).decode()
 cards+=f'<figure><img alt="{k}" src="data:image/jpeg;base64,{img}"><figcaption>{k}　F{j}　{j/30:.2f} 秒</figcaption></figure>'
 times+=f"<tr><td>{k}</td><td>{v['frames']/30:.2f} 秒</td><td>{v['seconds']:.3f} 秒</td><td>0</td></tr>"
s=Path('page.html').read_text().replace('@@time@@',times).replace('@@cards@@',cards).replace('@@video@@',json.dumps(videos))
Path('TASK_007E.html').write_text(s);Path('test.js').write_text(s.split('<script>')[1].split('</script>')[0])
