from pathlib import Path
import subprocess as sp
cases=dict(D1=(8,48),D2=(8,78),A1=(1,4),A2=(0,63),N1=(52,3),N2=(47,5))
for k,(i,t) in cases.items():
 src=next(Path('../src'+str(i)).glob('*.mp4'))
 print(k,src,flush=True)
 sp.run(['ffmpeg','-loglevel','error','-y','-ss',str(t),'-i',str(src),'-an','-vf','fps=30,scale=480:-2','-frames:v','900','-threads','3','-crf','14','-preset','veryfast',k+'.mp4'],check=True)
