"""Lámina 2: lo más destacado de su carrera (títulos, Libertadores 2025 y jugadores que dirigió).
Correr desde catalisis_nunes/:  python carrusel/lamina_destacado.py
Fuentes (Wikipedia, consultada 20 dic 2026): finales de la Sudamericana 2018 y la Copa de Brasil 2019,
Copa Libertadores 2025, y las fichas de Bruno Guimarães, Renan Lodi, Léo Pereira y Rony.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estilo import Lamina, C, L, MONO  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Circle  # noqa: E402

VERDE, AZUL, NARANJA = (C.COLORES[c][0] for c in ('verde', 'azul', 'naranja'))
TOTAL = 15
W = 1 - 2 * L

s = Lamina('TIAGO NUNES · LO MÁS DESTACADO', f'2/{TOTAL}')
s.texto(L - 0.004, 0.872, 'Lo mejor', fontsize=58, fontweight='heavy')
s.texto(L - 0.004, 0.806, 'de su carrera', fontsize=58, fontweight='heavy')


def seccion(y, texto):
    s.texto(L, y, texto, fontsize=17, fontweight='heavy')


# ── 1. Títulos ──
y_sec = 0.738
seccion(y_sec, 'Sus dos títulos grandes')
wc, gap, hc = (W - 0.025) / 2, 0.025, 0.098
for i, (copa, detalle) in enumerate([('Copa Sudamericana 2018', 'vs Junior'),
                                     ('Copa de Brasil 2019', 'vs Internacional')]):
    x = L + i * (wc + gap)
    y = y_sec - 0.020 - hc
    s.caja(x, y, wc, hc, color='verde')
    s.escudo('Athletico', x + 0.045, y + hc / 2, alto_pt=40)
    s.pildora(x + 0.09, y + hc - 0.030, 'CAMPEÓN', VERDE, size=10)
    s.texto(x + 0.09, y + 0.034, copa, fontsize=16.5, fontweight='heavy')
    s.texto(x + 0.09, y + 0.013, f'con Athletico · {detalle}', fontsize=10, color=C.INK_SUB, family=MONO)
s.texto(L, y_sec - 0.020 - hc - 0.022, 'Tiene 5 títulos más: estatales de Brasil y copas de un solo partido.',
        fontsize=11.5, color=C.INK_SUB)

# ── 2. Libertadores 2025: el camino, ronda por ronda ──
y_sec = 0.560
seccion(y_sec, 'Su Libertadores 2025 con LDU')
rondas = [('OCTAVOS', 'Botafogo', '0-1', '2-0', '2-1', True, 'su exclub'),
          ('CUARTOS', 'São Paulo', '2-0', '1-0', '3-0', True, ''),
          ('SEMIFINAL', 'Palmeiras', '3-0', '0-4', '3-4', False, 'a 1 gol de la final')]
wr, gr, hr = (W - 2 * 0.02) / 3, 0.02, 0.128
y_cam = y_sec - 0.040                      # línea del camino
y = y_cam - 0.016 - hr                     # tarjetas
xs = [L + i * (wr + gr) + wr / 2 for i in range(3)]
s.fig.add_artist(Line2D([xs[0], xs[2]], [y_cam, y_cam], transform=s.fig.transFigure, color='#cfc9be', lw=2.5,
                        zorder=1))
for i, (ronda, rival, ida, vuelta, glob, paso, nota) in enumerate(rondas):
    x = L + i * (wr + gr)
    col = C.COLORES['verde' if paso else 'naranja']
    s.fig.add_artist(Circle((xs[i], y_cam), 0.009, transform=s.fig.transFigure, facecolor=col[0], edgecolor=C.BG,
                            lw=2, zorder=2))
    s.texto(xs[i], y_cam + 0.014, ronda, fontsize=10.5, fontweight='bold', color=col[0], family=MONO, ha='center')
    s.caja(x, y, wr, hr, color='verde' if paso else 'naranja')
    s.escudo(rival, x + 0.042, y + hr - 0.042, alto_pt=40)
    s.texto(x + 0.080, y + hr - 0.034, f'vs {rival}', fontsize=14, fontweight='heavy', va='center')
    s.texto(x + 0.080, y + hr - 0.056, nota, fontsize=10, color=C.INK_SUB, va='center')
    s.texto(x + 0.020, y + 0.044, f'ida {ida}', fontsize=11.5, color=C.INK_SUB, family=MONO, va='center')
    s.texto(x + 0.020, y + 0.020, f'vuelta {vuelta}', fontsize=11.5, color=C.INK_SUB, family=MONO, va='center')
    s.texto(x + wr - 0.018, y + 0.046, glob, fontsize=27, fontweight='heavy', va='center', ha='right', color=col[0])
    s.texto(x + wr - 0.018, y + 0.016, 'PASÓ' if paso else 'FUERA', fontsize=10, fontweight='bold', ha='right',
            color=col[0], family=MONO, va='center')
s.texto(L, y - 0.022, 'Marcadores de LDU primero. El grande de la derecha es el global.', fontsize=11.5,
        color=C.INK_SUB)

# ── 3. Jugadores que dirigió ──
y_sec = 0.322
seccion(y_sec, 'Los dirigió en Athletico, y hasta dónde llegaron')
jug = [('Bruno Guimarães', 21, 'Medio', 'Hoy en el Arsenal.', 'Fue al Mundial 2026 con Brasil.'),
       ('Renan Lodi', 20, 'Lateral', 'Campeón de LaLiga con el Atlético', 'de Madrid. Hoy en Atlético Mineiro.'),
       ('Léo Pereira', 22, 'Central', 'Ganó 2 Libertadores con', 'Flamengo. Debutó con Brasil en 2026.'),
       ('Rony', 23, 'Delantero', 'Ganó 2 Libertadores con', 'Palmeiras. Hoy en el Santos.')]
wj, gj, hj = (W - 0.025) / 2, 0.025, 0.102
for k, (nom, edad, pos, l1, l2) in enumerate(jug):
    x = L + (k % 2) * (wj + gj)
    y = y_sec - 0.020 - hj - (k // 2) * (hj + 0.016)
    s.caja(x, y, wj, hj, color=None, lw=1.1)
    s.texto(x + 0.020, y + hj - 0.032, nom, fontsize=17, fontweight='heavy')
    s.texto(x + wj - 0.020, y + hj - 0.032, f'{pos} · {edad} años', fontsize=10, color=C.INK_SUB, family=MONO,
            ha='right')
    s.texto(x + 0.020, y + 0.036, l1, fontsize=12.5)
    s.texto(x + 0.020, y + 0.015, l2, fontsize=12.5)

s.pie(['Datos: Wikipedia (finales, Libertadores 2025 y fichas de jugadores) · escudos: Wikipedia',
       'Edad en la final de la Sudamericana, diciembre de 2018. Los 4 jugaron esa final.'])
s.guardar('carrusel/l2_destacado.png')
