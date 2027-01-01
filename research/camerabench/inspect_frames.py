"""Sample additional review frames by source index, including the event itself."""
from mine import *
from PIL import Image, ImageDraw

def samples(i,event,original):
    a=read(OUT/'v21'/(i+'.json'))
    pts=a['pts']
    indexes=[round((len(pts)-1)*j/8) for j in range(9)]
    if not original and event:
        indexes=sorted(set(indexes+[pts.index(t) for t in event]))
    return indexes

def main():
    items={r['id']:r for r in read(DEST/'screen.json')}
    new=read(DEST/'selection.json')
    old=[('',c['id']) for c in read(REPORT/'CAMERA_MOTION_PATTERNS.json')]
    proof={}
    for name,seq in [('old',old),('new',new)]:
        for start in range(0,len(seq),8):
            sheet=Image.new('RGB',(1430,112*min(len(seq)-start,8)))
            draw=ImageDraw.Draw(sheet)
            for j,(label,i) in enumerate(seq[start:start+8]):
                idx=samples(i,items[i]['events'].get(label),name=='old')
                proof[i]=idx
                pts=read(OUT/'v21'/(i+'.json'))['pts']
                with Image.open(src(i)) as im:
                    for k,f in enumerate(idx):
                        im.seek(f)
                        v=im.convert('RGB')
                        v.thumbnail((128,90))
                        sheet.paste(v,(130*k,112*j))
                        draw.text((130*k,112*j+90),f'{j+start+1:02d}  {pts[f]:.2f}s',fill='white')
            sheet.save(DEST/f'{name}{start}.jpg',quality=88)
    save(DEST/'reviewed.json',proof)

if __name__=='__main__':main()
