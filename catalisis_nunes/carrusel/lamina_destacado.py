"""Lámina 2: lo más destacado de su carrera (títulos, Libertadores 2025 y jugadores que dirigió).
Correr desde catalisis_nunes/:  python carrusel/lamina_destacado.py
Fuentes (Wikipedia, consultada 20 dic 2026): finales de la Sudamericana 2018 y la Copa de Brasil 2019,
Copa Libertadores 2025, y las fichas de Bruno Guimarães, Renan Lodi, Léo Pereira y Rony.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estilo import Lamina, C, L, MONO  # noqa: E402

VERDE, AZUL, NARANJA = (C.COLORES[c][0] for c in ('verde', 'azul', 'naranja'))
TOTAL = 11
W = 1 - 2 * L

s = Lamina('TIAGO NUNES · LO MÁS DESTACADO', f'2/{TOTAL}')
s.titulo(['Lo mejor', 'de su carrera'])

# ── 1. Títulos ──
y_sec = 0.715
s.texto(L, y_sec, 'SUS DOS TÍTULOS GRANDES', fontsize=11, color=C.INK_SUB, family=MONO)
wc, gap, hc = (W - 0.025) / 2, 0.025, 0.100
for i, (copa, detalle) in enumerate([('Copa Sudamericana 2018', 'final vs Junior'),
                                     ('Copa de Brasil 2019', 'final vs Internacional')]):
    x = L + i * (wc + gap)
    y = y_sec - 0.020 - hc
    s.caja(x, y, wc, hc, color='verde')
    s.escudo('Athletico', x + 0.045, y + hc / 2, alto_pt=40)
    s.pildora(x + 0.09, y + hc - 0.030, 'CAMPEÓN', VERDE, size=10)
    s.texto(x + 0.09, y + 0.034, copa, fontsize=16.5, fontweight='heavy')
    s.texto(x + 0.09, y + 0.013, f'con Athletico · {detalle}', fontsize=10, color=C.INK_SUB, family=MONO)
s.texto(L, y_sec - 0.020 - hc - 0.022, 'Tiene 5 títulos más: estatales de Brasil y copas de un solo partido.',
        fontsize=11.5, color=C.INK_SUB)

# ── 2. Libertadores 2025 ──
y_sec = 0.530
s.texto(L, y_sec, 'LIBERTADORES 2025 CON LDU', fontsize=11, color=C.INK_SUB, family=MONO)
rondas = [('OCTAVOS', 'Botafogo', '2-1', 'su exclub', True),
          ('CUARTOS', 'São Paulo', '3-0', 'ganó ida y vuelta', True),
          ('SEMIFINAL', 'Palmeiras', '3-4', 'ganó 3-0 la ida', False)]
wr, gr, hr = (W - 2 * 0.02) / 3, 0.02, 0.124
for i, (ronda, rival, glob, nota, paso) in enumerate(rondas):
    x = L + i * (wr + gr)
    y = y_sec - 0.020 - hr
    col = 'azul' if paso else 'naranja'
    s.caja(x, y, wr, hr, color=col)
    s.texto(x + 0.018, y + hr - 0.026, ronda, fontsize=10.5, fontweight='bold', color=C.COLORES[col][0],
            family=MONO)
    s.escudo('LDU Quito', x + 0.040, y + 0.054, alto_pt=30)
    s.texto(x + 0.072, y + 0.054, 'vs', fontsize=11, color=C.INK_SUB, va='center')
    s.escudo(rival, x + 0.112, y + 0.054, alto_pt=30)
    s.texto(x + wr - 0.018, y + 0.054, glob, fontsize=26, fontweight='heavy', va='center', ha='right',
            color=C.COLORES[col][0])
    s.texto(x + 0.018, y + 0.014, f'{rival} · {nota}', fontsize=10, color=C.INK_SUB)
    if i < 2:
        s.texto(x + wr + gr / 2, y + 0.054, '›', fontsize=20, ha='center', va='center', color=C.INK_MUTED)
s.texto(L, y_sec - 0.020 - hr - 0.022, 'Marcador global. Quedó fuera a un gol de la final.', fontsize=11.5,
        color=C.INK_SUB)

# ── 3. Jugadores que dirigió ──
y_sec = 0.330
s.texto(L, y_sec, 'LOS DIRIGIÓ EN ATHLETICO · Y DESPUÉS', fontsize=11, color=C.INK_SUB, family=MONO)
jug = [('Bruno Guimarães', 21, 'Medio', 'Hoy en el Arsenal.', 'Fue al Mundial 2026 con Brasil.'),
       ('Renan Lodi', 20, 'Lateral', 'Campeón de LaLiga 2020–21', 'con el Atlético de Madrid.'),
       ('Léo Pereira', 22, 'Central', 'Ganó 2 Libertadores con', 'Flamengo. Debutó con Brasil en 2026.'),
       ('Rony', 23, 'Delantero', 'Ganó 2 Libertadores con', 'Palmeiras. Hoy en el Santos.')]
wj, gj, hj = (W - 0.025) / 2, 0.025, 0.112
for k, (nom, edad, pos, l1, l2) in enumerate(jug):
    x = L + (k % 2) * (wj + gj)
    y = y_sec - 0.020 - hj - (k // 2) * (hj + 0.016)
    s.caja(x, y, wj, hj, color=None, lw=1.1)
    s.texto(x + 0.020, y + hj - 0.034, nom, fontsize=17, fontweight='heavy')
    s.texto(x + wj - 0.020, y + hj - 0.034, f'{pos} · {edad} años', fontsize=10, color=C.INK_SUB, family=MONO,
            ha='right')
    s.texto(x + 0.020, y + 0.040, l1, fontsize=12.5)
    s.texto(x + 0.020, y + 0.018, l2, fontsize=12.5)

s.pie(['Datos: Wikipedia (finales, Libertadores 2025 y fichas de jugadores) · escudos: Wikipedia',
       'Edad en la final de la Sudamericana, diciembre de 2018. Los 4 jugaron esa final.'])
s.guardar('carrusel/l2_destacado.png')
