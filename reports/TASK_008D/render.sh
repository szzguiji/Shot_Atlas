set -eo pipefail
for v in A B;do
node film.cjs "$v" | ffmpeg -loglevel error -y -f image2pipe -framerate 24 -vcodec mjpeg -i - -an -c:v libx264 -threads 4 -preset veryfast -crf 17 -pix_fmt yuv420p -movflags +faststart "$v.mp4"
done
ffmpeg -loglevel error -y -i A.mp4 -i B.mp4 -filter_complex hstack -threads 4 -crf 17 -preset veryfast -movflags +faststart TASK_008D_AB.mp4
cp B.mp4 TASK_008D.mp4
