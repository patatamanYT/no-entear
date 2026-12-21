"""Parte 3: laterales y carrileros de la Liga MX, Apertura 2026. Correr desde catalisis_nunes/.
Amplía scouting.py: agrega carrileros (Nunes abrió con 3 o 5 atrás en 32 de 43 juegos en LDU),
separa por banda y mide el peso de los laterales dentro de su equipo."""
import pandas as pd

j = pd.read_csv('datos/jugadores_apertura2026.csv')
for m in ['pases_clave', 'xa', 'centros_precisos', 'toques_area_rival', 'duelos_ganados', 'recuperaciones',
          'entradas', 'intercepciones']:
    j[m + '_90'] = 90 * j[m] / j.minutos
j['tigres'] = j.equipo.str.contains('UANL')
j['banda'] = j.posicion.map({'LB': 'Izquierda', 'LWB': 'Izquierda', 'RB': 'Derecha', 'RWB': 'Derecha'})
lat = j[j.banda.notna()]
tasa = lambda d: 90 * d.pases_clave.sum() / d.minutos.sum()  # noqa: E731

lb = lat[lat.posicion.isin(['LB', 'RB'])].dropna(subset=['pases_clave'])
eq = lb[~lb.equipo.str.contains('/')].groupby('equipo').apply(tasa, include_groups=False).sort_values()
print('Pases para tiro por 90 de los laterales, por equipo\n', eq.round(2).to_string())
assert eq.index[0] == 'UANL'
for b, d in lb.groupby('banda'):
    print(b, 'Tigres', round(tasa(d[d.tigres]), 2), 'resto', round(tasa(d[~d.tigres]), 2))

filas = []
for corte in (450, 600, 900):
    f = lat[(lat.minutos >= corte) & ~lat.tigres].dropna(subset=['pases_clave', 'xa'])
    p, q = f.pases_clave_90.quantile(.75), f.xa_90.median()
    ok = f[(f.pases_clave_90 >= p) & (f.xa_90 >= q)].sort_values('pases_clave_90', ascending=False)
    print(corte, len(f), round(p, 3), round(q, 3), list(ok.jugador))
    filas.append(ok.assign(corte=corte))
cols = ['corte', 'jugador', 'equipo', 'posicion', 'banda', 'edad', 'minutos', 'goles', 'asistencias', 'pases_clave'] + \
       [c for c in j if c.endswith('_90')]
pd.concat(filas)[cols].to_csv('parte3/filtro_con_carrileros.csv', index=False, float_format='%.4f')
