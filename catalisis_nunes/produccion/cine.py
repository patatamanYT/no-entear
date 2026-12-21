from pathlib import Path
from PIL import Image, ImageFont, ImageDraw, ImageFilter
import numpy as np, functools, subprocess as sp, sys
W,H=1080,1350
fps=25
paper='#fff9ed';gold='#f4cb80';gray='#e2dfda'
A='Anton';I='LiberationSerif-Italic';B='I800';M='J700';R='I500'
def ease(t):return 1-(1-min(1,max(0,t)))**3
def alpha(t,start,end):return min(ease((t-start)/.38),ease((end-t)/.29))
@functools.lru_cache(240)
def textim(s,f,z,color,spacing):
 font=ImageFont.truetype('fonts/'+f+'.ttf',z*2)
 a=Image.new('L',(int(font.getlength(s)+len(s)*spacing*2+500),z*4));d=ImageDraw.Draw(a)
 if not spacing:d.text((100,0),s,255,font)
 else:
  x=100
  for c in s:
   d.text((x,0),c,255,font);x+=font.getlength(c)+2*spacing
 a=a.crop(a.getbbox());a=a.resize((a.width//2,a.height//2),Image.Resampling.LANCZOS)
 t=Image.new('RGBA',a.size,color);t.putalpha(a);return t
def put(a,x,y,k=1):
 if k<=0:return
 im.paste(a,(round(x),round(y)),a if k>=1 else a.getchannel('A').point(lambda u:u*k))
def txt(s,x,y,f,z,c=paper,anchor='l',k=1,spc=0):
 if k<=0:return
 a=textim(s,f,z,c,spc);u=x-{'l':0,'m':a.width/2,'r':a.width}[anchor]
 if u<0 or u+a.width>1080:raise ValueError((s,u,a.width))
 put(a,u,y+16*(1-k),k)
def mid(s,y,f,z,c=paper,k=1,spc=0):txt(s,540,y,f,z,c,'m',k,spc)
@functools.lru_cache(None)
def logoim(name,h):
 a=Image.open('escudos/'+name+'.png').convert('RGBA');a=a.crop(a.getbbox());a.thumbnail((h,h),Image.Resampling.LANCZOS)
 return a
def logo(name,x,y,h,k=1):
 a=logoim(name,h);put(a,x-a.width/2,y-a.height/2+14*(1-k),k)
def head(n,tag,credit):
 txt('catálisis',60,47,B,42)
 txt(tag,283,58,M,23,gray,spc=1)
 txt(f'{20 if n==15 else n}/20',1020,57,M,25,paper,'r')
 txt('VIDEO  '+credit,60,1280,M,22,gray,spc=1)
def gradient(n,points):
 a=np.interp(np.arange(H),*zip(*points));mask=Image.fromarray((a*255).astype('uint8').reshape(-1,1)).resize((W,H))
 base=Image.new('RGB',(W,H),(9,10,12))
 if n==3:
  tint=Image.fromarray(np.uint8(np.linspace((16,10,12),(48,6,12),H))[:,None,:]).resize((W,H));base=tint
 return base,mask
layers={3:gradient(3,[(0,1),(164,.98),(275,.42),(430,0),(700,.02),(840,.55),(975,.93),(1110,1),(1350,1)]),4:gradient(4,[(0,.95),(175,.58),(360,.02),(790,0),(948,.43),(1060,.82),(1250,.97),(1350,1)]),15:gradient(15,[(0,.94),(150,.58),(420,.03),(740,0),(900,.48),(1040,.84),(1350,1)])}
def ath(t):
 head(3,'SUDAMERICANA  /  2018','@WEARE.CAP')
 k=alpha(t,-1,4.1)
 txt('Su primer',65,855,I,109,gold,k=k)
 txt('TÍTULO GRANDE',60,966,A,141,k=k)
 txt('Athletico Paranaense',67,1172,B,45,k=k)
 logo('Athletico',929,1147,150,k)
 k=alpha(t,4.1,12)
 txt('Athletico',65,843,I,106,gold,k=k)
 txt('CAMPEÓN',61,935,A,158,k=k)
 logo('Athletico',892,1032,198,k)
 txt('2–2 global ante Junior    /    4–3 en penales',64,1149,B,40,k=k)
 txt('Nunes llegó como interino seis meses antes.',64,1212,R,33,gray,k=k)
def game(t):
 head(4,'LIBERTADORES  /  2025','@LIBERTADORESBR')
 k=alpha(t,-1,18.4)
 mid('SEMIFINAL  ·  IDA EN QUITO',927,M,27,gold,k,3)
 logo('LDU Quito',130,1094,120,k);logo('Palmeiras',949,1094,111,k)
 txt('LDU',215,1062,A,72,k=k)
 txt('PAL',858,1062,A,72,anchor='r',k=k)
 goals=[3.24,9.88,16.62]
 num=sum(t>=g for g in goals)
 v=t-goals[num-1] if num else 10
 a=ease(v/.26)
 for l,c,y,p in [(str(num),gold if v<.79 else paper,1010+55*(1-a),k*a),(str(num-1),paper,1010-65*a,k*(1-a))]:
  txt(l,484,y,A,172,c,'r',p)
 txt('0',595,1010,A,172,k=k)
 if k>0:put(Image.new('RGBA',(51,12),paper),514,1083,k)
 txt('Liga de Quito',68,1208,R,31,gray,k=k)
 txt('Palmeiras',1011,1208,R,31,gray,'r',k)
def endgame(t):
 head(4,'LIBERTADORES  /  2025','@LIBERTADORESBR')
 k=ease((t-18.4)/.5)
 mid('LA VUELTA EN SÃO PAULO',395,M,30,gold,k,3)
 mid('0 – 4',490,A,209,paper,k)
 logo('LDU Quito',193,597,146,k);logo('Palmeiras',884,597,134,k)
 mid('Liga de Quito',765,B,37,paper,k)
 mid('quedó a un gol de empatar la serie.',833,I,58,paper,k)
 mid('GLOBAL   3 – 4',1000,M,36,gold,k,2)
def closing(t):
 head(15,'TIGRES  /  TU TURNO','@LIBERTADORES')
 k=alpha(t,-1,4.05)
 txt('¿LE ALCANZARÁ',61,862,A,116,k=k)
 txt('un año?',62,1010,I,183,gold,k=k)
 logo('UANL',921,1047,227,k)
 k=ease((t-4.05)/.56)
 logo('UANL',540,330,189,k)
 mid('¿LE ALCANZARÁ',495,A,122,paper,k)
 mid('un año?',636,I,194,gold,k)
 p=ease((t-4.8)/.65)
 mid('Tigres ya recupera arriba. A sus extremos',922,R,41,paper,p)
 mid('les falta gol y Nunes necesita tiempo.',983,R,41,paper,p)
 mid('Cuéntanos qué opinas',1132,B,48,paper,p)
def render(n,t,frame):
 global im
 b,m=layers[n];im=Image.composite(b,frame,m)
 if n==3:ath(t)
 elif n==4 and t<18.4:game(t)
 else:
  start=18.4 if n==4 else 4.05
  u=ease((t-start)/.68)
  if u>0:
   small=frame.resize((135,169),Image.Resampling.BILINEAR).filter(ImageFilter.GaussianBlur(2.3))
   im=Image.blend(im,Image.blend(small.resize((W,H)),b,.77),u)
  if n==4:endgame(t)
  else:closing(t)
 return im
segments={3:[(7,9.8)],4:[(5.4,6.2),(53,6.8),(73.9,8.8)],15:[(4.65,8.2)]}
names={3:'03_Sudamericana',4:'04_Libertadores',15:'15_Tigres'}
def run(n,preview):
 file=next(Path('videos').glob({3:'ath*',4:'ldu*',15:'nun*'}[n]))
 fil={3:'crop=744:576:140:0,scale=1080:836:flags=lanczos,pad=1080:1350:0:162,fillborders=top=162:bottom=352:mode=smear,eq=contrast=1.05:saturation=0.9',4:'crop=576:720:0:142,scale=1080:1350:flags=lanczos,eq=contrast=1.05:saturation=0.86',15:'crop=472:590:52:224,scale=1080:1350:flags=lanczos,hue=s=0,curves=all=0/0.03 0.3/0.22 0.8/0.86 1/0.99,colorbalance=rh=0.025:bh=-0.055,noise=c0s=4:c0f=t+u'}[n]
 if not preview:
  out=sp.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1350','-r','25','-i','-','-an','-c:v','libx264','-threads','3','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-movflags','faststart','cine/'+names[n]+'.mp4'],stdin=sp.PIPE)
 j=0
 for start,dur in segments[n]:
  rate=1 if preview else fps
  count=round(dur*rate)
  proc=sp.Popen(['ffmpeg','-loglevel','error','-ss',str(start),'-i',str(file),'-vf',f'fps={rate},'+fil,'-frames:v',str(count),'-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE)
  for i in range(count):
   a=Image.frombytes('RGB',(W,H),proc.stdout.read(W*H*3))
   y=render(n,j/rate+(.5 if preview else 0),a)
   if preview:y.resize((280,350)).save(f'/tmp/s{n}_{j:02}.jpg',quality=95)
   else:out.stdin.write(y.tobytes())
   j+=1
  assert proc.wait()==0
 if not preview:out.stdin.close();assert out.wait()==0
for arg in sys.argv[2:]:run(int(arg),sys.argv[1]=='preview')
