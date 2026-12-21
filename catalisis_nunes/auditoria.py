from datos_cruce import *
from pathlib import Path
from scipy.stats import poisson
import numpy as np
out=Path('referencias')
partidos=[]
for club in ['athletico','corinthians','gremio','ceara','sportingcristal','botafogo','ucatolica','lduquito']:
 x=pd.read_csv('datos/nunes_'+club+'_partidos.csv')
 x=x[x.dirigido_por_nunes.eq('si')].copy()
 if club=='lduquito': x=x[~x.fecha.isin(['2025-08-24','2025-08-30'])]
 if club=='sportingcristal': x=x[x.fecha!='2023-02-05']
 x['club']=club
 x['pts']=np.select([x.goles_favor>x.goles_contra,x.goles_favor==x.goles_contra],[3,1],0)
 x['grupo']='35+' if len(x)>=35 else 'hasta 20'
 partidos.append(x)
p=pd.concat(partidos)
assert len(p)==210
def output(df,n):df.to_csv(out/(n+'.csv'),index=False,encoding='utf-8-sig',float_format='%.6f')
output(p,'partidos210')
print('Club, puntos y formaciones de inicio')
for club,x in p.groupby('club',sort=False):
 print(club,len(x),x.pts.sum(),round(x.pts.mean(),4),x.formacion.value_counts(dropna=False).to_dict(), 'xG disponibles',x.xg_favor.count())
print('Totales',p.formacion.value_counts(dropna=False).to_dict())
print(p.groupby('grupo').pts.agg(['size','sum','mean']))
print('LDU 2026',p.query("club=='lduquito' and temporada==2026").goles_contra.agg(['count','sum','mean']))
q=pd.read_csv('datos/xg_tigres_apertura2026.csv')
q['pts']=np.select([q.gf>q.gc,q.gf==q.gc],[3,1],0)
for i,row in q.iterrows():
 k=np.arange(60);pm=poisson.pmf(k,row.xg_tigres)
 q.loc[i,'p_victoria']=pm@poisson.cdf(k-1,row.xga_tigres)
 q.loc[i,'p_empate']=pm@poisson.pmf(k,row.xga_tigres)
q['pts_modelo']=3*q.p_victoria+q.p_empate
output(q,'Tigres17')
print(q.groupby('condicion')[['gf','gc','xg_tigres','xga_tigres','pts','pts_modelo']].mean())
print(q[['gf','gc','xg_tigres','xga_tigres','pts','pts_modelo']].sum())
print('P(GF<=18)',poisson.cdf(q.gf.sum(),q.xg_tigres.sum()))
e=pd.read_csv('datos/equipos_apertura2026.csv')
for v in ['goles_favor','goles_contra','xg_favor','xg_contra','posesion_pct','recuperaciones_campo_rival_prom']:
 print(v,'UANL',e.loc[e.equipo=='UANL',v].item(),'media',e[v].mean(),'puesto',e[v].rank(method='min',ascending='contra' in v)[e.equipo=='UANL'].item())
b=pd.read_csv('datos/liga_ligapro_2026_equipos.csv')
b['fallos']=b.big_chances_falladas_sofascore/b.big_chances_sofascore
for v in ['fallos','tiros_prom_sofascore','xg_favor_sofascore_prom','goles_contra_prom']:
 print(v,'LDU',b.loc[b.equipo=='LDU de Quito',v].item(),'media',b[v].mean(),'puesto',b[v].rank(method='min',ascending=v in ['fallos','goles_contra_prom'])[b.equipo=='LDU de Quito'].item())
for name,x in [('Athletico',a),('Cristal',read('sportingcristal_2023')),('LDU',l),('Tigres',t)]:
 m='golesT' if name=='Tigres' else 'goles'
 print(name,'goles por banda, punta, medio, defensa',*[group(x,g)[m].sum() for g in ['LW RW LM RM','ST FW','AM CM DM MF','LB CB RB DF']])
cb=group(read('apertura2026'),'CB');cb=cb[cb.minutos>=450].copy()
for k in ['duelos_ganados','recuperaciones']:
 cb[k+'_90']=90*cb[k]/cb.minutos;cb[k+'_puesto']=cb[k+'_90'].rank(ascending=False,method='min')
 print(k,cb[k].count(),cb[k+'_90'].median())
output(cb[['jugador','equipo','minutos','duelos_ganados_90','duelos_ganados_puesto','recuperaciones_90','recuperaciones_puesto']],'Centrales450')
for v in [t,a,l]:
 b=group(v,'LB RB');print('Laterales',len(b),avg(b,'pases_clave'),avg(b[b.minutos>=600],'pases_clave'))
