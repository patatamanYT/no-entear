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
O=Path('../shared/downloads/Especial')
tech=O/'Tecnico';players=O/'Plantilla'
import shutil
for i,name in [(1,'portada'),(13,'que_esperar'),(14,'conclusion')]:
 shutil.copy(f'carrusel/l{i}_{name}_1080.png',tech/f'{i:02}_{name}.png')
for f in Path('cine').glob('*_1080.png'):
 i=int(f.name[:2]);shutil.copy(f,players/(f'{i-11:02}'+f.name[2:].replace('_1080','')))
cream='#f4f1ec';ink='#16151a';muted='#56524b';blue='#15569e'
picture=Image.open(next(Path('../generated_images').glob('exec-41cf*.png'))).convert('RGB').resize((960,640),Image.Resampling.LANCZOS)
def header(page,tag):
 global im
 im=Image.new('RGB',(1080,1350),cream)
 ImageDraw.Draw(im).rounded_rectangle((7,7,1072,1342),14,outline='#dedad1',width=2)
 txt('catálisis',60,38,B,40,ink)
 txt(tag,268,49,M,21,muted,spc=1)
 txt(page,1020,49,M,22,muted,'r')
def cover(movie=False):
 header('15/15' if movie else '1/8','ESPECIAL NUNES  ·  '+('1 DE 2' if movie else '2 DE 2'))
 txt('¿Quién encajaría',57,133,B,84,ink)
 txt('con Tiago Nunes?',57,226,B,84,ink)
 logo('UANL',941,219,163)
 pass
 txt('TIGRES UANL',60,1002,M,20,muted,spc=1)
 txt('19 jugadores de campo',60,1074,B,59,ink)
 txt('Los comparamos con los de Athletico y Liga de Quito.',61,1157,R,35,muted)
 txt('En la segunda parte de este especial' if movie else 'Desliza para ver cada posición',61,1252,B,36,blue)
 return im.copy()
cover().save('blank.png')
card=cover(True)
card.save('blankvid.png')
header('7/8','TIGRES  ·  EL ENCAJE')
txt('Tres pistas para',59,126,B,87,ink)
txt('el ataque',59,224,B,87,ink)
for i,(n,v,lab,detail,expl) in enumerate([
 ('Brunetta','3.50','PASES PARA TIRO','Creación por dentro','Más del doble que los mediapuntas de Athletico (1.34).'),
 ('Lainez','1.65','PASES PARA TIRO','Creación por fuera','El mejor registro entre los cinco extremos de Tigres.'),
 ('Ozziel','3.72','TIROS','Un extremo que remata','Supera a los extremos de Athletico (2.92) y LDU (2.42).')]):
 y=368+240*i
 ImageDraw.Draw(im).line((60,y,1020,y),fill='#cfcac0',width=3)
 txt(v,60,y+49,B,83,blue)
 txt(lab,62,y+149,M,21,muted)
 txt(n,365,y+41,B,51,ink)
 txt(detail,366,y+111,R,34,ink)
 txt(expl,61,y+184,R,31,muted)
ImageDraw.Draw(im).rounded_rectangle((60,1129,1020,1243),25,fill='#fae8b9')
txt('¿A quién pondrías junto a Brunetta?',90,1166,B,40,ink)
txt('FotMob  ·  Por 90 min de liga  ·  Promedios por posición y temporada',60,1285,M,22,muted)
im.save(players/'07_Ataque.png')
header('8/8','TIGRES  ·  TU TURNO')
txt('¿Dónde buscarías',58,125,B,83,ink)
txt('un refuerzo?',58,222,B,83,ink)
txt('Los laterales de Tigres generan menos pases para tiro',61,379,R,36,ink)
txt('que los de los dos equipos que revisamos.',61,433,R,36,ink)
for j,(cl,n,v) in enumerate([('LDU Quito','Liga de Quito',1.44),('Athletico','Athletico',1.32),('UANL','Tigres',90*(7+3+3+2)/(1094+966+554+161))]):
 y=574+144*j;logo(cl,105,y+32,79)
 txt(n,175,y+10,B,36,ink)
 ImageDraw.Draw(im).rounded_rectangle((452,y+8,452+int(290*v),y+54),8,fill='#185da6' if j==2 else '#a59e91')
 txt(f'{v:.2f}',1019,y+8,B,47,ink,'r')
txt('Pases que terminan en tiro por 90 minutos de lateral.',60,987,R,31,muted)
txt('¿Ficharías a un lateral',60,1080,B,55,ink)
txt('o cambiarías la forma de atacar?',60,1151,B,52,blue)
txt('FotMob  ·  Athletico 2019, LDU 2025 y Tigres, Apertura 2026',60,1272,M,23,muted)
im.save(players/'08_Refuerzos.png')
def trailer():
 global im
 out=sp.Popen('ffmpeg -loglevel error -y -f rawvideo -s 1080x1350 -pix_fmt rgb24 -r 25 -i - -an -c:v libx264 -threads 3 -preset veryfast -crf 16 -pix_fmt yuv420p -movflags faststart'.split()+[str('base.mp4')],stdin=sp.PIPE)
 inp=sp.Popen("ffmpeg -v error -ss 5.5 -i videos/nunes_banca_ldu.mp4 -vf crop=472:590:52:224,scale=1080:1350:flags=lanczos,hue=s=0,eq=contrast=1.09,fps=25 -frames:v 65 -f rawvideo -pix_fmt rgb24 -".split(),stdout=sp.PIPE)
 for j in range(245):
  t=j/25
  if j<65:
   b,m=layers[15];im=Image.composite(b,Image.frombytes('RGB',(1080,1350),inp.stdout.read(W*H*3)),m)
   txt('catálisis',60,47,B,42);txt('15/15',1020,57,M,25,paper,'r')
   txt('YA CONOCES',60,898,A,127);txt('al técnico.',60,1037,I,163,gold)
   txt('VIDEO  @LIBERTADORES',60,1279,M,23,gray)
  elif j<175:
   im=card.copy()
   for i in range(3):
    u=ease((j-65-i*4)/10)
    if u<1:ImageDraw.Draw(im).rectangle((60+320*i,347+round(u*640),379+320*i,986),fill=cream)
  else:
   im=Image.new('RGB',(1080,1350),cream)
   logo('UANL',540,285,209)
   mid('19 JUGADORES',471,A,127,ink)
   mid('de campo',627,I,160,blue)
   mid('Sigue a catálisis para la segunda parte.',934,B,42,ink,ease((j-178)/10))
   mid('catálisis',1198,B,50,ink)
  out.stdin.write(im.tobytes())
 out.stdin.close();assert out.wait()==0
if 'video' in sys.argv:trailer()
