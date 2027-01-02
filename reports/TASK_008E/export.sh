set -eo pipefail
cp A.mp4 TASK_008E.mp4
ffmpeg -loglevel error -y -i A.mp4 -i B.mp4 -i C.mp4 -filter_complex '[0:v][1:v][2:v]concat=n=3:v=1:a=0' -threads 4 -preset veryfast -crf 16 -pix_fmt yuv420p -movflags +faststart TASK_008E_ABC.mp4
