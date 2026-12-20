"""Lámina 12: la conclusión, en datos.
Correr desde catalisis_nunes/:  python carrusel/lamina_conclusion.py
Cada número sale de las láminas anteriores (ver laminas_nunes.py, laminas_juego.py y lamina_destacado.py).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estilo import Lamina, C, L, MONO  # noqa: E402

TOTAL = 12
W = 1 - 2 * L

BLOQUES = [
    ('verde', 'LO BUENO', [
        ('1.7', 'puntos por partido en sus\n4 etapas largas (1.0 en las cortas)'),
        ('2', 'títulos grandes: Sudamericana\n2018 y Copa de Brasil 2019'),
        ('2 de 3', 'goles de sus equipos, de\nextremos y delanteros'),
    ]),
    ('naranja', 'LO MALO', [
        ('5 a 8', 'partidos duró en Corinthians,\nGrêmio y Botafogo'),
        ('1 de 7', 'clubes donde sumó claramente\nmás que los otros técnicos'),
        ('3 de 4', 'etapas cortas en las que\nrecibió más goles que su liga'),
    ]),
    ('azul', 'PARA TIGRES', [
        ('2.º', 'de 18 en recuperar arriba: ya\njuega como sus mejores equipos'),
        ('2 de 18', 'goles fueron de los extremos.\nAhí está el reto'),
        ('34', 'partidos en un año de contrato:\nel límite de sus buenas etapas'),
    ]),
]

s = Lamina('TIAGO NUNES · CONCLUSIÓN', f'{TOTAL}/{TOTAL}')
s.titulo(['En conclusión,', '¿funciona?'])
s.subtitulo('Todo lo del carrusel, en nueve números.')

h, gap, top = 0.160, 0.018, 0.718
wcol = (W - 0.04) / 3
for b, (col, etiqueta, items) in enumerate(BLOQUES):
    y = top - h - b * (h + gap)
    borde = C.COLORES[col][0]
    s.caja(L, y, W, h, color=col)
    s.pildora(L + 0.022, y + h - 0.032, etiqueta, borde, size=11)
    for i, (num, texto) in enumerate(items):
        x = L + 0.022 + i * (wcol + 0.005)
        s.texto(x, y + 0.064, num, fontsize=34, fontweight='heavy', color=C.INK)
        s.texto(x, y + 0.050, texto, fontsize=11.5, color=C.INK_SUB, va='top', linespacing=1.3)

s.caja(L, 0.092, W, 0.082, color=None, lw=1.6)
s.texto(L + 0.025, 0.142, 'Puede funcionar, pero no es una apuesta rápida.', fontsize=17, fontweight='heavy')
s.texto(L + 0.025, 0.112, 'Sus datos dicen que necesita tiempo, y el contrato apenas se lo da.', fontsize=13,
        color=C.INK_SUB)
s.pie(['Datos: FotMob (solo liga) · Wikipedia (títulos) · contrato de un año según César Luis Merlo',
       'Ojo: no sabemos si le fue bien porque lo dejaron tiempo, o si lo dejaron porque le iba bien.'])
s.guardar('carrusel/l12_conclusion.png')
