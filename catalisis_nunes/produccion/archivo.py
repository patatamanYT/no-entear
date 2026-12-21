import numpy as np,fitz,subprocess as sp,io,math
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
for f in ['I800','I500','J700']:fm.registerFont(TTFont(f,'fonts/'+f+'.ttf'))
D=Path('../shared/downloads/TigresArchivo');D.mkdir(exist_ok=True)
W,H=1080,1350
def sm(x):
 x=min(1,max(0,x));return x*x*(3-2*x)
def buf(p):return np.frombuffer(p.samples,np.uint8).reshape(p.height,p.width,p.n)
def plate(draw):
 b=io.BytesIO();c=Canvas(b,pagesize=(W,H))
 def txt(x,y,v,sz,f='I800',col='#FFFEF8'):
  c.setFillColor(HexColor(col));c.setFont(f,sz);c.drawString(x,H-y,v)
 draw(c,txt);c.showPage();c.save()
 return buf(fitz.open(stream=b.getvalue(),filetype='pdf')[0].get_pixmap(alpha=True))
def blend(out,p,dy=0,a=1):
 if a<=0:return
 dest=out[dy:];src=p[:len(dest)]
 mask=src[:,:,3]>0
 pix=src[mask];dest[mask]=np.minimum(255,dest[mask]*(1-pix[:,3:4]*(a/255))+pix[:,:3]*a)
def produce(j):
 name,club,role,credit,n,stem=('Joaquim','UANL','Tigres · Defensa central','@clubtigres',3,'03_Joaquim') if j else ('Emi Gómez','Puebla','Puebla · Extremo','@gerrypumass',7,'07_Emi_Gomez')
 data=buf(fitz.Pixmap(str(next(Path('../shared/downloads/TigresEdicion').glob('0%d*png'%n)))))
 def label(c,t):
  c.drawImage('escudos/'+club+'.png',913,H-224,98,119,preserveAspectRatio=True,mask='auto')
  t(60,199,name,105,'I800','#16151a')
  t(65,254,role,35,'I500','#514e49')
  t(65,1296,'Video · '+credit,24,'I500','#514e49')
 base=data.copy();base[80:1334,13:1067]=[244,241,236];blend(base,plate(label))
 raw='play/1.mp4' if j else 'play/e1.mp4'
 filt=("select='between(n,241,308)+between(n,372,435)+between(n,436,510)',crop=576:576:0:'if(lt(n,68),269,if(lt(n,132),220,if(lt(n,157),188-3*(n-132),min(213,113+3*(n-157)))))'" if j else "select='between(n,329,472)+between(n,486,507)',crop=576:576:0:218")
 dec=sp.Popen(['ffmpeg','-loglevel','error','-threads','2','-i',raw,'-vf',filt+',scale=950:950:flags=lanczos','-fps_mode','passthrough','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE)
 enc=sp.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1350','-r','30','-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:v','libx264','-threads','2','-preset','veryfast','-crf','15','-movflags','+faststart',str(D/(stem+'.mp4'))],stdin=sp.PIPE)
 length=207 if j else 166
 for i in range(length):
  pic=np.frombuffer(dec.stdout.read(950*950*3),np.uint8).reshape(950,950,3)
  k=i-length+14
  out=base.copy()
  h=round(950*(1-sm(k/14)))
  out[296:296+h,65:1015]=pic[:h]
  for r in range(min(16,h//2)):
   m=round(16-math.sqrt(256-(15.5-r)**2))
   if m:
    for row in [296+r,295+h-r]:out[row,65:65+m]=out[row,1015-m:1015]=[244,241,236]
  if k>=0:
   for a,b,delay in [(90,280,6),(1260,1320,0)]:
    out[a:b,18:-18]=out[a:b,18:-18]*(1-sm((k-delay)/7))+np.float32([244,241,236])*sm((k-delay)/7)
  enc.stdin.write(out.tobytes())
 assert not dec.stdout.read() and dec.wait()==0
 for i in range(1,12):
  u=sm(i/12);out=base.copy()
  out[80:1334,13:1067]=data[80:1334,13:1067]*u+np.float32([244,241,236])*(1-u)
  enc.stdin.write(out.tobytes())
 raw=data.tobytes()
 for _ in range(300 if j else 330):enc.stdin.write(raw)
 enc.stdin.close();assert enc.wait()==0
produce(True);produce(False)
