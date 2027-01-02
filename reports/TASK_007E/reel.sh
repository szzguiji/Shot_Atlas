set -e
for k in 1X 1Y 2X 2Y 3X 3Y;do
 ffmpeg -loglevel error -y -f lavfi -i color=c=0x101b23:s=960x720:r=30:d=1 -vf "drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf:text='$k':fontsize=54:fontcolor=white:x=(w-text_w)/2:y=(h-text_h)/2" -c:v libx264 -pix_fmt yuv420p card$k.mp4
 echo "file card$k.mp4"
 echo "file $k.mp4"
done >list
ffmpeg -loglevel error -y -f concat -safe 0 -i list -c copy -movflags +faststart TASK_007E.mp4
ffprobe -loglevel error -show_entries stream=nb_frames,duration TASK_007E.mp4
ffmpeg -v error -i TASK_007E.mp4 -f null -
