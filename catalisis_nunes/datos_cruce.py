import pandas as pd
def read(s):return pd.read_csv('datos/jugadores_'+s+'.csv')
t=read('apertura2026')
t=t[t.equipo.str.contains('UANL')].copy()
r=pd.read_csv('datos/refuerzos_tigres_apertura2026.csv').set_index('jugador')
t['minT']=t.jugador.map(r.minutos_tigres).fillna(t.minutos).astype(int)
for c in ['goles','asistencias']:t[c+'T']=t.jugador.map(r[c+'_tigres']).fillna(t[c])
a=read('athletico_2019');l=read('ldu_2025')
groups=['CB','LB RB','DM CM AM','LW RW','ST']
metrics=['recuperaciones','pases_clave','regates_exitosos','centros_precisos','tiros']
def group(x,g):return x[x.posicion.isin(g.split())].sort_values('minutos',ascending=False)
def avg(x,m):
 y=x.dropna(subset=[m]);return 90*y[m].sum()/y.minutos.sum() if len(y) else float("nan")
def rates(x):return x[metrics].div(x.minutos,axis=0)*90
if __name__=='__main__':
 for g in groups:
  u=group(t,g).set_index('jugador');print(g)
  print(rates(u).round(2).to_string())
  for q in [a,l]:
   v=group(q,g);print(len(v),[round(avg(v,m),2) for m in metrics])
 print(t[['jugador','minT','golesT','asistenciasT']])
