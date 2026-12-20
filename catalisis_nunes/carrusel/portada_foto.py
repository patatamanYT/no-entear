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

s = Lamina('TIGRES · EL POSIBLE NUEVO TÉCNICO', '1/11')
s.titulo(['¿Quién es Tiago Nunes', 'y cómo encajaría en Tigres?'], y=0.868, size=50, paso=0.058)

img = Image.open(FOTO).convert('RGB')
W, H = img.size
HORIZONTAL = W > H
# Horizontal: foto a todo lo ancho y datos en fila abajo. Vertical: foto a la izquierda y datos a la derecha.
fw = 1 - 2 * L if HORIZONTAL else 0.44           # ancho en fracción de figura
fh = fw * 10.8 / 13.5 * H / W                    # alto que respeta la proporción de la foto
y0 = 0.775 - fh
ax = s.fig.add_axes([L, y0, fw, fh])
ax.imshow(np.asarray(img), aspect='auto', interpolation='lanczos')
ax.set_axis_off()
marco = FancyBboxPatch((0, 0), 1, 1, boxstyle='round,pad=0,rounding_size=0.03', transform=ax.transAxes,
                       facecolor='none', edgecolor=C.PANEL_EDGE, linewidth=1.2)
ax.add_patch(marco)
ax.images[0].set_clip_path(marco)
if len(sys.argv) > 4 and sys.argv[4] == 'montaje':  # aviso visible sobre la imagen
    ax.text(0.015 if HORIZONTAL else 0.04, 0.03, 'FOTOMONTAJE', transform=ax.transAxes, fontsize=10,
            fontweight='bold', color='white', ha='left', va='bottom',
            bbox=dict(boxstyle='round,pad=0.4,rounding_size=0.8', facecolor=C.INK, edgecolor='none', alpha=0.85))

datos = [('8', 'clubes en 8 años'), ('210', 'partidos de liga analizados'), ('7', 'títulos como técnico')]
if not HORIZONTAL:
    xd = L + fw + 0.05
    for i, (num, lab) in enumerate(datos):
        yy = 0.775 - i * fh / 3 - 0.085
        s.texto(xd, yy, num, fontsize=58, fontweight='heavy', color=C.INK)
        s.texto(xd, yy - 0.036, lab, fontsize=13.5, color=C.INK_SUB)

# Escudos de sus 8 clubes, en orden, a todo lo ancho
CLUBES = ['Athletico', 'Corinthians', 'Grêmio', 'Ceará', 'Sporting Cristal', 'Botafogo', 'U. Católica', 'LDU Quito']
w = 1 - 2 * L
yc = y0 - 0.092
s.caja(L, yc, w, 0.078, color=None, lw=1.1)
for i, club in enumerate(CLUBES):
    s.escudo(club, L + 0.055 + i * (w - 0.11) / (len(CLUBES) - 1), yc + 0.039, alto_pt=48)

if HORIZONTAL:
    yn = yc - 0.062
    grupos = []
    for i, (num, lab) in enumerate(datos):
        t = s.texto(L, yn, num, fontsize=46, fontweight='heavy', color=C.INK)
        e = s.texto(0, yn + 0.016, lab.replace(' en', chr(10) + 'en') if i == 0 else lab.replace(' ', chr(10), 1),
                    fontsize=12.5, color=C.INK_SUB, va='center', linespacing=1.15)
        sep = 0.015
        e.set_x(s.der(t) + sep)
        grupos.append((t, e, s.der(t) - L + sep + (s.der(e) - e.get_position()[0])))
    # Primer dato pegado al margen izquierdo, último al derecho y espacios iguales entre ellos
    hueco = (w - sum(g[2] for g in grupos)) / (len(grupos) - 1)
    x = L
    for t, e, ancho in grupos:
        dx = x - t.get_position()[0]
        t.set_x(t.get_position()[0] + dx)
        e.set_x(e.get_position()[0] + dx)
        x += ancho + hueco
    ym = yn - 0.052
else:
    ym = yc - 0.05
s.texto(L, ym, 'Según César Luis Merlo, hay acuerdo de palabra por un año.', fontsize=15.5, fontweight='medium')
s.texto(L, ym - 0.025, '¿Quién es, cómo juegan sus equipos y qué podemos esperar?', fontsize=13.5, color=C.INK_SUB)
assert ym - 0.025 > 0.135, 'El texto choca con "Desliza"'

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
