"""Lámina 12: la conclusión, en datos.
Correr desde catalisis_nunes/:  python carrusel/lamina_conclusion.py
Una sola gráfica (partidos que dirigió en cada club, con el año de contrato en Tigres marcado)
y dos listas cortas a favor / en contra. Los números salen de las láminas anteriores.
"""
import os
import sys

from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle, Circle

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estilo import Lamina, C, L, MONO  # noqa: E402

TOTAL = 12
W = 1 - 2 * L
VERDE, NARANJA, AZUL = (C.COLORES[c][0] for c in ('verde', 'naranja', 'azul'))

# (club, partidos que dirigió en liga, puntos por partido, nivel para que no se encimen)
ETAPAS = [('Botafogo', 5, 0.80, 0), ('Grêmio', 7, 0.29, 1), ('Corinthians', 8, 1.12, 2), ('Ceará', 20, 1.30, 0),
          ('Sporting Cristal', 35, 1.94, 0), ('U. Católica', 36, 1.61, 1), ('LDU Quito', 43, 1.70, 0),
          ('Athletico', 56, 1.68, 0)]
UN_ANIO = 34

s = Lamina('TIAGO NUNES · CONCLUSIÓN', f'{TOTAL}/{TOTAL}')
s.titulo(['Puede funcionar,', 'si le dan tiempo'])
s.subtitulo('Cuánto duró en cada club y cuántos puntos por partido sacó.',
            'La línea es lo que dura un año en Tigres.')

# ── Gráfica: eje de partidos dirigidos ──
x0, x1, xmax = L + 0.02, 1 - L - 0.02, 60
xp = lambda n: x0 + (x1 - x0) * n / xmax  # noqa: E731
y_eje = 0.462
# zona donde le fue bien (35 partidos o más)
s.fig.add_artist(Rectangle((xp(35), y_eje), x1 - xp(35), 0.215, transform=s.fig.transFigure,
                           facecolor=C.COLORES['verde'][1], edgecolor='none', zorder=0))
s.texto(x1 - 0.012, y_eje + 0.203, 'AQUÍ LE FUE BIEN', fontsize=10.5, fontweight='bold', color=VERDE, family=MONO,
        ha='right', va='top')
s.fig.add_artist(Line2D([x0, x1], [y_eje, y_eje], transform=s.fig.transFigure, color=C.INK_MUTED, lw=1.2))
for n in range(0, xmax + 1, 10):
    s.texto(xp(n), y_eje - 0.020, str(n), fontsize=10, color=C.INK_MUTED, family=MONO, ha='center')
s.texto(x0, y_eje - 0.045, 'partidos de liga que dirigió en el club →', fontsize=11.5, color=C.INK_SUB)

# un año en Tigres
s.fig.add_artist(Line2D([xp(UN_ANIO)] * 2, [y_eje, y_eje + 0.215], transform=s.fig.transFigure, color=C.INK,
                        lw=1.5, ls=(0, (4, 3))))
s.texto(xp(UN_ANIO) - 0.008, y_eje + 0.203, f'1 año en Tigres\n≈ {UN_ANIO} partidos', fontsize=11, fontweight='bold',
        ha='right', va='top', linespacing=1.2)

for club, n, ppg, nivel in ETAPAS:
    col = VERDE if n >= 35 else NARANJA
    yc = y_eje + 0.045 + nivel * 0.062
    s.fig.add_artist(Line2D([xp(n), xp(n) + dx] if False else [xp(n)] * 2, [y_eje, yc - 0.022], transform=s.fig.transFigure, color='#cfc9be', lw=1))
    s.fig.add_artist(Circle((xp(n), y_eje), 0.006, transform=s.fig.transFigure, facecolor=col, edgecolor=C.BG,
                            lw=1.5, zorder=3))
    dx = 0.014 if 34 < n < 40 else 0
    s.escudo(club, xp(n) + dx, yc, alto_pt=26)
    s.texto(xp(n) + dx + 0.020, yc, f'{ppg:.1f}', fontsize=13, fontweight='heavy', va='center')

# ── A favor / en contra ──
cols = [(VERDE, 'A favor', ['Campeón de la Sudamericana', 'y de la Copa de Brasil.',
                               'Con tiempo: 1.7 puntos por partido;', 'sin tiempo: 1.0.',
                               'Tigres ya recupera el balón arriba', '(2.º de 18), como sus mejores equipos.']),
        (NARANJA, 'En contra', ['Solo en 1 de 7 clubes sumó claramente', 'más que los otros técnicos.',
                                   'Sus goles vienen de los extremos; en', 'Tigres, ellos metieron 2 de 18.',
                                   'En 3 clubes duró de 5 a 8 partidos', 'y le fue mal.'])]
wcol = (W - 0.04) / 2
for i, (col, tit, lineas) in enumerate(cols):
    x = L + i * (wcol + 0.04)
    s.fig.add_artist(Line2D([x, x + wcol], [0.378, 0.378], transform=s.fig.transFigure, color=col, lw=3))
    s.texto(x, 0.345, tit, fontsize=17, fontweight='heavy', color=C.INK)
    for k in range(3):
        y = 0.303 - k * 0.052
        s.texto(x, y, lineas[2 * k], fontsize=12.5, color=C.INK)
        s.texto(x, y - 0.021, lineas[2 * k + 1], fontsize=12.5, color=C.INK)

s.remate('Con un año de contrato, queda justo en el límite.',
         'Sus etapas buenas empezaron a partir de 35 partidos.', color='azul')
s.pie(['Datos: FotMob (solo liga, solo partidos que dirigió) · Wikipedia (títulos) · contrato: César Luis Merlo',
       'Ojo: no sabemos si le fue bien porque lo dejaron tiempo, o si lo dejaron porque le iba bien.'])
s.guardar('carrusel/l12_conclusion.png')
