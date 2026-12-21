import fitz,shutil,zipfile
from pathlib import Path
D=Path('../shared/downloads/TigresParte2');D.mkdir(exist_ok=True)
s=open('edu.py').read()
exec(s[s.index('from reportlab'):s.index('box(0,0,1080')].replace("str(D/'Nunes.pdf')","'p2cierre.pdf'"))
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
page(2,'LA COMPARACIÓN','¿Qué tanto crea','Brunetta?',940,85)
tx(66,344,'Pases que terminaron en un tiro de un compañero',35,ink,'r')
tx(66,392,'Promedio por 90 minutos de liga',30,gray,'r')
for i,(name,title,desc,num) in enumerate([('UANL','Juan Brunetta','Tigres · Apertura 2026',3.50),('Athletico','Mediapuntas de Athletico','Brasil · 2019',1.34)]):
 y=444+i*231;card(65,y,950,210)
 c.drawImage('escudos/'+name+'.png',94,1350-y-139,90,108,mask='auto',preserveAspectRatio=True)
 tx(213,y+69,title,38,m=570);tx(213,y+114,desc,28,gray,'r');tx(890,y+100,f'{num:.2f}',60,blue if not i else ink,'b',True)
 box(98,y+159,881,19,'#e9e6df',9);box(98,y+159,881*num/3.50,19,blue if not i else '#77736d',9)
tx(65,967,'¿Por qué Athletico y Liga de Quito?',42)
tx(66,1027,'Nunes dirigió 30 de 38 partidos de Athletico en 2019',33,ink,'r')
tx(66,1072,'y 24 de 40 de Liga de Quito en 2025.',33,ink,'r')
call('Son referencias para comparar cada posición.','Lo que Nunes les pida a los jugadores de Tigres puede ser distinto.')
footer('Se incluye toda la temporada de cada club. LDU no registró mediapuntas.','Datos · FotMob     Escudos · Wikipedia')
page(8,'PRIORIDADES','Nunes ya tiene','una base en Tigres',757,77)
c.drawImage('escudos/UANL.png',865,1350-273,140,178,mask='auto',preserveAspectRatio=True)
tx(66,341,'Joaquim gana duelos, Gorriarán recupera balones',35,ink,'r')
tx(66,387,'y Brunetta crea ocasiones. ¿Qué le falta al equipo?',35,ink,'r')
for i,(tag,title,desc,sub,col) in enumerate([
('PRIMERA OPCIÓN','Un lateral que genere ocasiones','Los cuatro laterales de Tigres dieron 15 pases para tiro.','Por 90 minutos, Tigres promedió 0.49, Athletico 1.32 y LDU 1.44.','#c34823'),
('POR LA BANDA','Un extremo con gol','Los cinco extremos sumaron dos goles con Tigres.','Ozziel Herrera y Diego Sánchez anotaron uno cada uno.','#7846bc'),
('ANTES DE FICHAR A OTRO DELANTERO','Más minutos para Guillermo Martínez','Promedió 3.11 tiros por 90 minutos y Aguirre, 1.98.','Martínez jugó 439 minutos con Tigres y 53 con Pumas.',blue)]):
 y=439+i*228;card(65,y,950,208);box(65,y+13,7,182,col,3)
 tx(97,y+43,tag,21,col,'m');tx(97,y+96,title,40,m=889);tx(97,y+143,desc,30,ink,'r',m=885);tx(97,y+182,sub,27,gray,'r',m=886)
call('Si solo pudiéramos fichar a uno, iríamos por un lateral.','Buscaríamos a alguien que genere más ocasiones desde la banda.')
footer('FotMob · Apertura 2026 · Liga MX     Escudo · Wikipedia','El promedio de Martínez incluye sus minutos en ambos clubes.')
c.save()
doc=fitz.open('p2cierre.pdf')
doc[0].get_pixmap().save(str(D/'02_Comparacion.png'));doc[1].get_pixmap().save('p2fin.png')
for f in (D.parent/'TigresArchivo').glob('0*'):
 if f.name[:2] not in ['02','08']:shutil.copyfile(f,D/f.name)
c=Canvas('finclip.pdf',pagesize=(1080,1350))
page(8,'PARTE 3 · EL MERCADO','¿Qué lateral ficharías','para Tigres?',941,82)
tx(65,1297,'Video · @Libertadores',24,gray,'r')
c.save()
fitz.open('finclip.pdf')[0].get_pixmap().save('finclip.png')
