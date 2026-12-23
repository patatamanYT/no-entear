"""Portada (1) y cierre (9) con el estilo de catálisis. Correr desde catalisis_nunes/: python valiente/videos.py 1|9 [muestra.png]"""
import sys, subprocess
ARG = sys.argv[1:]; sys.argv = [sys.argv[0], '0']      # carga las piezas de laminas.py sin dibujar nada
exec(open('valiente/laminas.py').read().split('# 2. La historia')[0])
import numpy as np
from matplotlib import font_manager as fm
from PIL import ImageFont
SOLO = []
W_, H_ = 1080, 1350


def capa(txt, x0, x1, y, alto=1.0, junta=0.05):
    """Máscara del texto de x0 a x1 (base en y): letra gruesa y junta; alto la estira un poco hacia arriba."""
    ruta = fm.findfont(fm.FontProperties(family=plt.rcParams['font.family'], weight='black'))
    f = ImageFont.truetype(ruta, 1000); av = [f.getlength(c) - junta * 1000 for c in txt]
    g = Image.new('L', (int(sum(av)) + 300, 1500), 0); x = 100
    for c, a in zip(txt, av):
        t = Image.new('L', g.size, 0); ImageDraw.Draw(t).text((x, 1100), c, font=f, fill=255, anchor='ls'); g = ImageChops.lighter(g, t); x += a
    b = g.getbbox(); e = (x1 - x0) / (b[2] - b[0]); g = g.crop((b[0], b[1], b[2], b[3])).resize((x1 - x0, round((b[3] - b[1]) * e * alto)), Image.LANCZOS)
    m = Image.new('L', (W_, H_), 0); m.paste(g, (x0, y - g.height)); return m


def armar(n, base, masc, clip, ini, dur, crop, caja, eq):
    """Pone el video dentro de la máscara. caja = x, y, ancho, alto."""
    x, y, w, h = caja; B = np.asarray(base, np.float32); M = np.asarray(masc, np.float32)[y:y + h, x:x + w, None] / 255
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(ini), '-t', str(dur), '-i', clip, '-vf', f'crop={crop},scale={w}:{h}:flags=lanczos,eq={eq},fps=30', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    def uno(r):
        o = B.copy(); o[y:y + h, x:x + w] = B[y:y + h, x:x + w] * (1 - M) + np.frombuffer(r, np.uint8).reshape(h, w, 3) * M
        return o.round().astype(np.uint8)
    nb = w * h * 3
    if len(ARG) > 1:
        Image.fromarray(uno(p.stdout.read(nb))).save(ARG[1]); p.kill(); return
    o = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W_}x{H_}', '-r', '30', '-i', '-', '-ss', str(ini), '-t', str(dur), '-i', clip, '-map', '0:v', '-map', '1:a',
        '-af', f'loudnorm=I=-16:TP=-1.5,afade=t=in:d=0.15,afade=t=out:st={dur - 1}:d=1', '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-ar', '48000', '-b:a', '192k', '-movflags', '+faststart', '-shortest', f'{OUT}/0{n}.mp4'], stdin=subprocess.PIPE)
    while len(r := p.stdout.read(nb)) == nb: o.stdin.write(uno(r).tobytes())
    o.stdin.close(); o.wait()


if ARG[0] == '1':
    s = V(1); alto = 1.3
    s.t(X0, 146, '¿Qué puedes esperar de Tiago Nunes?', 36, 'bold', TXT)
    s.t(X0 - 4, 262, 'Un Tigres', 112, 'heavy')
    s.t(X0, 850, 'Lo bueno', 44, 'heavy'); s.t(X0, 906, 'y lo que te va', 44, 'heavy'); s.t(X0, 962, 'a hacer sufrir.', 44, 'heavy')
    s.t(X0, 1080, 'Desliza →', 42, 'heavy')
    s.t(X0, 1290, 'Video: @eduardoalvarez127', 18.5, c='#7a756c', family=MONO); s.t(X0, 1317, 'Foto: Club Tigres', 18.5, c='#7a756c', family=MONO)
    base_y = int(300 + 232 * alto); m = capa('valiente', 34, 1046, base_y, alto)
    yn = base_y - 34; an = 660; al = 1342 - yn; nu = Image.open('parte4/rec/nunes.png').convert('RGBA').crop((0, 0, 763, int(763 * al / an)))
    s.img(nu, 400, yn, an, al)
    s.fin(); base = Image.open(f'{OUT}/01.png').convert('RGB'); os.remove(f'{OUT}/01.png')
    q = Image.new('L', (W_, H_), 0); q.paste(nu.resize((an, al), Image.LANCZOS).split()[3], (400, yn)); q = ImageChops.invert(q)
    from PIL import ImageFilter
    base.paste((17, 17, 22), (0, 0), ImageChops.multiply(m.filter(ImageFilter.MaxFilter(7)), q)); m = ImageChops.multiply(m, q)   # filo negro para que la palabra no se pierda con las banderas blancas
    x0, y0, x1, y1 = m.getbbox(); w, h = (x1 - x0 + 3) // 2 * 2, (y1 - y0 + 3) // 2 * 2; print((x0, y0, x1, y1))
    armar(1, base, m, 'valiente/video/aficion.mp4', 29.3, 9, f'900:{int(900 * h / w)}:40:205', (x0, y0, w, h), 'brightness=0.06:contrast=1.12:saturation=1.35:gamma=1.12')
else:
    s = V(9)
    s.tit('Los Tigres', 'siempre volvemos', 190, 104)
    s.t(X0, 376, 'En las buenas y en las malas, ahí se está.', 34, 'bold')
    s.cierre('Después de 23 Liguillas seguidas, tocó quedarse fuera.', ['El 9 de enero se empieza de nuevo. ¿Tú ahí vas a estar?'], 'azul', 1090)
    s.notas('Frase: video de Navidad de Tigres.', 'Racha: TUDN.')
    s.fin(); base = Image.open(f'{OUT}/09.png'); os.remove(f'{OUT}/09.png')
    m = Image.new('L', (W_, H_), 0); m.paste(mascara(952, 640, 22), (X0, 416))
    armar(9, base, m, 'valiente/video/mosaico.mp4', 21.0, 7.2, '1000:672:40:440', (X0, 416, 952, 640), 'brightness=0.05:saturation=1.15:gamma=1.12')
