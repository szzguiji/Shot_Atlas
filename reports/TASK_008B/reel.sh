set -e
for i in {1..8};do
 ffmpeg -v error -y -f lavfi -i color=c=0x162b39:s=960x540:r=24:d=1 -vf "drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf:text='B  /  0$i':fontsize=40:fontcolor=0xffdb86:x=(w-text_w)/2:y=(h-text_h)/2" -c:v libx264 -pix_fmt yuv420p s$i.mp4
 echo "file s$i.mp4"
 echo "file B0$i.mp4"
done >list
ffmpeg -loglevel error -y -f concat -safe 0 -i list -c copy -movflags +faststart TASK_008B.mp4
ffprobe -v error -show_entries stream=duration,nb_frames TASK_008B.mp4
