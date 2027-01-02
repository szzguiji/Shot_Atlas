set -eo pipefail
for i in 0 1 2;do
 node render.cjs "$i" | ffmpeg -y -loglevel error -f image2pipe -framerate 24 -vcodec mjpeg -i - -c:v libx264 -crf 16 -threads 4 -preset veryfast -pix_fmt yuv420p -movflags +faststart "$i.mp4"
done
