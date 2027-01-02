set -e
for k in A B R1; do
 ffmpeg -loglevel error -y -f lavfi -i color=c=0x132b3d:s=1280x720:r=24:d=1 -i $k.mp4 -f lavfi -i anullsrc=r=48000:cl=stereo:d=1 -filter_complex "[0:v]drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf:text='TAKE   $k':fontsize=48:fontcolor=white:x=(w-text_w)/2:y=(h-text_h)/2[tt];[tt][2:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]" -map '[v]' -map '[a]' -c:v libx264 -threads 5 -preset veryfast -crf 15 -c:a pcm_s16le part$k.mkv
 echo "file part$k.mkv"
done >clips.txt
ffmpeg -v error -y -f concat -safe 0 -i clips.txt -c:v copy -c:a aac -b:a 192k -movflags +faststart TASK_007D.mp4
