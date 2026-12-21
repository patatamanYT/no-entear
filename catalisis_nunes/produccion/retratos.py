import fitz,shutil,zipfile
from pathlib import Path
D=Path('../shared/downloads/TigresRetratos');D.mkdir(exist_ok=True)
s=open('edu.py').read()
exec(s[s.index('from reportlab'):s.index('box(0,0,1080')].replace("str(D/'Nunes.pdf')","'retrato.pdf'"))
bg='#f4f1ec';w='#fffefa';navy='#14497d';blue='#2466c7';pale='#e4edfc';line='#dfdcd4'
def card(x,y,a,h,col=w,r=19):
 box(x,y,a,h,line,r);box(x+1.5,y+1.5,a-3,h-3,col,r-1)
def photo(name,x,y,a,h,scale=1.55,col=navy,off=0):
 c.saveState();p=c.beginPath();p.roundRect(x,1350-y-h,a,h,16);c.clipPath(p,stroke=0)
 box(x,y,a,h,col)
 im=ImageReader('oro/'+name+'.img');u,v=im.getSize();ww=scale*a;hh=ww*v/u
 c.drawImage(im,x+(a-ww)/2,1350-y-hh+off,ww,hh,mask='auto');c.restoreState()
def page(n,section,t1,t2,m=960,z=82):
 box(0,0,1080,1350,bg);box(6,6,1068,1338,line,17);box(8,8,1064,1334,bg,15)
 tx(65,63,'catálisis',36);box(226,34,2,36,'#b8b5ae');tx(242,61,'TIGRES · '+section,19,gray,'m');tx(974,61,str(n)+'/8',19,gray,'m')
 for j,title in enumerate([t1,t2]):tx(61,174+j*88,title,z,m=m)
def footer(a,b='Fotos · Club Tigres     Datos · FotMob     Apertura 2026 · Liga MX'):
 tx(66,1286,a,20,gray,'m',m=947);tx(66,1315,b,20,gray,'m',m=947);c.showPage()
def call(a,b):
 box(65,1137,950,113,pale,18);box(65,1137,8,113,blue,4);tx(94,1181,a,31,m=893);tx(94,1224,b,26,ink,'r',m=894)
page(2,'LA COMPARACIÓN','Dos equipos de Nunes','como referencia',957,83)
tx(66,334,'¿Qué hacían sus jugadores en cada posición?',34,ink,'r')
for i,(name,club,season,num) in enumerate([('Athletico','Athletico',2019,'30 de 38'),('LDU Quito','LDU Quito',2025,'24 de 40')]):
 x=65+482*i;card(x,384,468,142)
 c.drawImage('escudos/'+name+'.png',x+20,1350-507,97,103,mask='auto',preserveAspectRatio=True)
 tx(x+135,444,club+' · '+str(season),35,m=315);tx(x+135,489,num+' partidos con Nunes',26,gray,'r',m=313)
tx(66,608,'POR JUGADOR · CADA 90 MINUTOS',21,gray,'m');tx(736,608,'Athletico',26,ink,'b',True);tx(929,608,'LDU',26,ink,'b',True)
for j,(name,stat,a,b) in enumerate([('Laterales','Pases para tiro','1.32','1.44'),('Volantes','Recuperaciones','5.95','4.50'),('Volantes','Pases para tiro','1.54','1.14'),('Mediapuntas','Pases para tiro','1.34','—'),('Extremos','Tiros','2.92','2.42'),('Delanteros','Tiros','2.86','3.34')]):
 y=631+j*77;box(66,y,949,2,line);tx(68,y+50,name,29);tx(298,y+50,stat,28,gray,'r');tx(736,y+51,a,34,ink,'b',True);tx(929,y+51,b,34,ink,'b',True)
call('¿Qué es un pase para tiro?','Es el último pase antes de que un compañero remate.')
footer('Las cifras incluyen todo el torneo. LDU no registró mediapuntas.','Datos · FotMob     Escudos · Wikipedia     Centrales vs. Liga MX en la siguiente lámina.')
page(4,'MEDIOCAMPO','Brunetta participó','en 14 de 18 goles',610,71)
photo('juan-francisco-brunetta',704,102,311,335,1.48,off=21)
tx(66,344,'10 goles y 4 asistencias con Tigres.',32,m=618)
tx(66,395,'Además, dio 54 pases para tiro.',31,gray,'r')
tx(65,529,'¿Quién lo acompaña?',50)
tx(66,578,'Promedios por 90 minutos en el Apertura.',29,gray,'r')
for j,(name,file,mins,rec,asst) in enumerate([('Fernando Gorriarán','fernando-gorriaran','1,333','5.00','1.62'),('César Araujo','cesar-araujo','852','4.75','0.74')]):
 y=621+243*j;card(65,y,950,225);photo(file,78,y+13,206,199,1.56,off=13)
 tx(316,y+64,name,39);tx(862,y+61,mins+' min',22,gray,'m',m=137)
 tx(316,y+124,'Recuperaciones',26,gray,'r');tx(659,y+124,'Pases para tiro',26,gray,'r',m=313)
 tx(316,y+186,rec,50);tx(659,y+186,asst,50,blue)
call('Gorriarán también genera ocasiones.','Superó a los volantes de Athletico (1.54) y LDU (1.14) en pases para tiro.')
footer('Henrique Simeone jugó 184 minutos. Lo dejamos fuera de la comparación.')
page(5,'EXTREMOS','Cinco extremos,','solo dos goles')
tx(66,340,'Así les fue con la camiseta de Tigres en el Apertura.',31,gray,'r')
tx(68,421,'JUGADOR',22,gray,'m')
for x,name in zip([628,786,937],['Minutos','Goles','Asistencias']):tx(x,421,name,25,gray,'b',True)
for j,(name,file,mins,g,a) in enumerate([('Diego Lainez','diego-lainez','1,142',0,1),('Diego Sánchez','diego-sanchez','849',1,0),('Ozziel Herrera','ozziel-herrera','557',1,0),('Emi Gómez','emiliano-gomez','479',0,1),('Ricardo Monreal','ricardo-monreal','340',0,0)]):
 y=445+j*133;box(66,y,949,2,line);photo(file,68,y+10,128,114,1.60,off=10)
 tx(219,y+80,name,35,m=325);tx(628,y+80,mins,32,gray,'r',True)
 for x,v in [(786,g),(937,a)]:
  if v:box(x-36,y+32,72,70,pale,18)
  tx(x,y+81,v,40,blue if v else gray,'b' if v else 'r',True)
call('Ozziel remató 23 veces y anotó una vez.','Fue quien más tiró por 90 minutos entre los cinco, con 3.72 remates.')
footer('En la lámina 7 también contamos los partidos de Emi con Puebla.')
c.save()
for i,f in enumerate(['02_Comparacion','04_Mediocampo','05_Extremos']):
 doc=fitz.open('retrato.pdf');doc[i].get_pixmap().save(str(D/(f+'.png')))
for f in (D.parent/'TigresCancha').glob('0*'):
 if f.suffix=='.mp4' or f.name.startswith('01'):shutil.copyfile(f,D/f.name)
with zipfile.ZipFile(D/'Instagram.zip','w') as z:
 for f in sorted(D.glob('0*')):z.write(f,f.name)
