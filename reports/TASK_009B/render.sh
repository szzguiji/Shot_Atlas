set -eo pipefail
mkdir -p clips frames
for shot in W N;do
 node photo.cjs $shot | ffmpeg -loglevel error -y -f image2pipe -framerate 24 -vcodec mjpeg -i - -filter_complex '[0:v]split=3[a][b][c];[b]loop=loop=12:size=1:start=241,settb=1/24,setpts=N[p];[c]loop=loop=30:size=1:start=241,settb=1/24,setpts=N[q]' -map '[a]' -c:v libx264 -threads 2 -preset veryfast -crf 16 -pix_fmt yuv420p -movflags +faststart clips/${shot}00.mp4 -map '[p]' -r 24 -fps_mode cfr -c:v libx264 -threads 2 -preset veryfast -crf 16 -pix_fmt yuv420p -movflags +faststart clips/${shot}12.mp4 -map '[q]' -r 24 -fps_mode cfr -c:v libx264 -threads 2 -preset veryfast -crf 16 -pix_fmt yuv420p -movflags +faststart clips/${shot}30.mp4
done
