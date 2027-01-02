import subprocess as sp,csv
from pathlib import Path
with open('../EDIT.csv',encoding='utf-8-sig',newline='') as f:frames=list(csv.reader(f))[1:]
assert len(frames)==522
p=sp.Popen(['ffmpeg','-n','-loglevel','error','-f','image2pipe','-framerate','24','-c:v','mjpeg','-i','pipe:0','-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','15','-preset','fast','-movflags','+faststart','B.mp4'],stdin=sp.PIPE)
for line in frames:p.stdin.write(Path('frames/%04d.jpg'%int(line[2])).read_bytes())
p.stdin.close()
assert p.wait()==0
