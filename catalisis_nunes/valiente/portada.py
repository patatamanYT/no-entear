"""Portada: la afición dentro de las letras y Nunes al frente. Correr desde catalisis_nunes/: python valiente/portada.py [muestra]"""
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
base = Image.new('RGB', (W, H), AZUL)
m1, h1 = linea('UN TIGRES', 48, 212, 984); base.paste(CREMA, (0, 0), m1)
y2 = int(212 + h1 + 30); m2, h2 = linea('VALIENTE', 48, y2, 984)
_b = m2.filter(ImageFilter.MaxFilter(9)); base.paste(AMAR, (0, 0), _b); print('alto', h1, h2, 'y2', y2)
arriba = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(arriba)
n = Image.open('parte4/rec/nunes.png').convert('RGBA'); an = 780; n = n.resize((an, int(n.height * an / n.width)), Image.LANCZOS)
yn = int(y2 + h2 - 44); arriba.alpha_composite(n.crop((0, 0, an, H - yn)), (316, yn))
d.text((56, 60), 'catálisis', font=inter('ExtraBold', 36), fill=CREMA); d.text((1024, 68), '1/9', font=inter('Medium', 26), fill=CREMA, anchor='ra')
d.text((56, 130), '¿Qué puedes esperar de Tiago Nunes?', font=inter('SemiBold', 40), fill=AMAR)
f = inter('ExtraBold', 44)
d.text((56, 850), 'Lo bueno\ny lo que te va\na hacer sufrir', font=inter('SemiBold', 46), fill=CREMA, spacing=12)
d.text((56, 1062), 'Desliza', font=f, fill=AMAR); d.line((204, 1092, 262, 1092), fill=AMAR, width=7); d.line((240, 1070, 263, 1092, 240, 1114), fill=AMAR, width=7, joint='curve')
d.text((56, 1262), 'Video: @eduardoalvarez127\nFoto: Club Tigres', font=inter('Medium', 20), fill=(205, 219, 238), spacing=6)
B = np.asarray(base, np.float32); M = np.asarray(m2, np.float32)[..., None] / 255; A = np.asarray(arriba, np.float32); a = A[..., 3:] / 255; A = A[..., :3]
hv = int(h2) + 16; wv = int(hv * 1.7778); wv = max(wv, W); hv = int(wv / 1.7778)
def compon(fr):
    v = np.zeros((H, W, 3), np.float32); v[y2 - 8:y2 - 8 + hv] = fr
    o = B * (1 - M) + v * M; return (o * (1 - a) + A * a).clip(0, 255).astype(np.uint8)
S0, D = ('29.3', 9.0); corte = 235      # se salta la franja oscura de arriba
FF = ['ffmpeg', '-v', 'error', '-ss', S0, '-t', str(D), '-i', 'valiente/video/aficion.mp4', '-vf', f'crop=880:190:60:{corte},scale={W}:-2:flags=lanczos,eq=brightness=0.13:contrast=1.12:saturation=1.3:gamma=1.15,fps=30', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
hv = 2 * round(W * 190 / 880 / 2); p = subprocess.Popen(FF, stdout=subprocess.PIPE); nb = W * hv * 3
if len(sys.argv) > 1:
    fr = np.frombuffer(p.stdout.read(nb), np.uint8).reshape(hv, W, 3); p.kill(); Image.fromarray(compon(fr)).save(sys.argv[1]); sys.exit()
L = D; o = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-ss', S0, '-t', str(D), '-i', 'valiente/video/aficion.mp4', '-map', '0:v', '-map', '1:a',
     '-af', f'loudnorm=I=-16:TP=-1.5,afade=t=in:d=0.15,afade=t=out:st={L - 1}:d=1', '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-ar', '48000', '-b:a', '192k', '-movflags', '+faststart', '-shortest', 'valiente/01.mp4'], stdin=subprocess.PIPE)
while True:
    r = p.stdout.read(nb)
    if len(r) < nb: break
    o.stdin.write(compon(np.frombuffer(r, np.uint8).reshape(hv, W, 3)).tobytes())
o.stdin.close(); o.wait()
