"""Short consecutive checks, indexed to the GIF display timestamps."""
from mine import *
from PIL import Image,ImageDraw
CHECKS=[
 ('sguYb2y3u6w.5',5.29,7.14),
 ('rtzeq_jtXHU.0.2',1.14,3),
 ('0u4NY-YtVII.5.2',1.86,4.86),
 ('rs4B8-qoY1I.7.4',8,10.43),
 ('30KKutVrpDs.0.1',1,2.86),
 ('lz5xvWTodyw.8.0',4.86,6.14)]
def main():
    data={}
    for n,(i,a,b) in enumerate(CHECKS):
        pts=read(OUT/'v21'/(i+'.json'))['pts']
        idx=[j for j,t in enumerate(pts) if a<=t<=b]
        data[i]=idx
        sheet=Image.new('RGB',(1008,100*math.ceil(len(idx)/7)))
        draw=ImageDraw.Draw(sheet)
        with Image.open(src(i)) as im:
            for k,f in enumerate(idx):
                im.seek(f)
                v=im.convert('RGB')
                v.thumbnail((142,82))
                x,y=k%7*144,k//7*100
                sheet.paste(v,(x,y))
                draw.text((x,y+82),f'{pts[f]:.2f}s',fill='white')
        sheet.save(DEST/f'burst{n}.jpg',quality=91)
    save(DEST/'continuous.json',data)
if __name__=='__main__':main()
