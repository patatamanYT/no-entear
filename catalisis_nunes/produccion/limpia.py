import entrada as e
exec(open('barras.py').read().split('box(0,0,1080,1350,bg)')[0].replace('Posiciones.pdf','Trayectoria_limpia.pdf'))
arr={0:'2018-06-27',4:'2021-08-30',6:'2023-11-16',7:'2024-03-22',9:'2025-06-06'}
out=iter(e.dates)
w=xl.Workbook(D/'Trayectoria_limpia.xlsx')
s=w.add_worksheet('Trayectoria');s.hide_gridlines(2);s.freeze_panes(3,2);s.set_landscape();s.fit_to_pages(1,1)
head=w.add_format({'bg_color':'#142e4b','font_color':'white','bold':1,'align':'center','valign':'vcenter'})
cell=w.add_format({'align':'center','valign':'vcenter'})
for j,width in enumerate([10,26,14,16,18,16,14,14,12,11,13,14]):s.set_column(j,j,width)
s.merge_range('A1:L1','catálisis   /   Tiago Nunes en primera división nacional    ·    2018–2026',head)
s.set_row(0,35)
s.write_row(2,0,['Año','Equipo','País','Corte llegada','Al recibir','Corte salida','Al salir','Final','PJ Nunes','PJ club','Resultados','Tabla final'],head)
box(0,0,1080,1350,bg)
tx(51,66,'catálisis',45);tx(288,62,'LIGA NACIONAL',23,muted,'m');tx(860,62,'2018–2026',24,muted,'m')
tx(50,158,'Tiago Nunes,',76);tx(50,239,'del inicio al cierre',76)
for x,name,col in [(56,'Cerró Nunes',teal),(385,'Cerró otro técnico','#928d85')]:
 box(x,289,32,19,col,5);tx(x+46,309,name,28)
for x,h in [(52,'CLUB'),(402,'RECIBIÓ'),(550,'DEJÓ'),(748,'LUGAR FINAL'),(965,'PJ NUNES')]:tx(x,374,h,21,muted,'m',x!=52)
box(54,392,972,2,'#d4d0c7')
for i,(y,name,country,r,pts,pj,total,yes,last,url) in enumerate(rows):
 e.ecu=country=='Ecuador'
 full={'U. Católica':'Universidad Católica','LDU Quito':'LDU de Quito'}.get(name,name)
 d=arr.get(i);f=next(out) if yes=='No' else None
 def pos(day):
  q=e.table(day)[0]
  return [n for n,v in q].index(full)+1
 a=pos(d) if d else 'Desde el inicio'
 b=pos(f) if f else 'Cerró'
 print(name,y,a,b,r)
 srcurl='https://www.fotmob.com/leagues/'+{'Brasil':'268/fixtures/serie-a','Chile':'273/overview/primera-division','Ecuador':'246/overview/serie','Perú':'230/overview/liga-1'}[country]+'?season='+str(y)
 s.write_row(i+3,0,[y,full,country,d or '',a,f or '',b,r,pj,total],cell);s.set_row(i+3,26)
 if d or f:s.write_url(i+3,10,srcurl,string='FotMob')
 s.write_url(i+3,11,url,string='Posiciones')
 cy=435+73*i
 if name.startswith('Athletico'):name='Athletico'
 logo=ImageReader('escudos/'+name+'.png');lw,lh=logo.getSize();k=47/max(lw,lh)
 c.drawImage(logo,75-lw*k/2,1350-cy-lh*k/2,lw*k,lh*k,mask='auto')
 tx(113,cy-2,name,27,ink,'b',False,211);tx(114,cy+23,str(y)+' · '+country,20,muted,'r')
 if d:tx(402,cy+10,f'{a}.º',30,ink,'b',True)
 else:tx(402,cy+8,'Inicio',24,muted,'r',True)
 if f:tx(550,cy+10,f'{b}.º',30,ink,'b',True)
 else:tx(550,cy+8,'Cerró',24,teal,'r',True)
 length=(21-r)*11.45
 box(622,cy-11,length,22,teal if not f else '#928d85',5)
 tx(634+length,cy+10,f'{r}.º',29,teal if not f else gray)
 tx(965,cy+9,f'{pj}/{total}',25,gray,'m',True)
box(54,1207,972,2,'#d4d0c7')
tx(54,1248,'Inicio = desde el arranque de la liga. Cerró = dirigió el último partido.',25,gray,'r')
tx(54,1285,'Puestos al cierre del día. PJ Nunes = partidos dirigidos del total del club.',24,gray,'r')
tx(54,1323,'FotMob · Tablas de liga · Cristal por acumulado · Escudos de Wikipedia',20,muted,'m')
for j,n in enumerate(['Los cortes incluyen los resultados del día local del anuncio. Inicio indica que ya dirigía al club al arrancar esa liga. Cerró indica que dirigió el último partido.', 'Botafogo · El 16 de noviembre de 2023 tenía 60 puntos en 33 partidos. Palmeiras llevaba 62 en 34. Nunes sumó cuatro empates y una derrota.', 'U. Católica · El 22 de marzo de 2024 dirigió el interino. El 25 de mayo de 2025 la UC era 7.ª tras su partido y bajó a 8.ª esa noche.', 'Cristal · Tabla acumulada. Un partido administrativo sin jugar. LDU 2025 · Dos partidos dirigidos por el asistente no cuentan en los 24.', 'Se usan resultados por fecha de FotMob. Brasil desempata por victorias y diferencia de goles. En Chile y Ecuador se usó diferencia de goles y goles a favor.']):
 s.merge_range(15+j,0,15+j,11,n,w.add_format({'text_wrap':True,'font_size':10,'valign':'vcenter'}));s.set_row(15+j,32)
w.close();c.save()
doc=fitz.open(D/'Trayectoria_limpia.pdf')
doc[0].get_pixmap().save(D/'Trayectoria_limpia.png')
doc[0].get_pixmap(matrix=fitz.Matrix(.55,.55)).save('/tmp/ft.png')
