set -e
d=../shared/downloads/TigresParte2
ffmpeg -loglevel error -y -i p2fin.png -i finclip.png -ss 5.6 -t 5.4 -i extra.mp4 -filter_complex "[2:v]fps=30,crop=576:576:0:180,scale=950:950:flags=lanczos,format=yuva420p,geq=lum='lum(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':a='if(lte(hypot(max(abs(X-475)-459,0),max(abs(Y-475)-459,0)),16),255,0)'[vid];[1:v]loop=161:1:0,setpts=N/30/TB,fps=30[bg];[bg][vid]overlay=64:296:shortest=1,format=yuv420p[b];[0:v]loop=389:1:0,setpts=N/30/TB,fps=30,format=yuv420p[a];[a][b]concat=n=2:v=1:a=0[out]" -map '[out]' -threads 2 -c:v libx264 -preset veryfast -crf 19 -movflags +faststart "$d/08_Prioridades.mp4"
cd "$d"
zip -q -0 Instagram.zip 0*
unzip -t Instagram.zip
ffmpeg -loglevel error -y -ss 12 -i 08*mp4 -vf 'fps=1,scale=220:275,tile=7x1' -frames:v 1 /tmp/ultimo.jpg
