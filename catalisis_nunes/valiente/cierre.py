"""Cierre: el mosaico "Tigres nunca juega solo". Correr desde catalisis_nunes/: python valiente/cierre.py [muestra segundo]"""
import subprocess, sys, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, 'carrusel')
W, H, SS = 1080, 1350, 2
AZUL, CREMA, AMAR = (13, 71, 150), (244, 241, 236), (250, 186, 30)
F = lambda n, s: ImageFont.truetype(f'parte4/rec/{n}.ttf', s)
def inter(peso, s):
    f = [x for x in glob.glob('/root/.claude/plugins/synced/*/analisis-futbol-catalisis/**/*.ttf', recursive=True) + glob.glob('/usr/share/fonts/**/*.ttf', recursive=True) + glob.glob('/root/**/fonts/**/*.ttf', recursive=True) if 'inter' in x.lower() and peso.lower() in x.lower()]
    return ImageFont.truetype(f[0], s) if f else F('Barlow-700-normal', s)
BIG = 'Barlow-800-italic'
def ajusta(txt, ancho):          # tamaño para llenar el ancho
    s = 100; b = F(BIG, 1000).getbbox(txt); return int(1000 * ancho / (b[2] - b[0]))
def linea(txt, x, y, ancho):     # máscara con la parte alta de las letras en y
    s = ajusta(txt, ancho * SS); f = F(BIG, s); b = f.getbbox(txt); m = Image.new('L', (W * SS, H * SS), 0)
    ImageDraw.Draw(m).text((x * SS - b[0], y * SS - b[1]), txt, font=f, fill=255); return m.resize((W, H), Image.LANCZOS), (b[3] - b[1]) / SS
b = Image.new('RGB', (W, H), AZUL); d = ImageDraw.Draw(b)
d.text((56, 60), 'catálisis', font=inter('ExtraBold', 36), fill=CREMA); d.text((1024, 68), '9/9', font=inter('Medium', 26), fill=CREMA, anchor='ra')
m, h = linea('LOS TIGRES', 48, 140, 984); b.paste(CREMA, (0, 0), m)
y = int(140 + h + 26); m, h2 = linea('SIEMPRE VOLVEMOS', 48, y, 984); b.paste(AMAR, (0, 0), m)
Y, HV = int(y + h2 + 44), 600; print(h, h2, Y)
t = Y + HV + 34
d.text((56, t), 'En las buenas y en las malas, ahí se está.', font=inter('SemiBold', 50), fill=CREMA)
d.text((56, t + 70), 'Después de 23 Liguillas seguidas, tocó quedarse fuera.\nEl 9 de enero se empieza de nuevo. ¿Tú ahí vas a estar?', font=inter('Medium', 36), fill=(214, 226, 243), spacing=10)
d.text((56, 1306), 'Frase: video de Navidad de Tigres · Racha: TUDN', font=inter('Medium', 20), fill=(205, 219, 238))
b.save('valiente/09.png')
I, D = 19.6, 7.8
base = ['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-i', 'valiente/09.png', '-ss', str(I), '-t', str(D), '-i', 'valiente/video/mosaico.mp4']
f = f'[1:v]crop=1080:600:0:500,eq=brightness=0.05:saturation=1.15:gamma=1.12,fps=30,setsar=1[v];[0:v]fps=30[b];[b][v]overlay=0:{Y}:shortest=1,format=yuv420p[o];[1:a]loudnorm=I=-16:TP=-1.5,afade=t=in:d=0.15,afade=t=out:st={D - 1}:d=1[s]'
subprocess.run(base + ['-filter_complex', f, '-map', '[o]', '-map', '[s]', '-t', str(D), '-c:v', 'libx264', '-crf', '17', '-c:a', 'aac', '-ar', '48000', '-b:a', '192k', '-movflags', '+faststart', 'valiente/09.mp4'], check=True)
