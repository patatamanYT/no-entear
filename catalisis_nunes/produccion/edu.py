import glob,pandas as pd,xlsxwriter as xl,fitz
from pathlib import Path
D=Path('../shared/downloads/Edu')
rows=[]
for key,name,league,years in [('athletico','Athletico Paranaense','Brasil',[(2018,7),(2019,5)]),('corinthians','Corinthians','Brasil',[(2020,12)]),('gremio','Grêmio','Brasil',[(2021,17)]),('ceara','Ceará','Brasil',[(2021,11)]),('sportingcristal','Sporting Cristal','Perú',[(2023,3)]),('botafogo','Botafogo','Brasil',[(2023,5)]),('ucatolica','U. Católica','Chile',[(2024,5),(2025,2)]),('lduquito','LDU Quito','Ecuador',[(2025,2),(2026,4)])]:
 for y,rank in years:
  df=pd.read_csv('datos/nunes_'+key+'_partidos.csv').sort_values('fecha')
  x=df[df.temporada==y]
  z=x[x.dirigido_por_nunes.eq('si')&~x.fecha.isin(['2025-08-24','2025-08-30','2023-02-05'])]
  pts=int((x.goles_favor>x.goles_contra).sum()*3+(x.goles_favor==x.goles_contra).sum())
  last=z.fecha.iloc[-1]
  url={'Brasil':f'https://en.wikipedia.org/wiki/{y}_Campeonato_Brasileiro_S%C3%A9rie_A','Chile':f'https://en.wikipedia.org/wiki/{y}_Chilean_Primera_Divisi%C3%B3n','Perú':'https://es.wikipedia.org/wiki/Liga_1_2023_(Per%C3%BA)','Ecuador':f'https://es.wikipedia.org/wiki/Serie_A_de_Ecuador_{y}'}[league]
  rows.append([y,name,league,rank,pts,len(z),len(x),'Sí' if last==x.fecha.iloc[-1] else 'No',last,url])
assert sum(r[5] for r in rows)==210 and sum(r[7]=='Sí' for r in rows)==6
assert [r[4] for r in rows]==[57,64,51,43,50,71,64,46,58,69,63]
w=xl.Workbook(D/'Nunes.xlsx')
s=w.add_worksheet('Liga nacional');s.hide_gridlines(2);s.freeze_panes(4,2);s.set_landscape();s.fit_to_pages(1,1)
for j,width in enumerate([10,27,13,13,13,14,12,15,19,15]):s.set_column(j,j,width)
def fmt(bg,fg,b=False,left=False,sz=11):
 return w.add_format(dict(bg_color=bg,font_color=fg,bold=b,align='left' if left else 'center',valign='vcenter',font_size=sz,indent=1 if left else 0))
title=fmt('#14151A','#ffffff',1,1,16);sub=fmt('#f4f1ec','#333333',0,1,11);hh=fmt('#275aa6','#ffffff',1)
s.merge_range('A1:J1','catálisis    /    Tiago Nunes en primera división nacional    ·    2018–2026',title);s.set_row(0,35)
s.merge_range('A2:J2','El puesto y los puntos son del club al final del torneo. Filtra «¿Cerró?» por Sí para ver los seis cierres con Nunes.',sub);s.set_row(1,28)
s.write_row(3,0,['Año','Club','País','Puesto','Pts. club','PJ Nunes','PJ club','¿Cerró?','Último PJ DT','Tabla'],hh);s.set_row(3,27)
for i,r in enumerate(rows,4):
 s.set_row(i,25)
 for j,v in enumerate(r[:-1]):s.write(i,j,v,fmt('#ffffff' if i%2 else '#f3f6fa','#10734a' if r[7]=='Sí' and j in (3,7) else '#202431',j in (3,7),j==1))
 s.write_url(i,9,r[-1],string='Ver tabla')
s.autofilter('A4:J15')
notes=['Perú 2023 · Sporting Cristal terminó 2.º en el Apertura (35 pts.), 4.º en el Clausura (36 pts.) y 3.º en el acumulado (71 pts.).','Se cuentan 35 partidos en cancha de Cristal. La tabla incluye el 3-0 administrativo ante Alianza Lima del 5 de febrero.','Ecuador · LDU fue 3.º en la fase inicial y 2.º en el hexagonal final de 2025. En 2026 fue 5.º y 4.º, respectivamente.','LDU 2025 · Se incluye el 14 de junio según FotMob. El asistente dirigió el 24 y 30 de agosto. Esos dos partidos se excluyen.','Solo ligas nacionales de los ocho clubes del análisis. Sin copas ni estatales. El puesto final no indica dónde dejó al equipo al salir.','Fuentes · Partidos de FotMob aportados para catálisis y tablas históricas enlazadas en cada fila. Crédito sugerido: catálisis.']
for i,v in enumerate(notes,16):s.merge_range(i,0,i,9,v,sub);s.set_row(i,24)
w.close()
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
for k,f in zip('brm',['I800','I500','J700']):fm.registerFont(TTFont(k,'fonts/'+f+'.ttf'))
c=Canvas(str(D/'Nunes.pdf'),pagesize=(1080,1350));c.setTitle('Tiago Nunes en liga | catálisis')
ink='#16151a';gray='#514e49';green='#117445';blue='#235dae'
def box(x,y,w,h,color,r=0):
 c.setFillColor(HexColor(color));c.roundRect(x,1350-y-h,w,h,r,fill=1,stroke=0)
def tx(x,y,v,z=30,k=ink,f='b',center=False,m=975):
 v=str(v);z=min(z,m/fm.stringWidth(v,f,1));c.setFillColor(HexColor(k));c.setFont(f,z);c.drawString(x-(fm.stringWidth(v,f,z)/2 if center else 0),1350-y,v)
box(0,0,1080,1350,'#f4f1ec')
tx(55,69,'catálisis',46);tx(286,64,'|  TIAGO NUNES   ·   LIGA NACIONAL   /   2018–2026',24,gray,'m')
tx(51,169,'¿En qué lugar terminaron',72);tx(51,247,'los equipos de Nunes?',72)
tx(55,305,'Dirigió la última jornada en 6 de 11 torneos de liga.',36,blue)
tx(55,350,'El puesto final es del club. La última columna indica si Nunes cerró el torneo.',27,gray,'r')
for x,lab in [(100,'AÑO'),(260,'CLUB'),(640,'LUGAR'),(798,'PJ DEL DT'),(966,'¿CERRÓ?')]:tx(x,409,lab,24,gray,'m',x!=260)
for i,(year,club,league,rank,pts,pj,total,closed,last,url) in enumerate(rows):
 y=425+i*64;yes=closed=='Sí';col=green if yes else gray
 box(47,y,986,60,'#e1f1e6' if yes else '#fcfbf8',9)
 tx(103,y+41,year,27,gray,'m',True)
 logo=ImageReader('escudos/'+('Athletico' if club.startswith('Athletico') else club)+'.png');w,h=logo.getSize();k=46/max(w,h);c.drawImage(logo,203-w*k/2,1350-y-30-h*k/2,w*k,h*k,mask='auto')
 tx(258,y+41,club,30,ink,'b',False,320);tx(640,y+43,f'{rank}.º',36,col,'b',True);tx(798,y+41,f'{pj} de {total}',26,ink,'r',True);tx(966,y+41,closed,29,col,'b',True)
tx(54,1185,'Sporting Cristal 2023 · 2.º en el Apertura y 4.º en el Clausura.',31)
tx(54,1228,'El 3.º es el acumulado. Un partido se resolvió en la mesa.',28,gray,'r')
tx(54,1282,'Solo primera división nacional. Sin estatales ni copas.',25,gray,'r')
tx(54,1320,'FotMob · Tablas históricas de liga · Escudos de Wikipedia',22,gray,'m')
c.save()
doc=fitz.open(D/'Nunes.pdf');doc[0].get_pixmap().save(D/'Nunes.png');doc[0].get_pixmap(matrix=fitz.Matrix(.5,.5)).save('/tmp/eduv.png')
