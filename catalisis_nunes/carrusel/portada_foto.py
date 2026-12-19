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

FOTO = sys.argv[1] if len(sys.argv) > 1 else 'fotos/nunes_libertadores.jpg'
CREDITO = sys.argv[2] if len(sys.argv) > 2 else 'Foto: Libertadores 2025'
SALIDA = sys.argv[3] if len(sys.argv) > 3 else 'carrusel/l1_portada.png'

s = Lamina('TIGRES · EL POSIBLE NUEVO TÉCNICO', '1/8')
s.titulo(['¿Quién es Tiago Nunes', 'y cómo encajaría en Tigres?'], y=0.868, size=50, paso=0.058)

# Foto vertical a la izquierda (marco redondeado), datos a la derecha
img = Image.open(FOTO).convert('RGB')
W, H = img.size
fw = 0.44                                        # ancho en fracción de figura
fh = fw * 10.8 / 13.5 * H / W                    # alto que respeta la proporción de la foto
y0 = 0.765 - fh
ax = s.fig.add_axes([L, y0, fw, fh])
ax.imshow(np.asarray(img), aspect='auto', interpolation='lanczos')
ax.set_axis_off()
marco = FancyBboxPatch((0, 0), 1, 1, boxstyle='round,pad=0,rounding_size=0.04', transform=ax.transAxes,
                       facecolor='none', edgecolor=C.PANEL_EDGE, linewidth=1.2)
ax.add_patch(marco)
ax.images[0].set_clip_path(marco)
if len(sys.argv) > 4 and sys.argv[4] == 'montaje':  # aviso visible sobre la imagen
    ax.text(0.04, 0.03, 'FOTOMONTAJE', transform=ax.transAxes, fontsize=10, fontweight='bold', color='white',
            ha='left', va='bottom', bbox=dict(boxstyle='round,pad=0.4,rounding_size=0.8', facecolor=C.INK,
                                              edgecolor='none', alpha=0.85))

xd = L + fw + 0.05
datos = [('8', 'clubes en 8 años'), ('210', 'partidos de liga analizados'), ('2', 'copas con Athletico')]
paso_d = fh / 3
for i, (num, lab) in enumerate(datos):
    yy = 0.765 - i * paso_d - 0.085
    s.texto(xd, yy, num, fontsize=58, fontweight='heavy', color=C.INK)
    s.texto(xd, yy - 0.036, lab, fontsize=13.5, color=C.INK_SUB)

# Escudos de sus 8 clubes, en orden, a todo lo ancho
CLUBES = ['Athletico', 'Corinthians', 'Grêmio', 'Ceará', 'Sporting Cristal', 'Botafogo', 'U. Católica', 'LDU Quito']
w = 1 - 2 * L
s.caja(L, y0 - 0.098, w, 0.082, color=None, lw=1.1)
ye = y0 - 0.057
for i, club in enumerate(CLUBES):
    s.escudo(club, L + 0.055 + i * (w - 0.11) / (len(CLUBES) - 1), ye, alto_pt=50)
yd = y0 - 0.075
s.texto(L, yd - 0.075, 'Según César Luis Merlo, hay acuerdo de palabra por un año.', fontsize=15.5,
        fontweight='medium')
s.texto(L, yd - 0.100, '¿Quién es, cómo juegan sus equipos y qué podemos esperar?', fontsize=13.5,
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
