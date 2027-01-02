set -eo pipefail
node example.cjs | ffmpeg -v error -y -f image2pipe -framerate 24 -vcodec mjpeg -i - -an -c:v libx264 -crf 17 -threads 4 -preset veryfast -pix_fmt yuv420p -movflags +faststart TASK_008C.mp4
