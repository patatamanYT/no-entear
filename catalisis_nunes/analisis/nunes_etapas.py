import pandas as pd, numpy as np, glob
ligas={'athletico':['liga_brasil_2018_equipos.csv','liga_brasil_2019_equipos.csv'],'corinthians':['liga_brasil_2020_equipos.csv'],
'gremio':['liga_brasil_2021_equipos.csv'],'ceara':['liga_brasil_2021_equipos.csv'],'sportingcristal':['liga_peru_2023_equipos.csv'],'botafogo':['liga_brasil_2023_equipos.csv'],
'ucatolica':['liga_chile_2024_equipos.csv','liga_chile_2025_equipos.csv'],'lduquito':['liga_ligapro_2025_equipos.csv','liga_ligapro_2026_equipos.csv']}
excl={('sportingcristal','2023-02-05'),('lduquito','2025-08-24'),('lduquito','2025-08-30')}
rows=[]
for club,lf in ligas.items():
    m=pd.read_csv(f'datos/nunes_{club}_partidos.csv')
    m=m[~m.fecha.isin([f for c,f in excl if c==club])]
    m['pts']=np.where(m.goles_favor>m.goles_contra,3,np.where(m.goles_favor==m.goles_contra,1,0))
    L=pd.concat([pd.read_csv('datos/'+f) for f in lf])
    for flag,d in m.groupby('dirigido_por_nunes'):
        rows.append(dict(club=club,quien='Nunes' if flag=='si' else 'otros',n=len(d),pos=d.posesion_pct.mean(),gf=d.goles_favor.mean(),gc=d.goles_contra.mean(),ppg=d.pts.mean(),
          liga_pos=L.posesion_pct_prom.mean(),liga_g=L.goles_favor_prom.mean(),
          pct_pos=(L.posesion_pct_prom<d.posesion_pct.mean()).mean(),pct_gc=(L.goles_contra_prom>d.goles_contra.mean()).mean(),pct_gf=(L.goles_favor_prom<d.goles_favor.mean()).mean()))
r=pd.DataFrame(rows).round(2); print(r.to_string())
# Recuperaciones en el tercio final (promedio de TEMPORADA completa: mezcla técnicos)
EQUIPO={'liga_brasil_2018_equipos.csv':'Athletico Paranaense','liga_brasil_2019_equipos.csv':'Athletico Paranaense',
 'liga_brasil_2020_equipos.csv':'Corinthians','liga_brasil_2021_equipos.csv':['Grêmio','Ceará'],
 'liga_brasil_2023_equipos.csv':'Botafogo','liga_chile_2024_equipos.csv':'Universidad Católica',
 'liga_chile_2025_equipos.csv':'Universidad Católica','liga_ligapro_2025_equipos.csv':'LDU de Quito',
 'liga_ligapro_2026_equipos.csv':'LDU de Quito'}
for f,eqs in EQUIPO.items():
    L=pd.read_csv('datos/'+f); r=L.recuperaciones_campo_rival_prom
    for e in ([eqs] if isinstance(eqs,str) else eqs):
        v=L.set_index('equipo').recuperaciones_campo_rival_prom[e]
        print(f, e, v, 'lugar', int((r>v).sum())+1, '/', int(r.notna().sum()))
