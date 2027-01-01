"""Local-only evidence sheets, never published."""
from bench import OUT,read,src
from PIL import Image,ImageDraw
import sys

def sheet(ids,path,first=1):
    page=Image.new('RGB',(1050,len(ids)*134))
    pen=ImageDraw.Draw(page)
    for k,i in enumerate(ids):
        a=read(OUT/'v21'/(i+'.json'))
        with Image.open(src(i)) as gif:
            for n in range(5):
                j=round((len(a['pts'])-1)*n/4)
                gif.seek(j)
                frame=gif.convert('RGB')
                frame.thumbnail((208,115))
                page.paste(frame,(n*210,k*134))
                pen.text((n*210,k*134+115),str(first+k)+'  '+str(a['pts'][j])+'s',fill='white')
    page.save(path,quality=90)

if __name__=='__main__':
    name=sys.argv[1]
    ids=read(OUT/(name+'.json'))
    for k in range(0,len(ids),8):
        sheet(ids[k:k+8],OUT/f'{name}{k}.jpg',k+1)
