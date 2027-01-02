set -eo pipefail
for v in A B C;do
node film.cjs "$v" | ffmpeg -v error -y -f image2pipe -framerate 24 -vcodec mjpeg -i - -an -c:v libx264 -threads 3 -preset veryfast -crf 16 -pix_fmt yuv420p -movflags +faststart "$v.mp4"
ffmpeg -v error -y -i "$v.mp4" -vf 'fps=1,scale=237:134,tile=3x5' -frames:v 1 "/tmp/8e$v.jpg"
done
