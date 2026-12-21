set -e
o=../serie/oro
d=../shared/downloads/ElPlantel_Tigres.mp4
ffmpeg -y -loglevel error -filter_complex_threads 2 -t 1.27 -i ref2.mp4 -framerate 30 -i pl1.png -i $o/diego-lainez.img -i $o/fernando-gorriaran.img -i $o/juan-francisco-brunetta.img -ss 8.04 -t 2 -i ../serie/play/1.mp4 -ss 8.5 -t 2.27 -i clip.mp4 -ss 20.7 -t 3.74 -i ref2.mp4 -i pl0.png -i pl4.png -i pl5.png -i pl2.png -i pl3.png -i ref3.mp4 -filter_complex "
[0:v]trim=end_frame=38,eq=contrast=1.12:brightness=-0.035:saturation=0.05[v0];
[1:v]loop=81:1:0,setpts=N/30/TB[t];
[2:v]scale=870:-2,format=yuva420p,hue=s=0.06[l];
[3:v]scale=870:-2,format=yuva420p,hue=s=0.06[r];
[4:v]scale=908:-2,format=yuva420p,hue=s=0.06[m];
[t][l]overlay=x='-244+27*t':y='818+55*pow(max(0,1-t*2),3)'[t1];
[t1][r]overlay=x='453-27*t':y='815+55*pow(max(0,1-t*2),3)'[t2];
[t2][m]overlay=x=85:y='710+80*pow(max(0,1-t*1.65),3)-10*t'[title];
[5:v]trim=end_frame=60,scale=1080:1920,eq=contrast=1.11:brightness=-0.035:saturation=0.05[j];[j][9:v]overlay=0:0[vj];
[6:v]trim=end_frame=68,scale=1080:1920,eq=contrast=1.10:brightness=-0.035:saturation=0.05[n];[n][10:v]overlay=0:0[vn];
[7:v]trim=end_frame=112,eq=saturation=0.04:brightness=-0.12,lut=y='val*0.43',gblur=sigma=9[v7];
[11:v]loop=111:1:0,setpts=N/30/TB,fps=30,format=rgba,fade=in:st=0:d=0.34:alpha=1[a];
[12:v]loop=111:1:0,setpts=N/30/TB,fps=30,format=rgba,fade=in:st=0.49:d=0.34:alpha=1[b];
[v7][a]overlay=0:'32*pow(max(0,1-t*2),3)'[z];[z][b]overlay=0:0[end];
[v0][title][vj][vn][end]concat=n=5:v=1:a=0,fps=30[full];
[full][8:v]overlay=0:0:enable='lt(n,38)+between(n,120,247)'[out]" -map '[out]' -map 13:a -t 12 -threads 2 -c:v libx264 -crf 16 -preset veryfast -pix_fmt yuv420p -c:a copy -movflags faststart "$d"
