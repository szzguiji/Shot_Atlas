set -eu
python view.py M A C D
cp M.mp4 TASK_009D.mp4
ffmpeg -loglevel error -y -i C.mp4 -vf hflip -threads 4 -preset veryfast -crf 14 -pix_fmt yuv420p -movflags +faststart B.mp4
ffmpeg -loglevel error -y -i A.mp4 -i B.mp4 -i C.mp4 -i D.mp4 -filter_complex '[0:v][1:v]hstack=inputs=2[top];[2:v][3:v]hstack=inputs=2[bot];[top][bot]vstack=inputs=2' -threads 4 -preset veryfast -crf 16 -pix_fmt yuv420p -movflags +faststart TASK_009D_ABCD.mp4
