from pathlib import Path
import json,random,subprocess
r=random.Random(809)
a=list('ABCD');r.shuffle(a)
jobs=[]
for j in range(3):
 order=a[j:]+a[:j]
 jobs.extend(str(j+1)+x for x in order)
Path('reel.json').write_text(json.dumps(jobs))
Path('concat.txt').write_text(''.join("file 'clips/"+x+".mp4'\n" for x in jobs))
subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i concat.txt -c copy -movflags +faststart TASK_009_PRE.mp4'.split(),check=True)
print(jobs)
