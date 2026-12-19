"""Láminas 4 y 8 del carrusel (barras) con el diseño de catálisis.
Correr desde catalisis_nunes/:  python carrusel/laminas_barras.py
"""
import os
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from estilo import Lamina, C, L, MONO  # noqa: E402

AMBAR, GRIS = C.COLORES['ambar'][0], '#cfc9be'
NOMBRE = {'UANL': 'Tigres', 'UNAM': 'Pumas', 'Atlético San Luis': 'San Luis', 'Guadalajara': 'Chivas'}

# ── Lámina 4: recuperaciones en el último tercio, los 18 equipos ─────────────
E = pd.read_csv('datos/equipos_apertura2026.csv')
E = E.sort_values('recuperaciones_campo_rival_prom', ascending=False).reset_index(drop=True)
prom = E.recuperaciones_campo_rival_prom.mean()
lug = int(E.index[E.equipo == 'UANL'][0]) + 1
assert lug == 2, lug

s = Lamina('TIGRES · APERTURA 2026 · SIN BALÓN', '4/8')
s.titulo(['Tigres ya recupera', 'cerca del área rival'], size=52, paso=0.058)
s.texto(L, 0.765, f'Fue {lug}.º de 18 en balones recuperados en el último tercio de la cancha.', fontsize=16,
        fontweight='medium')
s.texto(L, 0.740, 'Su LDU también fue 2.º de su liga en esto (LigaPro 2025 y 2026).', fontsize=14, color=C.INK_SUB)

top, bot = 0.700, 0.095
alto = (top - bot) / len(E)
x0, x1 = 0.255, 0.86
vmax = 5.0
s.caja(L - 0.01, bot - 0.012, 1 - 2 * L + 0.02, top - bot + 0.024, color=None, lw=1.1)
for i, r in E.iterrows():
    y = top - (i + 0.5) * alto
    es = r.equipo == 'UANL'
    s.escudo(r.equipo, L + 0.02, y, alto_pt=19 if not es else 23)
    s.texto(L + 0.045, y, NOMBRE.get(r.equipo, r.equipo), fontsize=12.5 if not es else 14,
            fontweight='bold' if es else 'medium', color=C.INK if es else C.NEUTRO_TXT, va='center')
    w = (x1 - x0) * r.recuperaciones_campo_rival_prom / vmax
    s.fig.add_artist(__import__('matplotlib.patches', fromlist=['Rectangle']).Rectangle(
        (x0, y - alto * 0.28), w, alto * 0.56, transform=s.fig.transFigure,
        facecolor=AMBAR if es else GRIS, edgecolor='none'))
    s.texto(x0 + w + 0.01, y, f'{r.recuperaciones_campo_rival_prom:.1f}', fontsize=12 if not es else 14,
            fontweight='bold', color=AMBAR if es else C.INK_SUB, va='center', family=MONO,
            bbox=dict(boxstyle='square,pad=0.15', facecolor=C.PANEL, edgecolor='none'))
xp = x0 + (x1 - x0) * prom / vmax
s.fig.add_artist(__import__('matplotlib.lines', fromlist=['Line2D']).Line2D(
    [xp, xp], [bot, top], transform=s.fig.transFigure, color=C.INK_MUTED, ls=(0, (3, 3)), lw=1))
s.texto(xp + 0.006, top + 0.004, f'promedio de la liga: {prom:.1f}', fontsize=9, color=C.INK_MUTED, family=MONO)
s.pie(['Datos: FotMob · balones recuperados por partido en el último tercio · escudos: Wikipedia',
       'En los equipos que jugaron liguilla el promedio incluye esos partidos. No mide cada intento de presión.'])
s.guardar('carrusel/extra_tigres/l4_recuperaciones.png')

# ── Lámina 8: el reto, definir ───────────────────────────────────────────────
T = E.set_index('equipo').loc['UANL']
xg, gf = T.xg_favor, int(T.goles_favor)
E2 = pd.read_csv('datos/equipos_apertura2026.csv')
r_xg = int(E2.xg_favor.rank(ascending=False, method='min')[E2.equipo == 'UANL'].iloc[0])
r_gf = int(E2.goles_favor.rank(ascending=False, method='min')[E2.equipo == 'UANL'].iloc[0])
LD = pd.read_csv('datos/liga_ligapro_2026_equipos.csv')
LD['fall'] = LD.big_chances_falladas_sofascore / LD.big_chances_sofascore
ldu = LD.set_index('equipo').loc['LDU de Quito']
r_fall = int(LD.fall.rank(method='min')[LD.equipo == 'LDU de Quito'].iloc[0])
r_tiros = int(LD.tiros_prom_sofascore.rank(ascending=False, method='min')[LD.equipo == 'LDU de Quito'].iloc[0])
assert (r_xg, r_gf, r_fall, r_tiros) == (9, 16, 14, 3), (r_xg, r_gf, r_fall, r_tiros)

s = Lamina('EL RETO · DEFINIR', '8/8')
s.titulo(['A Tigres le faltó', 'convertir ocasiones'], size=52, paso=0.058)
s.texto(L, 0.765, 'Y el último equipo de Nunes tuvo el mismo problema.', fontsize=16, fontweight='medium')

# Panel Tigres
ytop = 0.715
s.caja(L, 0.43, 1 - 2 * L, ytop - 0.43, color='ambar')
s.escudo('UANL', L + 0.04, ytop - 0.045, alto_pt=30)
s.texto(L + 0.075, ytop - 0.052, 'Tigres · Apertura 2026', fontsize=19, fontweight='heavy')
VERDE = C.COLORES['verde'][0]
for j, (lab, val, col, txt) in enumerate([('Goles que valían sus ocasiones', xg, GRIS, f'{xg:.1f}'),
                                          ('Goles que anotó', gf, AMBAR, f'{gf}')]):
    y = ytop - 0.120 - j * 0.085
    s.texto(L + 0.03, y + 0.022, lab, fontsize=14, fontweight='bold')
    w = (1 - 2 * L - 0.18) * val / 30
    s.fig.add_artist(__import__('matplotlib.patches', fromlist=['Rectangle']).Rectangle(
        (L + 0.03, y - 0.012), w, 0.024, transform=s.fig.transFigure, facecolor=col, edgecolor='none'))
    s.texto(L + 0.04 + w, y - 0.004, txt, fontsize=20, fontweight='heavy', color=col if col != GRIS else C.INK_SUB,
            va='center')
p = s.pildora(L + 0.03, 0.455, f'{r_xg}.º EN OCASIONES', C.INK)
s.pildora(s.der(p) + 0.03, 0.455, f'{r_gf}.º EN GOLES', AMBAR)

# Panel LDU
ytop2 = 0.395
s.caja(L, 0.135, 1 - 2 * L, ytop2 - 0.135, color='gris')
s.escudo('LDU Quito', L + 0.04, ytop2 - 0.045, alto_pt=30)
s.texto(L + 0.075, ytop2 - 0.052, 'LDU Quito · LigaPro 2026', fontsize=19, fontweight='heavy')
s.texto(L + 0.03, ytop2 - 0.110, f'{r_tiros}.º de 16 en tiros por partido', fontsize=15, fontweight='medium')
s.texto(L + 0.03, ytop2 - 0.155, f'Falló {int(ldu.big_chances_falladas_sofascore)} de sus '
        f'{int(ldu.big_chances_sofascore)} ocasiones claras ({ldu.fall:.0%})', fontsize=15, fontweight='bold')
s.texto(L + 0.03, ytop2 - 0.185, f'{r_fall}.º de 16: de los que más fallaron', fontsize=13, color=C.INK_SUB)
s.texto(L + 0.03, 0.155, 'Temporada completa: Nunes dirigió 19 de los 40 partidos.', fontsize=11.5,
        color=C.INK_SUB)
s.pie(['Datos: FotMob (Liga MX) · Sofascore (LigaPro) · cada equipo comparado solo con su liga',
       'Los números de FotMob y Sofascore no se comparan entre sí: cada sitio calcula las ocasiones distinto.'])
s.guardar('carrusel/extra_tigres/l8_reto.png')
