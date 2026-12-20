"""Historia de Instagram en video (1080×1920, MP4 sin audio): Nunes dirigiendo desde la banca.
Uso (desde catalisis_nunes/):  python carrusel/historia_video.py videos/nunes_banca_ldu.mp4
Deja libres las zonas que tapa Instagram: ~12% de arriba y ~14% de abajo.
"""
import os
import subprocess
import sys

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from PIL import Image, ImageDraw, ImageFont
from matplotlib import font_manager

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estilo import Lamina, C, L, MARCA, MONO  # noqa: E402

VIDEO = sys.argv[1] if len(sys.argv) > 1 else 'videos/nunes_banca_ldu.mp4'
CORTE = (0.0, 13.0)
SALIDA = 'carrusel/historia_nunes_video.mp4'
FONDO = 'carrusel/historia_nunes_video_fondo.png'
TMP = os.path.join(os.path.dirname(os.path.abspath(__file__)), '_tmp_video')
ARRIBA = 0.888
PAD, RADIO = 9, 26
FX, FY = 1080, 1920

s = Lamina.__new__(Lamina)
s.fig = fig = plt.figure(figsize=(10.8, 19.2), dpi=100)
fig.patch.set_facecolor(C.BG)
s.inv = fig.transFigure.inverted()

# Encabezado y título
t = s.texto(L, ARRIBA - 0.012, MARCA, fontsize=22, fontweight='heavy')
xm = s.der(t)
s.texto(xm + 0.010, ARRIBA - 0.012, '|', fontsize=17, color='#c8c2b7')
s.texto(xm + 0.028, ARRIBA - 0.011, C.espaciado('NUEVO POST'), family=MONO, fontsize=12, color=C.INK_SUB)
s.texto(L - 0.004, 0.815, '¿Quién es Tiago Nunes', fontsize=50, fontweight='heavy')
s.texto(L - 0.004, 0.774, 'y cómo encajaría en Tigres?', fontsize=50, fontweight='heavy')

# Video vertical a la izquierda (16:9 parado)
vw = 562
vh = round(vw * 16 / 9)
vh -= vh % 2
vx, vy = round(L * FX), round((1 - 0.742) * FY)
x, ytop, w, h = vx / FX, 0.742, vw / FX, vh / FY
dx, dy, r = PAD / FX, PAD / FY, RADIO / FX
for off, alpha in [(0.007, 0.05), (0.004, 0.07), (0.002, 0.09)]:
    fig.add_artist(FancyBboxPatch((x - dx + off * 0.3, ytop - h - dy - off), w + 2 * dx, h + 2 * dy,
                                  transform=fig.transFigure, boxstyle=f'round,pad=0,rounding_size={r}',
                                  facecolor='black', edgecolor='none', alpha=alpha))
fig.add_artist(FancyBboxPatch((x - dx, ytop - h - dy), w + 2 * dx, h + 2 * dy, transform=fig.transFigure,
                              boxstyle=f'round,pad=0,rounding_size={r}', facecolor=C.INK, edgecolor='none'))

# Columna derecha: sus 8 clubes y dos datos
xr = x + w + 0.050
s.texto(xr, 0.722, '8', fontsize=64, fontweight='heavy', va='top')
s.texto(xr + 0.085, 0.712, 'clubes', fontsize=17, color=C.INK_SUB, va='top')
s.texto(xr + 0.085, 0.696, 'en 8 años', fontsize=17, color=C.INK_SUB, va='top')
CLUBES = ['Athletico', 'Corinthians', 'Grêmio', 'Ceará', 'Sporting Cristal', 'Botafogo', 'U. Católica', 'LDU Quito']
for i, club in enumerate(CLUBES):
    s.escudo(club, xr + 0.045 + (i % 2) * 0.150, 0.632 - (i // 2) * 0.058, alto_pt=56)
s.texto(xr, 0.440, '210', fontsize=56, fontweight='heavy', va='top')
s.texto(xr, 0.397, 'partidos de liga', fontsize=16, color=C.INK_SUB, va='top')
s.texto(xr, 0.382, 'analizados', fontsize=16, color=C.INK_SUB, va='top')
s.texto(xr, 0.340, '7', fontsize=56, fontweight='heavy', va='top')
s.texto(xr, 0.297, 'títulos', fontsize=16, color=C.INK_SUB, va='top')
s.texto(xr, 0.282, 'como técnico', fontsize=16, color=C.INK_SUB, va='top')

# Debajo del video
s.texto(L, 0.186, 'Según César Luis Merlo, hay acuerdo de palabra por un año.', fontsize=17, fontweight='medium')
b = s.texto(L + 0.030, 0.150, 'Carrusel completo en el perfil →', fontsize=24, fontweight='heavy', color='white',
            va='center')
bb = b.get_window_extent(fig.canvas.get_renderer()).transformed(s.inv)
fig.add_artist(FancyBboxPatch((L, 0.150 - 0.022), bb.x1 - L + 0.030, 0.044, transform=fig.transFigure,
                              boxstyle='round,pad=0,rounding_size=0.018', facecolor=C.INK, edgecolor='none',
                              zorder=-1))
s.texto(L, 0.117, 'Video: TikTok @libertadores · sin audio · Datos: FotMob · títulos y escudos: Wikipedia',
        family=MONO, fontsize=10, color=C.INK_MUTED)
fig.savefig(FONDO, dpi=100, facecolor=C.BG)
plt.close(fig)

# Montaje con ffmpeg: esquinas redondeadas + etiqueta
os.makedirs(TMP, exist_ok=True)
mask, pill = os.path.join(TMP, 'mask_h.png'), os.path.join(TMP, 'pill_h.png')
m = Image.new('L', (vw, vh), 0)
ImageDraw.Draw(m).rounded_rectangle((0, 0, vw - 1, vh - 1), radius=RADIO - PAD // 2, fill=255)
m.save(mask)
fuente = ImageFont.truetype(font_manager.findfont(font_manager.FontProperties(family=C.preparar_fuentes()[0],
                                                                              weight='bold')), 24)
texto = 'VIDEO · EN LA BANCA'
tw = ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(texto, font=fuente)
pw_, ph_ = int(tw) + 74, 46
im = Image.new('RGBA', (pw_, ph_), (0, 0, 0, 0))
d = ImageDraw.Draw(im)
d.rounded_rectangle((0, 0, pw_ - 1, ph_ - 1), radius=ph_ // 2, fill=(22, 21, 26, 225))
d.polygon([(20, 13), (20, 33), (37, 23)], fill=(255, 255, 255, 255))
d.text((48, ph_ / 2), texto, font=fuente, fill=(255, 255, 255, 255), anchor='lm')
im.save(pill)
a, b_ = CORTE
filtro = (f'[0:v]trim={a}:{b_},setpts=PTS-STARTPTS,scale={vw}:{vh}:force_original_aspect_ratio=increase,'
          f'crop={vw}:{vh},fps=30,format=rgba[vid];[2:v]format=gray[m];[vid][m]alphamerge[vr];'
          f'[1:v][vr]overlay={vx}:{vy}:shortest=1[t];[t][3:v]overlay={vx + 18}:{vy + 18},format=yuv420p[out]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', VIDEO, '-loop', '1', '-t', str(b_ - a), '-i', FONDO,
                '-loop', '1', '-i', mask, '-loop', '1', '-i', pill, '-filter_complex', filtro, '-map', '[out]',
                '-an', '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-movflags', '+faststart',
                '-t', str(b_ - a), SALIDA], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '6', '-i', SALIDA, '-frames:v', '1',
                SALIDA.replace('.mp4', '_cuadro.png')], check=True)
print('Video:', SALIDA)
