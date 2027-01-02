set -e
for k in A B R1;do
 stop=73
 if [ "$k" = B ];then stop=128;fi
 if [ "$k" = R1 ];then stop=100;fi
 ffmpeg -y -v error -i 0.mp4 -i 1.mp4 -i rain_mix.wav -filter_complex "[1:v]setpts=PTS+73/24/TB[cu];[0:v][cu]overlay=enable='between(n,73,$((stop-1)))':eof_action=pass[v]" -map '[v]' -map 2:a -c:v libx264 -threads 5 -preset veryfast -crf 15 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$k.mp4"
done
