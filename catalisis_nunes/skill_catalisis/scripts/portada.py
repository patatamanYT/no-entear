"""
Portada (lámina 1) de un carrusel de Instagram, 1080×1350, mismo estilo que grafico.py.

Uso:
    python portada.py portada.json
portada.json:
{
  "salida": "portada.png", "marca": "catálisis", "lamina": "1/4",
  "encabezado": "LIGA MX APERTURA 2026 · DELANTEROS",
  "titulo": ["Ocasiones", "vs Goles"],          # 1 o 2 renglones; la palabra "vs" sale en gris
  "pregunta": ["¿Qué delanteros convierten las oportunidades que tienen", "y cuáles las están perdonando?"],
  "escudos": "todos" | ["América", "Toluca", ...],   # de la carpeta de escudos
  "pildoras": [["600+ MIN", "la más confiable"], ["400+ MIN", "con pocos minutos"], ["LIGUILLA", "los 8 que siguen vivos"]],
  "pie": "Datos: FotMob / FootyMetrics · fase regular J1–17 · escudos: Wikipedia"
}
"""
import os
import sys
import json
import glob

import numpy as np
import matplotlib
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib.offsetbox import OffsetImage, AnnotationBbox
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comun as C  # noqa: E402

if 'ipykernel' not in sys.modules and not os.environ.get('DISPLAY'):
    matplotlib.use('Agg')

with open(sys.argv[1], encoding='utf-8') as f:
    cfg = json.load(f)
CARPETA = cfg.get('carpeta_escudos', 'escudos')
MARCA = cfg.get('marca', 'catálisis')

SANS, MONO = C.preparar_fuentes()
plt.rcParams['font.family'] = SANS
fig = plt.figure(figsize=(10.8, 13.5), dpi=200)
fig.patch.set_facecolor(C.BG)
fig.add_artist(FancyBboxPatch((0.006, 0.006), 0.988, 0.988, transform=fig.transFigure,
                              boxstyle='round,pad=0,rounding_size=0.012',
                              facecolor=C.BG, edgecolor=C.CARD_EDGE, linewidth=1.2, zorder=-10))
L = 0.06
fig.canvas.draw()
inv_f = fig.transFigure.inverted()


def ancho_hasta(t):
    fig.canvas.draw()
    return inv_f.transform(t.get_window_extent())[1][0]


# Encabezado
t = fig.text(L, 0.955, MARCA, fontsize=17, fontweight='heavy', color=C.INK, ha='left', va='baseline')
xm = ancho_hasta(t)
fig.text(xm + 0.008, 0.955, '|', fontsize=15, color='#c8c2b7', ha='left', va='baseline')
fig.text(xm + 0.024, 0.956, C.espaciado(cfg.get('encabezado', '')), family=MONO, fontsize=10.5,
         color=C.INK_SUB, ha='left', va='baseline')
if cfg.get('lamina'):
    fig.text(1 - L, 0.955, cfg['lamina'], family=MONO, fontsize=11, color=C.INK_SUB, ha='right', va='baseline')

# Título (cada renglón puede tener "vs", que sale en gris). Tamaño se reduce si no cabe.
y = 0.735
for renglon in cfg.get('titulo', ['Título']):
    size = 92
    while True:
        xx, partes = L - 0.006, []
        for i, palabra in enumerate(renglon.split(' ')):
            tt = fig.text(xx, y, palabra + ' ', fontsize=size, fontweight='heavy',
                          color=C.VS_GRIS if palabra.lower() == 'vs' else C.INK, ha='left', va='baseline')
            partes.append(tt)
            xx = ancho_hasta(tt)
        if xx <= 1 - L or size <= 50:
            break
        for tt in partes:
            tt.remove()
        size -= 6
    y -= 0.10

# Pregunta
y_preg = y + 0.035
for linea in cfg.get('pregunta', []):
    fig.text(L, y_preg, linea, fontsize=19, color=C.INK, fontweight='medium', ha='left', va='baseline')
    y_preg -= 0.029

# Escudos en dos filas
rutas = sorted(glob.glob(os.path.join(CARPETA, '*.png')))
if cfg.get('escudos', 'todos') != 'todos':
    rutas = [os.path.join(CARPETA, f'{e}.png') for e in cfg['escudos'] if os.path.exists(os.path.join(CARPETA, f'{e}.png'))]
if rutas:
    por_fila = (len(rutas) + 1) // 2 if len(rutas) > 10 else len(rutas)
    filas = [rutas[i:i + por_fila] for i in range(0, len(rutas), por_fila)]
    for fila, yy in zip(filas, (0.400, 0.325)):
        xs = np.linspace(L + 0.035, 1 - L - 0.035, por_fila)[:len(fila)]
        for xpos, ruta in zip(xs, fila):
            img = Image.open(ruta).convert('RGBA')
            img = img.crop(img.getbbox())
            img.thumbnail((200, 200), Image.LANCZOS)
            arr = np.asarray(img)
            fig.add_artist(AnnotationBbox(OffsetImage(arr, zoom=44 / max(arr.shape[:2])), (xpos, yy),
                                          xycoords='figure fraction', frameon=False, pad=0))

# Desliza + píldoras de las láminas que siguen
t = fig.text(L, 0.105, 'Desliza →', fontsize=26, fontweight='heavy', color=C.INK, ha='left', va='baseline')
x_p = ancho_hasta(t) + 0.035
for etiqueta, desc in cfg.get('pildoras', []):
    p = fig.text(x_p, 0.108, etiqueta, fontsize=13, fontweight='bold', color='white', ha='left', va='baseline',
                 bbox=dict(boxstyle='round,pad=0.45,rounding_size=0.8', facecolor=C.INK, edgecolor='none'))
    d = fig.text(x_p, 0.078, desc, fontsize=10.5, color=C.INK_SUB, ha='left', va='baseline')
    x_p = max(ancho_hasta(p) + 0.01, ancho_hasta(d)) + 0.035
if x_p > 1 - L + 0.035:
    print('AVISO: las píldoras se salen de la lámina; acorta las descripciones.')

fig.text(L, 0.026, cfg.get('pie', ''), family=MONO, fontsize=8.5, color=C.INK_MUTED, ha='left', va='baseline')
fig.text(1 - L, 0.026, MARCA, family=MONO, fontsize=8.5, color=C.INK_MUTED, ha='right', va='baseline')

salida = cfg.get('salida', 'portada.png')
plt.savefig(salida, dpi=fig.dpi, facecolor=C.BG)
print(f'Guardado: {salida}\nPara Instagram: {C.guardar_1080(salida)}')
