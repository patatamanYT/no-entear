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
TOTAL = 11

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
                  top_n=int(vc.iloc[0]), seg=vc.index[1] if len(vc) > 1 else None,
                  seg_n=int(vc.iloc[1]) if len(vc) > 1 else 0))
F = pd.DataFrame(F)
todas = pd.Series(todas)
n_tot = len(todas)
n_4231_433 = todas.isin(['4-2-3-1', '4-3-3']).sum()
print(F.to_string(), '\n4-2-3-1 o 4-3-3:', n_4231_433, 'de', n_tot)
assert n_tot == 210
clubes_cuatro = F[F.cuatro / F.n >= 0.8]
assert list(clubes_cuatro.club) == ['Athletico', 'Corinthians', 'Grêmio', 'Ceará', 'Sporting Cristal', 'U. Católica']
ldu = F[F.club == 'LDU Quito'].iloc[0]


LINEAS = {'4-2-3-1': [4, 2, 3, 1], '4-3-3': [4, 3, 3], '4-4-2': [4, 4, 2], '3-4-3': [3, 4, 3]}
CANCHA, RAYA = '#edf2e8', '#cdd8c5'


def mini_cancha(s, x, y, w, h, lineas, color):
    """Cancha vertical (portero abajo) con un punto por jugador."""
    s.fig.add_artist(FancyBboxPatch((x, y), w, h, transform=s.fig.transFigure,
                                    boxstyle='round,pad=0,rounding_size=0.008', facecolor=CANCHA, edgecolor=RAYA, lw=1))
    s.fig.add_artist(Line2D([x, x + w], [y + h / 2] * 2, transform=s.fig.transFigure, color=RAYA, lw=1))
    s.fig.add_artist(Rectangle((x + w * 0.3, y), w * 0.4, h * 0.10, transform=s.fig.transFigure, facecolor='none',
                               edgecolor=RAYA, lw=1))
    filas = [1] + lineas
    for i, nfila in enumerate(filas):
        yy = y + h * (0.07 + i * 0.85 / (len(filas) - 1))
        for j in range(nfila):
            s.fig.add_artist(Circle((x + w * (j + 1) / (nfila + 1), yy), 0.0072, transform=s.fig.transFigure,
                                    facecolor=C.INK if i == 0 else color, edgecolor=CANCHA, lw=1.5))


# ── Lámina 6: su dibujo, club por club (8 canchas chicas, en orden) ────────
s = Lamina('TIAGO NUNES · CÓMO JUEGA', f'6/{TOTAL}')
s.titulo(['Su dibujo,', 'y cómo cambió'])
s.subtitulo('Su formación más usada en cada club, en orden. Solo partidos de liga que dirigió.')
t_ = s.texto(L, 0.712, '●', fontsize=13, color=AZUL, va='center')
t_ = s.texto(s.der(t_) + 0.008, 0.712, 'con 4 defensas', fontsize=12.5, color=C.INK, va='center')
t_ = s.texto(s.der(t_) + 0.03, 0.712, '●', fontsize=13, color=NARANJA, va='center')
s.texto(s.der(t_) + 0.008, 0.712, 'con 3 defensas', fontsize=12.5, color=C.INK, va='center')

cols, gx, gy = 4, 0.022, 0.022
wc = (1 - 2 * L - (cols - 1) * gx) / cols
hc = 0.240
for k, r in F.iterrows():
    x = L + (k % cols) * (wc + gx)
    y = 0.684 - hc - (k // cols) * (hc + gy)
    tres = not r.top.startswith('4')
    s.caja(x, y, wc, hc, color='naranja' if tres else None, lw=1.6 if tres else 1.0)
    s.escudo(r.club, x + 0.024, y + hc - 0.028, alto_pt=22)
    s.texto(x + 0.045, y + hc - 0.024, r.club, fontsize=12, fontweight='bold', va='center')
    s.texto(x + 0.045, y + hc - 0.043, f'{r.anios} · {r.n} part.', fontsize=9.5, color=C.INK_SUB, family=MONO,
            va='center')
    mini_cancha(s, x + 0.030, y + 0.066, wc - 0.06, 0.112, LINEAS[r.top], NARANJA if tres else AZUL)
    s.texto(x + 0.016, y + 0.040, r.top, fontsize=19, fontweight='heavy', va='center')
    if r.seg_n == r.top_n:      # empate (Botafogo, 5 partidos)
        nota = f'{r.top_n} de {r.n}, igual que {r.seg}'
    else:
        nota = f'en {r.top_n} de {r.n} partidos'
    s.texto(x + 0.016, y + 0.016, nota, fontsize=10, color=C.INK_SUB, va='center')

s.remate('Con 4 defensas en casi todos sus clubes… hasta LDU.',
         f'En LDU, su último club, salió con 3 o 5 defensas en {1 - ldu.cuatro / ldu.n:.0%} de los partidos.',
         color='naranja', y=0.072)
s.pie(['Datos: FotMob · formación inicial, solo liga, solo partidos que dirigió él · escudos: Wikipedia',
       f'En total: 4-2-3-1 o 4-3-3 en {n_4231_433} de sus {n_tot} partidos.'])
s.guardar('carrusel/l6_dibujo.png')


# ── Datos de goles por línea ───────────────────────────────────────────────
LINEA = {'RW': 'Extremos', 'LW': 'Extremos', 'RM': 'Extremos', 'LM': 'Extremos', 'ST': 'Delanteros',
         'FW': 'Delanteros', 'CF': 'Delanteros', 'CM': 'Medios', 'DM': 'Medios', 'AM': 'Medios', 'MF': 'Medios',
         'CB': 'Defensas', 'RB': 'Defensas', 'LB': 'Defensas', 'DF': 'Defensas', 'GK': 'Defensas'}
# Paleta validada (dataviz: CVD y contraste) en este orden de vecinos: morado, naranja, azul; gris = contexto
ORDEN = [('Extremos', MORADO), ('Delanteros', NARANJA), ('Medios', AZUL), ('Defensas', '#a8a196')]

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
s = Lamina('TIAGO NUNES · CÓMO JUEGA', f'7/{TOTAL}')
s.titulo(['Sus goles', 'vienen de arriba'])
s.subtitulo('De quién fueron los goles de liga de sus tres etapas más largas, por posición.')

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

s.remate('En sus equipos, 2 de cada 3 goles fueron de extremos y delanteros.',
         f'En Tigres, los extremos metieron {G.iloc[3].Extremos} de 18. El gol pasó por Brunetta.', color='naranja')
s.pie(['Datos: FotMob · goles de liga de toda la temporada (en Athletico y LDU incluye partidos de otro técnico)',
       'Tigres: solo goles con Tigres. Posición = la que da FotMob a cada jugador.'])
s.guardar('carrusel/l7_goles.png')
