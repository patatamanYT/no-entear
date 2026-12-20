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


PAD, RADIO = 9, 26          # grosor del marco y radio de las esquinas, en px de 1080
SCRATCH = os.path.join(os.path.dirname(os.path.abspath(__file__)), '_tmp_video')


def _rect_px(caja):
    x, ytop, w, h = caja
    px, py, pw, ph = round(x * 1080), round((1 - ytop) * 1350), round(w * 1080), round(h * 1350)
    return px, py, pw - pw % 2, ph - ph % 2


def _mascara(pw, ph, radio, ruta):
    """Esquinas redondeadas para el video (blanco = se ve)."""
    from PIL import Image, ImageDraw
    m = Image.new('L', (pw, ph), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, pw - 1, ph - 1), radius=radio, fill=255)
    m.save(ruta)


def _etiqueta(texto, ruta):
    """Píldora 'VIDEO' (fondo oscuro, triángulo de play) con transparencia."""
    from PIL import Image, ImageDraw, ImageFont
    from matplotlib import font_manager
    fuente = ImageFont.truetype(font_manager.findfont(font_manager.FontProperties(family=C.preparar_fuentes()[0],
                                                                                  weight='bold')), 24)
    tw = ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(texto, font=fuente)
    w, h = int(tw) + 74, 46
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=h // 2, fill=(22, 21, 26, 225))
    d.polygon([(20, 13), (20, 33), (37, 23)], fill=(255, 255, 255, 255))
    d.text((48, h / 2), texto, font=fuente, fill=(255, 255, 255, 255), anchor='lm')
    im.save(ruta)


def montar(fondo_png, video, cortes, caja, salida, etiqueta='VIDEO'):
    """Pone los cortes [(inicio, fin), ...] del video dentro de caja=(x, y_arriba, w, h) en fracciones de lámina."""
    os.makedirs(SCRATCH, exist_ok=True)
    fondo = fondo_png.replace('.png', '_1080.png')
    px, py, pw, ph = _rect_px(caja)
    mask, pill = os.path.join(SCRATCH, 'mask.png'), os.path.join(SCRATCH, 'pill.png')
    _mascara(pw, ph, RADIO - PAD // 2, mask)
    _etiqueta(etiqueta, pill)
    partes = ''.join(f'[0:v]trim={a}:{b},setpts=PTS-STARTPTS[c{i}];' for i, (a, b) in enumerate(cortes))
    unir = ''.join(f'[c{i}]' for i in range(len(cortes))) + f'concat=n={len(cortes)}:v=1:a=0[v];'
    filtro = (partes + unir +
              f'[v]scale={pw}:{ph}:force_original_aspect_ratio=increase,crop={pw}:{ph},fps=30,format=rgba[vid];'
              f'[2:v]format=gray[m];[vid][m]alphamerge[vr];'
              f'[1:v][vr]overlay={px}:{py}:shortest=1[t];'
              f'[t][3:v]overlay={px + 18}:{py + 18},format=yuv420p[out]')
    dur = sum(b - a for a, b in cortes)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', video, '-loop', '1', '-t', str(dur), '-i', fondo,
                    '-loop', '1', '-i', mask, '-loop', '1', '-i', pill,
                    '-filter_complex', filtro, '-map', '[out]', '-an', '-c:v', 'libx264', '-preset', 'slow',
                    '-crf', '18', '-movflags', '+faststart', '-t', str(dur), salida], check=True)
    # un cuadro del video para revisarlo como imagen
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '2', '-i', salida, '-frames:v', '1',
                    salida.replace('.mp4', '_cuadro.png')], check=True)
    print('Video:', salida, f'({dur:.0f} s)')


def marco(s, caja, color=C.INK):
    """Sombra suave + marco grueso redondeado alrededor de donde irá el video."""
    from matplotlib.patches import FancyBboxPatch
    x, ytop, w, h = caja
    dx, dy = PAD / 1080, PAD / 1350
    r = RADIO / 1080
    for k, (off, alpha) in enumerate([(0.010, 0.05), (0.006, 0.07), (0.003, 0.09)]):
        s.fig.add_artist(FancyBboxPatch((x - dx + off * 0.3, ytop - h - dy - off), w + 2 * dx, h + 2 * dy,
                                        transform=s.fig.transFigure, boxstyle=f'round,pad=0,rounding_size={r}',
                                        facecolor='black', edgecolor='none', alpha=alpha, zorder=1))
    s.fig.add_artist(FancyBboxPatch((x - dx, ytop - h - dy), w + 2 * dx, h + 2 * dy, transform=s.fig.transFigure,
                                    boxstyle=f'round,pad=0,rounding_size={r}', facecolor=color, edgecolor='none',
                                    zorder=2))


# ── 3: Sudamericana 2018 (video horizontal, a lo ancho) ─────────────────────
s = Lamina('TIAGO NUNES · LO MÁS DESTACADO', f'3/{TOTAL}')
s.titulo(['Su primer', 'título grande'])
s.escudo('Athletico', 1 - L - 0.06, 0.84, alto_pt=95)
s.subtitulo('Copa Sudamericana 2018 con Athletico.',
            'Llegó como interino en junio; en diciembre ya era campeón.')
caja3 = (L, 0.695, W, W * 1080 / 1350 * 3 / 4)
marco(s, caja3, '#c8102e')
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
       'carrusel/l3_video_sudamericana.mp4', etiqueta='VIDEO · EL FESTEJO')

# ── 4: LDU 3-0 Palmeiras (video vertical, a la derecha) ────────────────────
s = Lamina('TIAGO NUNES · LO MÁS DESTACADO', f'4/{TOTAL}')
s.titulo(['El 3-0', 'a Palmeiras'])
wv = 0.47
caja4 = (1 - L - wv, 0.735, wv, wv * 1080 / 1350 * 16 / 9)
marco(s, caja4, VERDE)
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
s.pie(['Video: TikTok @libertadoresbr · sin audio', 'Marcadores: Wikipedia (ESPN, CONMEBOL)'])
s.guardar('carrusel/l4_video_palmeiras.png')
montar('carrusel/l4_video_palmeiras.png', PALMEIRAS, [(0.0, 12.5), (53.0, 60.0), (73.0, 84.5)], caja4,
       'carrusel/l4_video_palmeiras.mp4', etiqueta='VIDEO · LOS 3 GOLES')

# ── 15: cierre en video (Nunes en la banca de LDU, a la derecha) ───────────
if len(sys.argv) > 3:
    from matplotlib.patches import FancyBboxPatch
    BANCA = sys.argv[3]
    s = Lamina('TIAGO NUNES · TU TURNO', f'15/{TOTAL}')
    s.titulo(['¿Le', 'alcanzará', 'un año?'], y=0.835, size=62, paso=0.074)
    wv = 0.43
    caja15 = (1 - L - wv, 0.800, wv, wv * 1080 / 1350 * 16 / 9)
    marco(s, caja15, C.INK)
    s.escudo('UANL', L + 0.060, 0.565, alto_pt=120)
    for i, ln in enumerate(['Tigres ya recupera arriba,', 'pero le falta gol en los', 'extremos y él necesita', 'tiempo.']):
        s.texto(L, 0.455 - i * 0.026, ln, fontsize=15.5, fontweight='medium')
    acciones = [('Comenta', '¿funciona o no?', VERDE), ('Comparte', 'con quien dude de él', C.COLORES['azul'][0]),
                ('Guarda', 'y lo revisamos en un torneo', NARANJA)]
    y = 0.300
    for verbo, detalle, col in acciones:
        s.fig.add_artist(FancyBboxPatch((L, y - 0.030), 0.010, 0.052, transform=s.fig.transFigure,
                                        boxstyle='round,pad=0,rounding_size=0.004', facecolor=col, edgecolor='none'))
        s.texto(L + 0.028, y + 0.002, verbo, fontsize=19, fontweight='heavy')
        s.texto(L + 0.028, y - 0.022, detalle, fontsize=13, color=C.INK_SUB)
        y -= 0.068
    t = s.texto(L, 0.075, 'catálisis', fontsize=30, fontweight='heavy')
    s.texto(s.der(t) + 0.020, 0.075, 'futbol explicado con datos', fontsize=15, color=C.INK_SUB)
    s.pie(['', 'Video: TikTok @libertadores · sin audio'])
    s.guardar('carrusel/l15_cierre_video.png')
    montar('carrusel/l15_cierre_video.png', BANCA, [(0.0, 13.0)], caja15, 'carrusel/l15_cierre.mp4',
           etiqueta='VIDEO · EN LA BANCA')
