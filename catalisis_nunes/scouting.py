"""Ejecutar desde la raíz. Insumos congelados, resultados exploratorios."""
from pathlib import Path
import pandas as pd
import xlsxwriter
from datos_cruce import read,t,a,l,group,avg,r
out=Path('scouting');out.mkdir(exist_ok=True)
u=read('apertura2026')
roles={'Laterales':'LB RB','Extremos':'LW RW','Nueves':'ST'}
metrics=['pases_clave','xa','centros_precisos','regates_exitosos','tiros','xg','toques_area_rival','recuperaciones','duelos_ganados','entradas','intercepciones','recuperaciones_campo_rival']
duo={'Laterales':['pases_clave','xa'],'Extremos':['xg','regates_exitosos'],'Nueves':['xg','toques_area_rival']}
def per90(x):
 x=x.copy()
 for m in metrics:x[m+'_90']=90*x[m]/x.minutos
 return x
def guardar(d,name):
 d.to_csv(out/(name+'.csv'),encoding='utf-8-sig',index=False,float_format='%.5f')
def filtrar(rol,corte):
 x=per90(group(u,roles[rol]))
 x=x[x.minutos.ge(corte)&~x.equipo.str.contains('UANL')].copy()
 f,g=[m+'_90' for m in duo[rol]]
 ok=x[[f,g]].notna().all(axis=1)
 vals=x.loc[ok]
 p=vals[f].quantile(.75);q=vals[g].median()
 x['revision']='Fuera del filtro'
 x.loc[~ok,'revision']='Falta dato'
 x.loc[ok&x[f].ge(p)&x[g].ge(q),'revision']='Revisar video'
 x['clubes']=x.equipo.str.contains('/').map({True:'Mixto',False:'Único'})
 cols=['jugador','equipo','posicion','edad','minutos','revision','clubes',f,g]+[m+'_90' for m in metrics if m+'_90' not in [f,g]]
 return x[cols].sort_values([f,g],ascending=False),[rol,corte,len(x),len(vals),f,p,g,q,x.revision.eq('Revisar video').sum()]
sheets={};summary=[];selected=[]
plant=per90(t[t.posicion!='GK']).sort_values(['posicion','minT'],ascending=[True,False])
assert len(plant)==19 and plant.golesT.sum()==18 and len(u)==400
assert round(avg(group(t,'LB RB'),'pases_clave'),2)==.49
assert len(plant[plant.equipo.str.contains('/')])==3
sheets['Plantel']=plant[['jugador','posicion','equipo','minT','golesT','asistenciasT','minutos']+[m+'_90' for m in metrics]]
ref=r.reset_index().merge(u[u.equipo.str.contains('UANL')][['jugador','minutos','goles','asistencias']],on='jugador',validate='one_to_one')
for key in ['minutos','goles','asistencias']:ref[key+'_anterior']=ref[key]-ref[key+'_tigres']
sheets['Refuerzos']=ref
for rol in roles:
 for corte in [450,600,900]:
  x,stats=filtrar(rol,corte);summary.append(stats)
  if corte==600:sheets[rol]=x
  selected.append(x[x.revision=='Revisar video'].assign(rol=rol,corte=corte))
sheets['Cortes']=pd.DataFrame(summary,columns=['rol','minimo','externos','completos','principal','p75','apoyo','mediana','pasan'])
sheets['Sensibilidad']=pd.concat(selected,ignore_index=True)[['rol','corte','jugador','equipo','posicion','minutos']+[m+'_90' for m in metrics]]
sheets['Referencias']=pd.DataFrame([[name,role,len(group(d,role)),m,group(d,role)[m].count(),avg(group(d,role),m)] for name,d in [('Tigres AP26',t),('Athletico 2019',a),('LDU 2025',l)] for role in ['LB RB','DM CM','AM','LW RW','ST'] for m in ['pases_clave','tiros','regates_exitosos','recuperaciones']],columns=['club','rol','jugadores','metrica','con_dato','por_90'])
for name,d in sheets.items():guardar(d,name)
w=xlsxwriter.Workbook(out/'Scouting_Tigres.xlsx',{'strings_to_urls':False})
top=w.add_format(dict(bg_color='#142C49',font_color='white',bold=True,font_size=14,valign='vcenter',indent=1))
head=w.add_format(dict(bg_color='#235DAE',font_color='white',bold=True,valign='vcenter',indent=1))
formats={(i,j):w.add_format(dict(bg_color=['#F4F1EC','#FFFFFF'][i],num_format='0.00' if j else 'General',valign='vcenter',indent=1)) for i in range(2) for j in range(2)}
s=w.add_worksheet('Leer primero');s.set_column(0,0,123);s.hide_gridlines(2)
for i,line in enumerate(['catálisis   /   Tigres · Scouting preliminar','FotMob según el paquete de Jaime · Liga MX · Apertura 2026 · J1–J17. No hay verificación externa de mercado.','Plantel · minT, golesT y asistenciasT solo con Tigres. Las tasas _90 usan el torneo completo, incluidos clubes previos.','Refuerzos · Los totales del equipo anterior se obtienen por diferencia. Los partidos son solo con Tigres.','Laterales, Extremos y Nueves · Externos con 600 minutos o más. Los clubes son los registrados en el corte.','Revisar video · Principal en el cuartil superior y apoyo al menos en la mediana entre quienes tienen ambos datos.','Cortes · Tamaño, métricas y umbrales. Sensibilidad · Quién pasa al recalcular con 450, 600 y 900 minutos.','No se imputa ningún blanco. Las decisiones se calculan antes de redondear. Las tasas son por 90 minutos.','Referencias · Promedios ponderados por minutos con dato. Tigres incluye las filas mixtas en ataque.','No equivale a interés del club ni a disponibilidad. Validar partidos completos, contratos, costos y registro.']):
 s.write(i,0,line,top if i==0 else formats[i%2,0]);s.set_row(i,33)
for name,d in sheets.items():
 s=w.add_worksheet(name);s.hide_gridlines(2);s.freeze_panes(2,2);s.set_row(0,32);s.set_row(1,26)
 s.merge_range(0,0,0,len(d.columns)-1,'catálisis    /    '+name+'     ·     AP26    /    FotMob',top)
 for j,col in enumerate(d):
  s.set_column(j,j,max(13,len(col)+6,max(d[col].astype(str).str.len(),default=1)+5 if d[col].dtype=='object' else 14))
  s.write(1,j,col,head)
 for i,row in enumerate(d.itertuples(index=False,name=None),2):
  s.set_row(i,22)
  for j,v in enumerate(row):
   s.write(i,j,None if pd.isna(v) else v,formats[i%2,int(d.columns[j].endswith('_90') or d.columns[j] in ['mediana','p75'])])
 s.autofilter(1,0,len(d)+1,len(d.columns)-1)
w.close()
print(sheets['Cortes'].to_string(index=False))
for rol in roles:
 x=sheets[rol];print(x[x.revision=='Revisar video'].iloc[:,0:9].round(3).to_string(index=False))
