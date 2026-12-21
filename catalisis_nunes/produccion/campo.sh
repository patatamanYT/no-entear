set -e
old=../shared/downloads/Tigres_Volcan.mp4
new=../shared/downloads/Tigres_Cancha.mp4
ffmpeg -y -v error -filter_complex_threads 2 -ss 30.43 -i volcannuevo.mp4 -i pl0.png -ss 17.05 -i cancha1.mp4 -ss 36.1 -i cancha2.mp4 -loop 1 -framerate 30 -i pl1.png -filter_complex "
[0:v]trim=end_frame=38,setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,eq=contrast=1.12:brightness=-0.085:saturation=0.07[p];
[p][1:v]overlay=0:0[o];
[2:v]trim=end_frame=83,setpts=PTS-STARTPTS,scale=1216:912:flags=lanczos,crop=1080:810:68:0,eq=gamma=1.32:saturation=0.12:contrast=1.08[team];
[3:v]trim=end_frame=83,setpts=PTS-STARTPTS,scale=1080:608,crop=1080:550:0:38,eq=brightness=-0.07:saturation=0.07[fan];
[4:v]trim=end_frame=83,crop=1080:820:0:184,scale=1080:560,format=yuv420p[text];
[fan][text][team]vstack=3,setsar=1[card];
[o][card]concat=n=2:v=1:a=0[v]" -map '[v]' -an -r 30 -video_track_timescale 15360 -threads 2 -c:v libx264 -crf 16 -preset veryfast -pix_fmt yuv420p cancha121.mp4
ffmpeg -y -v error -ss 4.033333 -i "$old" -map 0:v -c copy cola239.mp4
printf "file 'cancha121.mp4'\nduration 4.033333\nfile 'cola239.mp4'\n" > cancha.list
ffmpeg -y -v error -f concat -safe 0 -i cancha.list -i "$old" -map 0:v -map 1:a -c copy -movflags faststart "$new"
ffprobe -v error -show_entries stream=duration,nb_frames,width,height "$new"
ffmpeg -v error -y -i "$new" -vf "select='eq(n,0)+eq(n,37)+eq(n,38)+eq(n,86)+eq(n,120)+eq(n,121)',scale=180:320,tile=6x1" -frames:v 1 /tmp/moncc.jpg
