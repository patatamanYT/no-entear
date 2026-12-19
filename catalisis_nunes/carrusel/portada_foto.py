"""Portada (1/8) con foto, en el diseño de catálisis.
Uso (desde catalisis_nunes/):  python carrusel/portada_foto.py fotos/archivo.jpg "Crédito de la imagen"
"""
import os
import sys

import numpy as np
from PIL import Image
from matplotlib.patches import FancyBboxPatch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estilo import Lamina, C, L, MONO  # noqa: E402

FOTO = sys.argv[1] if len(sys.argv) > 1 else 'fotos/nunes_bolavip.webp'
CREDITO = sys.argv[2] if len(sys.argv) > 2 else 'Imagen: Bolavip'
SALIDA = sys.argv[3] if len(sys.argv) > 3 else 'carrusel/l1_portada.png'

s = Lamina('TIGRES · EL POSIBLE NUEVO TÉCNICO', '1/8')
s.titulo(['¿Quién es Tiago Nunes', 'y cómo encajaría en Tigres?'], y=0.868, size=50, paso=0.058)

# Foto en marco redondeado, ancho completo, recortada a 16:10
x0, w = L, 1 - 2 * L
alto_fig = w * 10.8 / 2 / 13.5                # alto en fracción de figura para 2:1
y0 = 0.765 - alto_fig
img = Image.open(FOTO).convert('RGB')
W, H = img.size
objetivo = 2.0
if W / H > objetivo:
    nw = int(H * objetivo)
    img = img.crop(((W - nw) // 2, 0, (W - nw) // 2 + nw, H))
else:
    nh = int(W / objetivo)
    img = img.crop((0, 0, W, nh))
ax = s.fig.add_axes([x0, y0, w, alto_fig])
ax.imshow(np.asarray(img), aspect='auto', interpolation='lanczos')
ax.set_axis_off()
marco = FancyBboxPatch((0, 0), 1, 1, boxstyle='round,pad=0,rounding_size=0.035', transform=ax.transAxes,
                       facecolor='none', edgecolor=C.PANEL_EDGE, linewidth=1.2)
ax.add_patch(marco)
ax.images[0].set_clip_path(marco)

# Escudos de sus 8 clubes, en orden
CLUBES = ['Athletico', 'Corinthians', 'Grêmio', 'Ceará', 'Sporting Cristal', 'Botafogo', 'U. Católica', 'LDU Quito']
s.caja(x0, y0 - 0.098, w, 0.082, color=None, lw=1.1)
ye = y0 - 0.057
for i, club in enumerate(CLUBES):
    s.escudo(club, x0 + 0.055 + i * (w - 0.11) / (len(CLUBES) - 1), ye, alto_pt=50)

# Tira de datos
datos = [('8', 'clubes en 8 años'), ('210', 'partidos de liga analizados'), ('2', 'copas con Athletico')]
cw = w / 3
yd = y0 - 0.160
for i, (num, lab) in enumerate(datos):
    xi = x0 + i * cw
    s.texto(xi, yd, num, fontsize=40, fontweight='heavy', color=C.INK)
    s.texto(xi, yd - 0.030, lab, fontsize=12, color=C.INK_SUB)

s.texto(L, yd - 0.078, 'Según César Luis Merlo, hay acuerdo de palabra por un año.', fontsize=15.5,
        fontweight='medium')
s.texto(L, yd - 0.103, '¿Quién es, cómo juegan sus equipos y qué podemos esperar?', fontsize=13.5,
        color=C.INK_SUB)

t = s.texto(L, 0.090, 'Desliza →', fontsize=26, fontweight='heavy')
xp = s.der(t) + 0.035
for etiqueta, desc in [('SU CARRERA', 'títulos y clubes'), ('CÓMO JUEGA', 'balón, gol y presión'),
                       ('QUÉ ESPERAR', 'en Tigres')]:
    p = s.pildora(xp, 0.093, etiqueta, C.INK, size=12.5)
    d = s.texto(xp, 0.064, desc, fontsize=10.5, color=C.INK_SUB)
    xp = max(s.der(p) + 0.01, s.der(d)) + 0.03
assert xp < 1 - L + 0.03, 'Las píldoras no caben'

s.pie([f'{CREDITO} · Datos: FotMob · títulos: Wikipedia · escudos: Wikipedia', ''])
s.guardar(SALIDA)
