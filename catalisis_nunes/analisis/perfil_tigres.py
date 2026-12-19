import pandas as pd, numpy as np
J=pd.read_csv('datos/jugadores_apertura2026.csv')
grp={'ST':'DEL','FW':'DEL','LW':'EXT','RW':'EXT','AM':'EXT','LM':'EXT','RM':'EXT','LB':'LAT','RB':'LAT','LWB':'LAT','RWB':'LAT','DM':'MED','CM':'MED','MF':'MED','CB':'CEN'}
J['g']=J.posicion.map(grp); J['def']=J.entradas+J.intercepciones
mets={'DEL':['xg','tiros','toques_area_rival','recuperaciones_campo_rival','duelos_ganados','recuperaciones'],
 'EXT':['regates_exitosos','pases_clave','xa','xg','toques_area_rival','recuperaciones_campo_rival','recuperaciones'],
 'LAT':['centros_precisos','pases_clave','xa','def','recuperaciones','regates_exitosos'],
 'MED':['recuperaciones','def','duelos_ganados','pases_clave','xa','recuperaciones_campo_rival'],
 'CEN':['duelos_ganados','intercepciones','recuperaciones','entradas']}
import sys; MIN=int(sys.argv[1]) if len(sys.argv)>1 else 600
for g,ms in mets.items():
    B=J[(J.g==g)&(J.minutos>=MIN)].copy()
    out=[]
    for m in ms:
        v=B[m]/B.minutos*90; B['p_'+m]=v.rank(pct=True)*100; B['v_'+m]=v
    T=B[B.equipo.str.contains('UANL')]
    print(f'\n== {g} (n liga={len(B)}, {MIN}+ min) — percentil en liga (valor por 90)')
    for _,r in T.iterrows():
        s=', '.join(f"{m}:{'—' if pd.isna(r['p_'+m]) else int(round(r['p_'+m]))}({'' if pd.isna(r['v_'+m]) else round(r['v_'+m],2)})" for m in ms)
        print(f"{r.jugador} [{r.posicion}, {r.edad}a, {r.minutos}m] {s}")
    print('  n con dato:',{m:int(B[m].notna().sum()) for m in ms})
# also Tigres with 300-599
print(J[J.equipo.str.contains('UANL')&(J.minutos<MIN)][['jugador','posicion','minutos']].to_string())
