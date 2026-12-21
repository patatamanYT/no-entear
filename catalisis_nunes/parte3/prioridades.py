"""¿Lateral o extremo? Brecha de Tigres contra el resto de la liga, por posición. Correr desde catalisis_nunes/."""
import pandas as pd
j = pd.read_csv('datos/jugadores_apertura2026.csv')
j['tigres'] = j.equipo.str.contains('UANL')
G = {'Extremos': ['LW', 'RW', 'LM', 'RM'], 'Laterales': ['LB', 'RB', 'LWB', 'RWB'], 'Delanteros': ['ST', 'FW']}
TITULARES = {'Extremos': 2, 'Laterales': 2, 'Delanteros': 1}
for g, pos in G.items():
    d = j[j.posicion.isin(pos)].dropna(subset=['xg', 'xa'])
    for m in ('goles', 'xg', 'xa'):
        r = lambda x: 90 * x[m].sum() / x.minutos.sum()  # noqa: E731
        t, l = r(d[d.tigres]), r(d[~d.tigres])
        print(f'{g:10} {m:5} Tigres {t:.3f} resto {l:.3f} diferencia en 17 partidos {17*TITULARES[g]*(l-t):+.1f}')
