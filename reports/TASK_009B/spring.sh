set -eo pipefail
mkdir -p clips frames
for k in E L; do
 node spring.cjs $k | ffmpeg -v error -y -f image2pipe -framerate 24 -vcodec mjpeg -i - -an -c:v libx264 -threads 3 -preset veryfast -crf 16 -pix_fmt yuv420p -movflags +faststart clips/$k.mp4
 ffmpeg -v error -y -i clips/$k.mp4 -vf 'fps=1.2,scale=242:136,tile=3x4' -frames:v 1 frames/$k.jpg
done
