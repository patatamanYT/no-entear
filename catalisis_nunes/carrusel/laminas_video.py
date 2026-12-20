"""Láminas en video (1080×1350, MP4 sin audio) con el diseño de catálisis.
Correr desde catalisis_nunes/:  python carrusel/laminas_video.py <video_sudamericana.mp4> <video_palmeiras.mp4>

El fondo (encabezado, título, textos) se dibuja con estilo.Lamina y el video se monta encima con ffmpeg.
Los clips vienen de cuentas de TikTok (marca visible en el video); el crédito va en el pie.
"""
import os
import subprocess
import sys

from matplotlib.lines import Line2D

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estilo import Lamina, C, L, MONO  # noqa: E402

TOTAL = 15
W = 1 - 2 * L
VERDE, NARANJA = C.COLORES['verde'][0], C.COLORES['naranja'][0]
SUDAMERICANA, PALMEIRAS = sys.argv[1], sys.argv[2]


def montar(fondo_png, video, cortes, caja, salida, escala_ancho=None):
    """Pone los cortes [(inicio, fin), ...] del video dentro de caja=(x, y_arriba, w, h) en fracciones de lámina."""
    fondo = fondo_png.replace('.png', '_1080.png')
    x, ytop, w, h = caja
    px, py, pw, ph = round(x * 1080), round((1 - ytop) * 1350), round(w * 1080), round(h * 1350)
    pw, ph = pw - pw % 2, ph - ph % 2
    partes = ''.join(f'[0:v]trim={a}:{b},setpts=PTS-STARTPTS[c{i}];' for i, (a, b) in enumerate(cortes))
    unir = ''.join(f'[c{i}]' for i in range(len(cortes))) + f'concat=n={len(cortes)}:v=1:a=0[v];'
    filtro = (partes + unir +
              f'[v]scale={pw}:{ph}:force_original_aspect_ratio=increase,crop={pw}:{ph},fps=30[vid];'
              f'[1:v][vid]overlay={px}:{py}:shortest=1,format=yuv420p[out]')
    dur = sum(b - a for a, b in cortes)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', video, '-loop', '1', '-t', str(dur), '-i', fondo,
                    '-filter_complex', filtro, '-map', '[out]', '-an', '-c:v', 'libx264', '-preset', 'slow',
                    '-crf', '18', '-movflags', '+faststart', salida], check=True)
    # portada del video (primer cuadro) para revisarla como imagen
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '2', '-i', salida, '-frames:v', '1',
                    salida.replace('.mp4', '_cuadro.png')], check=True)
    print('Video:', salida, f'({dur:.0f} s)')


def marco(s, caja):
    x, ytop, w, h = caja
    s.caja(x - 0.004, ytop - h - 0.003, w + 0.008, h + 0.006, color=None, lw=1.2)


# ── 3: Sudamericana 2018 (video horizontal, a lo ancho) ─────────────────────
s = Lamina('TIAGO NUNES · LO MÁS DESTACADO', f'3/{TOTAL}')
s.titulo(['Su primer', 'título grande'])
s.escudo('Athletico', 1 - L - 0.06, 0.84, alto_pt=95)
s.subtitulo('Copa Sudamericana 2018 con Athletico.',
            'Llegó como interino en junio; en diciembre ya era campeón.')
caja3 = (L, 0.695, W, W * 1080 / 1350 * 3 / 4)
marco(s, caja3)
yb = caja3[1] - caja3[3] - 0.078
for i, (num, l1, l2, col) in enumerate([('2-2', 'global', 'vs Junior', C.INK),
                                        ('4-3', 'en penales', 'en Curitiba', VERDE),
                                        ('6', 'meses', 'de interino a campeón', C.INK)]):
    x = L + i * W / 3
    t = s.texto(x, yb, num, fontsize=44, fontweight='heavy', color=col)
    s.texto(s.der(t) + 0.015, yb + 0.020, l1, fontsize=14, fontweight='bold')
    s.texto(s.der(t) + 0.015, yb - 0.004, l2, fontsize=13, color=C.INK_SUB)
s.pie(['Video: TikTok @weare.cap · sin audio · datos: Wikipedia (final de la Sudamericana 2018)', ''])
s.guardar('carrusel/l3_video_sudamericana.png')
montar('carrusel/l3_video_sudamericana.png', SUDAMERICANA, [(7.0, 16.9)], caja3,
       'carrusel/l3_video_sudamericana.mp4')

# ── 4: LDU 3-0 Palmeiras (video vertical, a la derecha) ────────────────────
s = Lamina('TIAGO NUNES · LO MÁS DESTACADO', f'4/{TOTAL}')
s.titulo(['El 3-0', 'a Palmeiras'])
wv = 0.47
caja4 = (1 - L - wv, 0.735, wv, wv * 1080 / 1350 * 16 / 9)
marco(s, caja4)
xc = L
s.texto(xc, 0.700, C.espaciado('LIBERTADORES 2025'), fontsize=12, family=MONO, color=C.INK_SUB, fontweight='bold')
s.escudo('LDU Quito', xc + 0.030, 0.652, alto_pt=50)
s.texto(xc + 0.075, 0.652, 'vs', fontsize=15, color=C.INK_SUB, va='center')
s.escudo('Palmeiras', xc + 0.135, 0.652, alto_pt=50)
s.texto(xc - 0.004, 0.528, '3-0', fontsize=84, fontweight='heavy', color=VERDE)
s.texto(xc, 0.490, 'Ida de semifinal', fontsize=17, fontweight='heavy')
s.texto(xc, 0.462, 'en Quito, 23 oct 2025', fontsize=14, color=C.INK_SUB)
s.fig.add_artist(Line2D([xc, xc + 0.36], [0.425, 0.425], transform=s.fig.transFigure, color=C.PANEL_EDGE, lw=1.2))
s.texto(xc, 0.385, 'La vuelta', fontsize=14, color=C.INK_SUB)
s.texto(xc - 0.002, 0.330, '0-4', fontsize=44, fontweight='heavy', color=NARANJA)
s.texto(xc, 0.290, 'en São Paulo.', fontsize=15, fontweight='bold')
s.texto(xc, 0.262, 'Quedó fuera por un gol', fontsize=14, color=C.INK_SUB)
s.texto(xc, 0.237, '(3-4 en el global).', fontsize=14, color=C.INK_SUB)
s.texto(xc, 0.150, 'En el video:', fontsize=13, color=C.INK_SUB)
s.texto(xc, 0.124, 'los 3 goles de la ida.', fontsize=15, fontweight='bold')
s.pie(['Video: TikTok @libertadoresbr · sin audio', 'Marcadores: Wikipedia (ESPN, CONMEBOL)'])
s.guardar('carrusel/l4_video_palmeiras.png')
montar('carrusel/l4_video_palmeiras.png', PALMEIRAS, [(0.0, 12.5), (53.0, 60.0), (73.0, 84.5)], caja4,
       'carrusel/l4_video_palmeiras.mp4')
