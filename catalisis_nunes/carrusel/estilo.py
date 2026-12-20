"""Piezas comunes para las láminas de texto/barras con el diseño de catálisis (mismo sistema que la skill)."""
import os
import sys
import glob

import matplotlib
import matplotlib.text
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle
from matplotlib.offsetbox import OffsetImage, AnnotationBbox

SKILL = glob.glob('/root/.claude/plugins/synced/*/analisis-futbol-catalisis/skills/analisis-futbol-catalisis/scripts')
sys.path.insert(0, SKILL[0] if SKILL else os.path.dirname(os.path.abspath(__file__)))
import comun as C  # noqa: E402,F401

MARCA = 'catálisis'
L = 0.06
# Todo el texto y los escudos se ven ESCALA veces más grandes sobre el mismo lienzo 1080×1350
# (se lee en celular). El tamaño en pixeles de la imagen no cambia.
ESCALA = 1.2
SANS, MONO = C.preparar_fuentes()
plt.rcParams['font.family'] = SANS


class Lamina:
    def __init__(self, encabezado, lamina):
        self.fig = fig = plt.figure(figsize=(10.8 / ESCALA, 13.5 / ESCALA), dpi=200 * ESCALA)
        fig.patch.set_facecolor(C.BG)
        fig.add_artist(FancyBboxPatch((0.006, 0.006), 0.988, 0.988, transform=fig.transFigure,
                                      boxstyle='round,pad=0,rounding_size=0.012',
                                      facecolor=C.BG, edgecolor=C.CARD_EDGE, linewidth=1.2, zorder=-10))
        self.inv = fig.transFigure.inverted()
        t = fig.text(L, 0.955, MARCA, fontsize=17, fontweight='heavy', color=C.INK, va='baseline')
        xm = self.der(t)
        fig.text(xm + 0.008, 0.955, '|', fontsize=15, color='#c8c2b7', va='baseline')
        fig.text(xm + 0.024, 0.956, C.espaciado(encabezado), family=MONO, fontsize=10.5, color=C.INK_SUB,
                 va='baseline')
        fig.text(1 - L, 0.955, lamina, family=MONO, fontsize=11, color=C.INK_SUB, ha='right', va='baseline')

    def der(self, t):
        self.fig.canvas.draw()
        return self.inv.transform(t.get_window_extent())[1][0]

    # Jerarquía única para todo el carrusel:
    #   1. título (58, negro)  2. subtítulo (15.5 negro + 13.5 gris)  3. sección (17, negro)
    #   4. texto de apoyo (12-13, gris)  5. etiquetas y pie (mono, 9.5-11, gris)
    def titulo(self, lineas, y=0.872, size=58, paso=0.066):
        """Título en dos líneas, todo en negro."""
        for i, linea in enumerate(lineas):
            self.fig.text(L - 0.004, y - i * paso, linea, fontsize=size / ESCALA, fontweight='heavy', color=C.INK,
                          va='baseline')
        return y - (len(lineas) - 1) * paso

    def subtitulo(self, linea1, linea2=None, y=0.752):
        self.fig.text(L, y, linea1, fontsize=15.5, fontweight='medium', color=C.INK, va='baseline')
        if linea2:
            self.fig.text(L, y - 0.025, linea2, fontsize=13.5, color=C.INK_SUB, va='baseline')

    def seccion(self, y, texto, **kw):
        base = dict(fontsize=17, fontweight='heavy', color=C.INK, va='baseline')
        base.update(kw)
        return self.fig.text(L, y, texto, **base)

    def remate(self, linea1, linea2, color='verde', y=0.075, h=0.075):
        """Caja final con la conclusión de la lámina."""
        self.caja(L, y, 1 - 2 * L, h, color=color)
        self.fig.text(L + 0.025, y + h - 0.028, linea1, fontsize=15, fontweight='bold', color=C.INK, va='baseline')
        self.fig.text(L + 0.025, y + 0.018, linea2, fontsize=12.5, color=C.INK_SUB, va='baseline')

    def texto(self, x, y, s, **kw):
        base = dict(fontsize=16, color=C.INK, va='baseline')
        base.update(kw)
        base['fontsize'] = max(base['fontsize'], 11)  # nada más chico que esto: se lee en celular
        return self.fig.text(x, y, s, **base)

    def pildora(self, x, y, s, color, size=11):
        return self.fig.text(x, y, s, fontsize=size, fontweight='bold', color='white', va='baseline',
                             bbox=dict(boxstyle='round,pad=0.42,rounding_size=0.8', facecolor=color,
                                       edgecolor='none'))

    def caja(self, x, y, w, h, color='gris', lw=1.6):
        borde, relleno = C.COLORES[color] if color in C.COLORES else (C.PANEL_EDGE, C.PANEL)
        self.fig.add_artist(FancyBboxPatch((x, y), w, h, transform=self.fig.transFigure,
                                           boxstyle='round,pad=0,rounding_size=0.012',
                                           facecolor=relleno, edgecolor=borde, linewidth=lw))

    def escudo(self, equipo, x, y, alto_pt=28):
        img = C.cargar_escudo(equipo, 'escudos', alto_px=140)
        if img is None:
            self.fig.add_artist(Circle((x, y), 0.011, transform=self.fig.transFigure, facecolor=C.PANEL_EDGE))
            return
        self.fig.add_artist(AnnotationBbox(OffsetImage(img, zoom=alto_pt / max(img.shape[:2])),
                                           (x, y), xycoords='figure fraction', frameon=False, pad=0))

    def pie(self, lineas):
        for i, s in enumerate(lineas[:2]):
            self.fig.text(L, 0.034 - 0.019 * i, s, family=MONO, fontsize=10.5, color=C.INK_MUTED, va='baseline')

    def revisar(self):
        """Avisa si un texto se sale de la lámina o se encima con otro."""
        revisar(self.fig)

    def guardar(self, salida):
        self.revisar()
        plt.savefig(salida, dpi=self.fig.dpi, facecolor=C.BG)
        plt.close(self.fig)
        print('Guardado:', salida, '->', C.guardar_1080(salida))


def revisar(fig, margen=0.015):
    """Revisión de legibilidad: textos fuera del lienzo y textos encimados (se imprime, no truena)."""
    r = fig.canvas.get_renderer()
    W, H = fig.bbox.width, fig.bbox.height
    textos = [t for t in fig.findobj(matplotlib.text.Text) if t.get_visible() and t.get_text().strip()]
    cajas = []
    for t in textos:
        try:
            b = t.get_window_extent(r)
        except Exception:
            continue
        if b.width < 1:
            continue
        cajas.append((t, b))
        if b.x0 < W * margen or b.x1 > W * (1 - margen) or b.y0 < 0 or b.y1 > H:
            print(f'  ⚠ fuera de la lámina: {t.get_text()[:50]!r}')
    for i in range(len(cajas)):
        for j in range(i + 1, len(cajas)):
            a, b = cajas[i][1], cajas[j][1]
            ix = min(a.x1, b.x1) - max(a.x0, b.x0)
            iy = min(a.y1, b.y1) - max(a.y0, b.y0)
            if ix > 2 and iy > 0.3 * min(a.height, b.height):
                print(f'  ⚠ encimados: {cajas[i][0].get_text()[:35]!r} / {cajas[j][0].get_text()[:35]!r}')
