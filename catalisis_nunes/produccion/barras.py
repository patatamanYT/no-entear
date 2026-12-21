src=open('edu.py').read()
exec(src[:src.index('w=xl.')])
exec(src[src.index('from reportlab'):src.index('box(0,0,1080')].replace('Nunes.pdf','Posiciones.pdf'))
bg='#f4f1ec';muted='#68635c';teal='#12824e';grey='#9e9a93'
box(0,0,1080,1350,bg)
tx(54,64,'catálisis',44)
tx(274,60,'|  LIGA NACIONAL',23,muted,'m')
tx(875,60,'2018 — 2026',24,muted,'m')
tx(49,158,'¿Dónde terminaron',80)
tx(49,237,'los equipos de Nunes?',80)
tx(55,294,'En 4 de los 6 torneos que cerró, su equipo acabó entre los cinco primeros.',30,ink,'r')
def axis(r):return 404+(21-r)*25
def group(y,finished):
 items=sorted((r for r in rows if (r[7]=='Sí')==finished),key=lambda r:(r[3],r[0]))
 color=teal if finished else '#625e59'
 w=303 if finished else 341
 box(54,y,w,44,color,22)
 tx(54+w/2,y+30,'Cerró con Nunes' if finished else 'Cerró con otro DT',26,'#ffffff','b',True)
 top=y+60
 for r in [20,15,10,5,1]:
  x=axis(r)
  tx(x,y+31,str(r)+'.º',21,muted,'m',True)
  box(x,top,1.6,66*len(items)-4,'#dcd7ce')
 for i,(year,club,league,rank,pts,pj,total,closed,last,url) in enumerate(items):
  cy=top+30+66*i
  name='Athletico' if club.startswith('Athletico') else club
  logo=ImageReader('escudos/'+name+'.png');lw,lh=logo.getSize();k=51/max(lw,lh)
  c.drawImage(logo,81-lw*k/2,1350-cy-lh*k/2,lw*k,lh*k,mask='auto')
  tx(122,cy-2,name,29,ink,'b',False,270)
  tx(123,cy+24,f'{year}  ·  {pj} de {total} PJ',20,muted,'m')
  x=axis(rank)
  box(404,cy-15,x-404,30,teal if finished else grey,5)
  tx(x+15,cy+12,f'{rank}.º',35,teal if finished else '#4f4b46')
group(332,True)
box(54,801,970,2,'#d3cec5')
group(821,False)
tx(54,1254,'PJ = partidos dirigidos por Nunes del total de liga del club.',25,ink,'r')
tx(54,1290,'Sporting Cristal · 3.º acumulado, 2.º en el Apertura y 4.º en el Clausura.',24,gray,'r')
tx(54,1325,'FotMob  /  Tablas de liga  /  Escudos de Wikipedia',20,muted,'m')
c.save()
doc=fitz.open(D/'Posiciones.pdf')
for k,f in [(1,D/'Posiciones.png'),(.6,'/tmp/echeck.png')]:doc[0].get_pixmap(matrix=fitz.Matrix(k,k)).save(f)
