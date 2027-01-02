import json,tempfile,film,cv2
from pathlib import Path
from rea_video.media import video_info
from rea_video.shots import build_track,detect_shots
gt=json.load(open('GT.json',encoding='utf8'));raw={}
for k in gt:
 p=Path(k+'.mp4').resolve()
 assert cv2.VideoCapture(str(p)).get(7)==900
 with tempfile.TemporaryDirectory() as d:
  f=[i for i,s in film.detect(p,Path(d),8)[1] if i]
  r=[int(s.start_frame) for s in detect_shots(build_track(p,video_info(p))) if s.start_frame]
  raw[k]=[f,r];print(k,f,r,flush=True)
Path('raw.json').write_text(json.dumps(raw))
