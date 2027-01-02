set -eo pipefail
cp D.mp4 TASK_009C.mp4
ffmpeg -v error -y -i A.mp4 -i B.mp4 -i C.mp4 -i D.mp4 -filter_complex '[0:v][1:v]hstack=inputs=2[top];[2:v][3:v]hstack=inputs=2[bot];[top][bot]vstack=inputs=2,scale=1920:1080' -threads 4 -preset veryfast -crf 16 -pix_fmt yuv420p -movflags +faststart TASK_009C_ABCD.mp4
