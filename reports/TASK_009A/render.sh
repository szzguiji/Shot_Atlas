set -eo pipefail
mkdir -p clips frames
for name in "$@";do
node film.cjs "$name"|ffmpeg -loglevel error -y -f image2pipe -framerate 24 -vcodec mjpeg -i - -an -c:v libx264 -threads 4 -preset veryfast -crf 16 -pix_fmt yuv420p -movflags +faststart clips/$name.mp4
ffmpeg -loglevel error -y -i clips/$name.mp4 -vf 'fps=1,scale=238:134,tile=3x4' -frames:v 1 frames/$name.jpg
done
