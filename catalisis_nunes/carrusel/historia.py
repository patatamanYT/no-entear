"""Historia de Instagram (1080×1920) que anuncia el carrusel, con el diseño de catálisis.
Uso (desde catalisis_nunes/):  python carrusel/historia.py [foto] ["Crédito"] [montaje]
Deja libres las zonas que tapa Instagram: ~14% de arriba (barra y perfil) y ~17% de abajo (responder).
"""
import os
import sys

import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
from matplotlib.patches import FancyBboxPatch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estilo import Lamina, C, L, MARCA, MONO  # noqa: E402

FOTO = sys.argv[1] if len(sys.argv) > 1 else 'fotos/nunes_tigres_montaje2.png'
CREDITO = sys.argv[2] if len(sys.argv) > 2 else 'Imagen: fotomontaje'
MONTAJE = len(sys.argv) > 3 and sys.argv[3] == 'montaje' or len(sys.argv) <= 1
SALIDA = 'carrusel/historia_nunes.png'
ARRIBA, ABAJO = 0.888, 0.14          # zona segura

s = Lamina.__new__(Lamina)
s.fig = fig = plt.figure(figsize=(10.8, 19.2), dpi=200)
fig.patch.set_facecolor(C.BG)
s.inv = fig.transFigure.inverted()

# Encabezado
t = s.texto(L, ARRIBA - 0.012, MARCA, fontsize=22, fontweight='heavy')
xm = s.der(t)
s.texto(xm + 0.010, ARRIBA - 0.012, '|', fontsize=17, color='#c8c2b7')
s.texto(xm + 0.028, ARRIBA - 0.011, C.espaciado('NUEVO POST'), family=MONO, fontsize=12, color=C.INK_SUB)

# Título
s.texto(L - 0.004, 0.815, '¿Quién es Tiago Nunes', fontsize=50, fontweight='heavy')
s.texto(L - 0.004, 0.774, 'y cómo encajaría en Tigres?', fontsize=50, fontweight='heavy', color=C.VS_GRIS)

# Imagen a todo lo ancho
img = Image.open(FOTO).convert('RGB')
W, H = img.size
w = 1 - 2 * L
fh = w * 10.8 / 19.2 * H / W
y0 = 0.742 - fh
ax = fig.add_axes([L, y0, w, fh])
ax.imshow(np.asarray(img), aspect='auto', interpolation='lanczos')
ax.set_axis_off()
marco = FancyBboxPatch((0, 0), 1, 1, boxstyle='round,pad=0,rounding_size=0.03', transform=ax.transAxes,
                       facecolor='none', edgecolor=C.PANEL_EDGE, linewidth=1.2)
ax.add_patch(marco)
ax.images[0].set_clip_path(marco)
if MONTAJE:
    ax.text(0.015, 0.03, 'FOTOMONTAJE', transform=ax.transAxes, fontsize=10, fontweight='bold', color='white',
            ha='left', va='bottom', bbox=dict(boxstyle='round,pad=0.4,rounding_size=0.8', facecolor=C.INK,
                                              edgecolor='none', alpha=0.85))

# Escudos de sus 8 clubes
CLUBES = ['Athletico', 'Corinthians', 'Grêmio', 'Ceará', 'Sporting Cristal', 'Botafogo', 'U. Católica', 'LDU Quito']
yc = y0 - 0.092
s.caja(L, yc, w, 0.078, color=None, lw=1.1)
for i, club in enumerate(CLUBES):
    s.escudo(club, L + 0.052 + i * (w - 0.104) / (len(CLUBES) - 1), yc + 0.039, alto_pt=72)

# Tres datos, de borde a borde
datos = [('8', 'clubes\nen 8 años'), ('210', 'partidos\nde liga analizados'), ('7', 'títulos\ncomo técnico')]
yn = yc - 0.058
grupos = []
for num, lab in datos:
    tn = s.texto(L, yn, num, fontsize=60, fontweight='heavy')
    te = s.texto(0, yn + 0.013, lab, fontsize=15, color=C.INK_SUB, va='center', linespacing=1.15)
    te.set_x(s.der(tn) + 0.018)
    grupos.append((tn, te, s.der(te) - L))
hueco = (w - sum(g[2] for g in grupos)) / (len(grupos) - 1)
x = L
for tn, te, ancho in grupos:
    dx = x - L
    tn.set_x(L + dx)
    te.set_x(te.get_position()[0] + dx)
    x += ancho + hueco

# Contexto y llamada
ym = yn - 0.075
s.texto(L, ym, 'Según César Luis Merlo, hay acuerdo\nde palabra por un año.', fontsize=24, linespacing=1.2, fontweight='medium')
s.texto(L, ym - 0.026, 'Su carrera, cómo juegan sus equipos y qué esperar en Tigres.', fontsize=16.5,
        color=C.INK_SUB)
yb = ym - 0.073
p = s.pildora(L + 0.012, yb, ' Carrusel completo en el perfil → ', C.INK, size=27)
s.texto(L, yb - 0.030, f'{CREDITO} · Datos: FotMob · títulos y escudos: Wikipedia', family=MONO, fontsize=9.5,
        color=C.INK_MUTED)
assert yb - 0.030 > ABAJO - 0.01, f'El contenido baja a la zona que tapa Instagram ({yb - 0.030:.3f})'

plt.savefig(SALIDA, dpi=fig.dpi, facecolor=C.BG)
plt.close(fig)
salida = SALIDA.replace('.png', '_1080.png')
Image.open(SALIDA).convert('RGB').resize((1080, 1920), Image.LANCZOS).save(salida)
print('Guardado:', salida)
