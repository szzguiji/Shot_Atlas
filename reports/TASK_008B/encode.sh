set -eo pipefail
for i in {1..8};do
 node film.cjs "$i" | ffmpeg -loglevel error -y -f image2pipe -framerate 24 -vcodec mjpeg -i - -an -c:v libx264 -crf 17 -preset veryfast -threads 4 -pix_fmt yuv420p -movflags +faststart "B0$i.mp4"
 echo "B0$i"
done
