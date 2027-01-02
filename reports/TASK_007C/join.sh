set -e
for i in 0 1 2; do
 a=(A B C)
 ffmpeg -y -loglevel error -f lavfi -i color=c=0x102733:s=1280x720:r=24:d=1 -vf "drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf:text='TAKE   ${a[$i]}':fontsize=44:fontcolor=white:x=(w-text_w)/2:y=(h-text_h)/2" -pix_fmt yuv420p -c:v libx264 s$i.mp4
 echo "file s$i.mp4"
 echo "file $i.mp4"
done > list.txt
ffmpeg -loglevel error -y -f concat -safe 0 -i list.txt -c copy -movflags +faststart TASK_007C.mp4
ffmpeg -v error -i TASK_007C.mp4 -f null -
ffprobe -v error -show_entries stream=duration,nb_frames TASK_007C.mp4
