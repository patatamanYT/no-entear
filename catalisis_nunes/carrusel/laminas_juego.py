"""Láminas 5 (su dibujo) y 6 (quién mete los goles) del carrusel de Tiago Nunes.
Correr desde catalisis_nunes/:  python carrusel/laminas_juego.py
Datos: columna `formacion` de datos/nunes_*_partidos.csv y datos/jugadores_*.csv (FotMob).
"""
import os
import sys

import pandas as pd
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch
from matplotlib.lines import Line2D

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estilo import Lamina, C, L, MONO  # noqa: E402

VERDE, NARANJA, AMBAR, AZUL, MORADO = (C.COLORES[c][0] for c in ('verde', 'naranja', 'ambar', 'azul', 'morado'))
FONDO_BARRA = '#ebe7df'
TOTAL = 10

ETAPAS = [('Athletico', 'athletico', '2018–19'), ('Corinthians', 'corinthians', '2020'), ('Grêmio', 'gremio', '2021'),
          ('Ceará', 'ceara', '2021'), ('Sporting Cristal', 'sportingcristal', '2023'), ('Botafogo', 'botafogo', '2023'),
          ('U. Católica', 'ucatolica', '2024–25'), ('LDU Quito', 'lduquito', '2025–26')]
EXCLUIR = {'sportingcristal': {'2023-02-05'}, 'lduquito': {'2025-08-24', '2025-08-30'}}


def barra(s, x, y, w, h, color):
    s.fig.add_artist(Rectangle((x, y - h / 2), w, h, transform=s.fig.transFigure, facecolor=color, edgecolor='none'))


# ── Datos de formaciones ───────────────────────────────────────────────────
F = []
todas = []
for club, k, anios in ETAPAS:
    m = pd.read_csv(f'datos/nunes_{k}_partidos.csv')
    m = m[(m.dirigido_por_nunes == 'si') & ~m.fecha.isin(EXCLUIR.get(k, set()))]
    f = m.formacion.dropna()
    todas += list(f)
    vc = f.value_counts()
    F.append(dict(club=club, anios=anios, n=len(f), cuatro=f.str.startswith('4').sum(), top=vc.index[0],
                  top_n=int(vc.iloc[0])))
F = pd.DataFrame(F)
todas = pd.Series(todas)
n_tot = len(todas)
n_4231_433 = todas.isin(['4-2-3-1', '4-3-3']).sum()
print(F.to_string(), '\n4-2-3-1 o 4-3-3:', n_4231_433, 'de', n_tot)
assert n_tot == 210
clubes_cuatro = F[F.cuatro / F.n >= 0.8]
assert list(clubes_cuatro.club) == ['Athletico', 'Corinthians', 'Grêmio', 'Ceará', 'Sporting Cristal', 'U. Católica']
ldu = F[F.club == 'LDU Quito'].iloc[0]


def cancha(s, x, y, w, h, lineas, color, titulo, sub):
    """Media cancha vertical con los puntos de una formación (portero abajo)."""
    s.fig.add_artist(FancyBboxPatch((x, y), w, h, transform=s.fig.transFigure, boxstyle='round,pad=0,rounding_size=0.01',
                                    facecolor='#eef3ea', edgecolor='#c9d6c2', linewidth=1.2))
    s.fig.add_artist(Line2D([x, x + w], [y + h * 0.55, y + h * 0.55], transform=s.fig.transFigure, color='#c9d6c2',
                            lw=1))
    s.fig.add_artist(Rectangle((x + w * 0.3, y), w * 0.4, h * 0.09, transform=s.fig.transFigure, facecolor='none',
                               edgecolor='#c9d6c2', lw=1))
    filas = [1] + lineas
    for i, nfila in enumerate(filas):
        yy = y + h * (0.07 + i * 0.86 / (len(filas) - 1))
        for j in range(nfila):
            xx = x + w * (j + 1) / (nfila + 1)
            s.fig.add_artist(Circle((xx, yy), 0.011, transform=s.fig.transFigure, facecolor=C.INK if i == 0 else color,
                                    edgecolor='white', lw=1.5))
    s.texto(x + w / 2, y + h + 0.038, titulo, fontsize=26, fontweight='heavy', ha='center', color=color)
    s.texto(x + w / 2, y + h + 0.014, sub, fontsize=11, ha='center', color=C.INK_SUB, family=MONO)


# ── Lámina 5: su dibujo ────────────────────────────────────────────────────
s = Lamina('TIAGO NUNES · CÓMO JUEGA', f'5/{TOTAL}')
s.titulo(['Su dibujo,', 'y cómo cambió'])
s.texto(L, 0.705, 'Formación con la que salió en cada partido de liga que dirigió (210 partidos).', fontsize=15)

wc, hc = 0.24, 0.20
cancha(s, L + 0.04, 0.425, wc, hc, [4, 2, 3, 1], AZUL, '4-2-3-1 / 4-3-3',
       f'{n_4231_433} de {n_tot} partidos')
cancha(s, 1 - L - 0.04 - wc, 0.425, wc, hc, [3, 4, 3], AMBAR, '3-4-3 y variantes', 'su LDU, 2025–26')
s.texto(0.5, 0.52, '→', fontsize=40, ha='center', va='center', color=C.INK_MUTED)
s.texto(0.5, 0.485, 'en LDU', fontsize=11, ha='center', color=C.INK_MUTED, family=MONO)

# Una fila por club: parte de partidos con 4 atrás
s.texto(L, 0.378, 'PARTIDOS CON 4 DEFENSAS ATRÁS', fontsize=11, color=C.INK_SUB, family=MONO)
s.texto(1 - L, 0.378, 'MÁS USADA', fontsize=11, color=C.INK_SUB, family=MONO, ha='right')
x0, wb = L + 0.27, 0.40
for i, r in F.iterrows():
    y = 0.348 - i * 0.031
    s.escudo(r.club, L + 0.012, y, alto_pt=18)
    s.texto(L + 0.035, y, r.club, fontsize=12, fontweight='bold', va='center')
    s.texto(L + 0.185, y, f'{r.n} part.', fontsize=10, color=C.INK_MUTED, family=MONO, va='center')
    p = r.cuatro / r.n
    barra(s, x0, y, wb, 0.016, AMBAR)
    barra(s, x0, y, wb * p, 0.016, AZUL)
    s.texto(x0 + wb + 0.012, y, f'{p:.0%}', fontsize=12, fontweight='bold', va='center',
            color=AZUL if p >= 0.5 else AMBAR)
    s.texto(1 - L, y, r.top, fontsize=12, fontweight='bold', color=C.INK, va='center', ha='right')
s.pildora(x0, 0.087, '4 ATRÁS', AZUL, size=10.5)
s.pildora(x0 + 0.11, 0.087, '3 O 5 ATRÁS', AMBAR, size=10.5)

s.texto(L, 0.054, f'En 6 de sus 8 clubes salió con 4 atrás casi siempre. En LDU, su último club, lo hizo solo en '
        f'{ldu.cuatro / ldu.n:.0%}.', fontsize=12.5, fontweight='bold')
s.pie(['Datos: FotMob · formación inicial, solo liga, solo partidos que dirigió él · escudos: Wikipedia', ''])
s.guardar('carrusel/l5_dibujo.png')


# ── Datos de goles por línea ───────────────────────────────────────────────
LINEA = {'RW': 'Extremos', 'LW': 'Extremos', 'RM': 'Extremos', 'LM': 'Extremos', 'ST': 'Delanteros',
         'FW': 'Delanteros', 'CF': 'Delanteros', 'CM': 'Medios', 'DM': 'Medios', 'AM': 'Medios', 'MF': 'Medios',
         'CB': 'Defensas', 'RB': 'Defensas', 'LB': 'Defensas', 'DF': 'Defensas', 'GK': 'Defensas'}
ORDEN = [('Extremos', NARANJA), ('Delanteros', MORADO), ('Medios', AZUL), ('Defensas', '#a8a196')]

G = []
for club, f, anios, nota in [('Athletico', 'athletico_2019', '2019', 'dirigió 30 de 38'),
                             ('Sporting Cristal', 'sportingcristal_2023', '2023', 'dirigió toda la temporada'),
                             ('LDU Quito', 'ldu_2025', '2025', 'dirigió 24 de 40')]:
    x = pd.read_csv(f'datos/jugadores_{f}.csv')
    assert x.posicion.map(LINEA).notna().all(), x.posicion.unique()
    g = x.groupby(x.posicion.map(LINEA)).goles.sum()
    top = x.sort_values('goles', ascending=False).head(2)
    G.append(dict(club=club, anios=anios, nota=nota, total=int(x.goles.sum()), **{k: int(g.get(k, 0)) for k, _ in ORDEN},
                  top=', '.join(f'{r.jugador} {int(r.goles)}' for r in top.itertuples())))

# Tigres Apertura 2026: solo goles con Tigres (los refuerzos traen goles de su club anterior en el archivo de la liga)
t = pd.read_csv('datos/jugadores_apertura2026.csv')
t = t[t.equipo.str.contains('UANL')].copy()
ref = pd.read_csv('datos/refuerzos_tigres_apertura2026.csv').set_index('jugador')
t.loc[t.jugador.isin(ref.index), 'goles'] = t.jugador.map(ref.goles_tigres)
eq = pd.read_csv('datos/equipos_apertura2026.csv').set_index('equipo')
assert t.goles.sum() == eq.loc['UANL', 'goles_favor'] == 18
g = t.groupby(t.posicion.map(LINEA)).goles.sum()
G.append(dict(club='Tigres', anios='Apertura 2026', nota='sin Nunes', total=18, **{k: int(g.get(k, 0)) for k, _ in ORDEN},
              top='Brunetta (mediapunta) 10'))
G = pd.DataFrame(G)
G['arriba'] = (G.Extremos + G.Delanteros) / G.total
print(G.to_string())
assert (G.arriba.iloc[:3] >= 0.6).all()

# ── Lámina 6: quién mete los goles ─────────────────────────────────────────
s = Lamina('TIAGO NUNES · CÓMO JUEGA', f'6/{TOTAL}')
s.titulo(['Sus goles', 'vienen de arriba'])
s.texto(L, 0.705, 'De quién fueron los goles de liga de sus tres etapas más largas, por posición.', fontsize=15)

x = L
for nombre, color in ORDEN:
    p = s.pildora(x, 0.665, nombre.upper(), color, size=11)
    x = s.der(p) + 0.025

x0, wb, hb = L, 1 - 2 * L, 0.040
for i, r in G.iterrows():
    tig = r.club == 'Tigres'
    y = 0.590 - i * 0.116 - (0.022 if tig else 0)
    s.escudo('UANL' if tig else r.club, L + 0.018, y + 0.040, alto_pt=24)
    s.texto(L + 0.048, y + 0.040, f'{r.club} {r.anios}', fontsize=15, fontweight='bold', va='center')
    s.texto(1 - L, y + 0.040, f'{r.total} goles · {r.nota}', fontsize=10.5, color=C.INK_MUTED, family=MONO,
            va='center', ha='right')
    xx = x0
    for nombre, color in ORDEN:
        w = wb * r[nombre] / r.total
        if w > 0:
            barra(s, xx, y, w - 0.003, hb, color)
            if w > 0.06:
                s.texto(xx + 0.012, y, f'{r[nombre]}', fontsize=15, fontweight='heavy', color='white', va='center')
        xx += w
    s.texto(L, y - 0.038, f'{r.arriba:.0%} entre extremos y delanteros · más goleadores: {r.top}',
            fontsize=11.5, color=C.INK_SUB, va='center')
    if i == 2:
        s.fig.add_artist(Line2D([L, 1 - L], [y - 0.068, y - 0.068], transform=s.fig.transFigure, color='#d9d4ca', lw=1))

s.caja(L, 0.060, 1 - 2 * L, 0.082, color='naranja')
s.texto(L + 0.025, 0.110, 'En sus equipos, 2 de cada 3 goles fueron de extremos y delanteros.', fontsize=15,
        fontweight='bold')
s.texto(L + 0.025, 0.080, f'En Tigres, los extremos metieron {G.iloc[3].Extremos} de 18. El gol pasó por Brunetta.',
        fontsize=12.5, color=C.INK_SUB)
s.pie(['Datos: FotMob · goles de liga de toda la temporada (en Athletico y LDU incluye partidos de otro técnico)',
       'Tigres: solo goles con Tigres. Posición = la que da FotMob a cada jugador.'])
s.guardar('carrusel/l6_goles.png')
