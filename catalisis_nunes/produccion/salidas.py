from corte import dates,table
exec(open('barras.py').read().split('box(0,0,1080,1350,bg)')[0].replace('Posiciones.pdf','Salidas.pdf'))
clubs=[r for r in rows if r[7]=='No']
W=xl.Workbook(D/'Salidas.xlsx');sheet=W.add_worksheet('Comparativa')
head=W.add_format(dict(bg_color='#19283F',font_color='white',bold=True,align='center',valign='vcenter'))
cell=W.add_format(dict(align='center',valign='vcenter'))
for j,width in enumerate([10,28,17,14,13,14,14,14,15,15,17,14]):sheet.set_column(j,j,width)
sheet.write_row(0,0,['Liga','Club','Salida','PJ con DT','Pts.','Al salir','Final','Avance','PJ cierre','Pts. cierre','Resultados','Tabla final'],head)
sheet.set_row(0,30);sheet.freeze_panes(1,2);sheet.set_landscape();sheet.fit_to_pages(1,1)
box(0,0,1080,1350,bg)
tx(60,71,'catálisis',45);tx(300,67,'LIGA NACIONAL',22,muted,'m');tx(868,67,'2019–2026',24,muted,'m')
tx(56,174,'¿Dónde dejó Nunes',76);tx(56,253,'a sus equipos?',76)
tx(60,321,'En los cinco casos, el club terminó más arriba en la tabla.',34,gray,'r')
for x,color,lab in [(60,'#2464BD','Al salir Nunes'),(454,teal,'Al final de la liga')]:
 box(x,376,36,19,color,4);tx(x+53,397,lab,31)
tx(951,395,'AVANCE',22,muted,'m',True)
for i,(d,r) in enumerate(zip(dates,clubs)):
 y,name,league,fin,pts,pj,total,_,last,url=r
 club={'U. Católica':'Universidad Católica','LDU Quito':'LDU de Quito'}.get(name,name)
 board=table(d)[0];rank=[n for n,z in board].index(club)+1
 rec=board[rank-1][1];assert rec[4]==pj and rank>fin and str(y)==d[:4]
 srcurl='https://www.fotmob.com/leagues/'+('268/fixtures/serie-a' if y<2025 else '273/overview/primera-division' if y==2025 else '246/overview/serie')+'?season='+str(y)
 sheet.write_row(i+1,0,[y,club,d,pj,rec[0],rank,fin,rank-fin,total,pts],cell)
 sheet.write_url(i+1,10,srcurl,string='FotMob');sheet.write_url(i+1,11,url,string='Clasificación');sheet.set_row(i+1,29)
 sh=W.add_worksheet(str(y));sh.set_column('A:A',32);sh.set_column('B:G',14);sh.freeze_panes(2,1)
 sh.merge_range('A1:G1','Corte al '+d+' · Puntos obtenidos en cancha',head)
 sh.write_row(1,0,['Club','PJ','Puntos','Victorias','GF','GC','Diferencia'],head)
 for j,(n,(pt,v,dif,g,p,contra)) in enumerate(board,2):sh.write_row(j,0,[n,p,pt,v,g,contra,dif],head if n==club else cell)
 cy=496+149*i
 box(60,cy-69,960,2,'#dad6cf')
 name='Athletico' if name.startswith('Athletico') else name
 logo=ImageReader('escudos/'+name+'.png');w,h=logo.getSize();k=73/max(w,h)
 c.drawImage(logo,97-w*k/2,1350-cy-h*k/2,w*k,h*k,mask='auto')
 tx(157,cy-4,name,33,ink,'b',False,228);tx(157,cy+35,f'{y} · {pj} de {total} PJ',21,muted,'m')
 for n,z,col in [(rank,cy-22,'#2464BD'),(fin,cy+25,teal)]:
  length=(21-n)*19.8
  box(412,z-12,length,24,col,4)
  tx(425+length,z+11,f'{n}.º',32,col)
 tx(950,cy+13,'+'+str(rank-fin),40,ink,'b',True)
notes=['La posición de salida se calcula al cierre del día local del anuncio. Se incluyen los partidos disputados hasta entonces, no los aplazados a fechas posteriores.','Brasil desempata primero por victorias y después por diferencia de goles. En Chile y Ecuador la diferencia de goles resuelve los empates relevantes.','U. Católica fue 7.ª tras el 1-3 ante La Serena. Más tarde, Unión La Calera venció 1-0 a Iquique y la desplazó al 8.º lugar.','Las pestañas por año muestran los puntos en cancha, sin sanciones administrativas. El avance indica lugares ganados, no el efecto del relevo técnico.','Ecuador 2026 · Se compara la tabla de la fase inicial con el puesto final del hexagonal por el título. Fechas de salida según las notas del análisis de catálisis.']
for i,note in enumerate(notes,8):sheet.merge_range(i,0,i,11,note,W.add_format(dict(font_size=10,text_wrap=True,valign='vcenter',bg_color='#f4f1ec')));sheet.set_row(i,32)
W.close()
box(60,1167,960,2,'#dad6cf')
tx(60,1219,'Católica era 7.ª tras su partido y bajó a 8.ª esa noche.',32)
tx(60,1263,'Corte al cierre del día de salida. PJ = partidos dirigidos del total de liga.',25,gray,'r')
tx(60,1312,'FotMob · Tablas de liga · Escudos de Wikipedia',21,muted,'m')
c.save()
doc=fitz.open(D/'Salidas.pdf');doc[0].get_pixmap().save(D/'Salidas.png');doc[0].get_pixmap(matrix=fitz.Matrix(.5,.5)).save('/tmp/salprev.png')
