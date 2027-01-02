set -eo pipefail
mkdir -p clips frames
for job in "$@";do
 start=$(date +%s%N)
 node film.cjs "${job:0:1}" "${job:1}" | ffmpeg -loglevel error -y -f image2pipe -framerate 24 -vcodec mjpeg -i - -an -c:v libx264 -threads 3 -preset veryfast -crf 17 -pix_fmt yuv420p -movflags +faststart clips/$job.mp4
 echo "$job $((($(date +%s%N)-start)/1000000))" >> times.log
 ffmpeg -loglevel error -y -i clips/$job.mp4 -vf 'fps=2,scale=195:110,tile=4x5' -frames:v 1 frames/$job.jpg
done
