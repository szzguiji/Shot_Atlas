set -eu
python view.py M A
cp M.mp4 TASK_009E.mp4
ffmpeg -loglevel error -y -i A.mp4 -i M.mp4 -filter_complex '[0:v]trim=end_frame=150,setpts=PTS-STARTPTS[early];[1:v]trim=start_frame=150,setpts=PTS-STARTPTS[end];[early][end]concat=n=2:v=1:a=0' -r 24 -fps_mode cfr -preset fast -crf 14 -threads 4 -pix_fmt yuv420p -movflags +faststart B.mp4
ffmpeg -loglevel error -y -i M.mp4 -i B.mp4 -filter_complex hstack -preset veryfast -crf 16 -threads 4 -pix_fmt yuv420p -movflags +faststart TASK_009E_AB.mp4
