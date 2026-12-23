"""Portada (1) y cierre (9) con el estilo de catálisis. Correr desde catalisis_nunes/: python valiente/videos.py 1|9 [muestra.png]"""
import sys, subprocess
ARG = sys.argv[1:]; sys.argv = [sys.argv[0], '0']      # carga las piezas de laminas.py sin dibujar nada
exec(open('valiente/laminas.py').read().split('# 2. La historia')[0])
import numpy as np
from matplotlib import font_manager as fm
from PIL import ImageFont, ImageFilter
SOLO = []
import tempfile; TMP = tempfile.mkdtemp()
W_, H_ = 1080, 1350


def capa(txt, x0, x1, y, junta=0.045):
    """Máscara del texto de x0 a x1 (base en y), sin deformar la letra."""
    f = ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Black.otf', 1000); g = Image.new('L', (6000, 1500), 0); x = 100
    for c in txt:
        t = Image.new('L', g.size, 0); ImageDraw.Draw(t).text((x, 1100), c, font=f, fill=255, anchor='ls'); g = ImageChops.lighter(g, t); x += int(f.getlength(c) - junta * 1000)
    g = g.crop(g.getbbox()); g = g.resize((x1 - x0, round(g.height * (x1 - x0) / g.width)), Image.LANCZOS)
    m = Image.new('L', (W_, H_), 0); m.paste(g, (x0, y - g.height)); return m


def dorado(f):
    """Azul marino en las sombras y oro de Tigres en las luces, con un poco del color real."""
    v = f.astype(np.float32); l = (v @ np.array([.35, .5, .15], np.float32) / 255)[..., None]
    k = np.clip((l - .2) / .5, 0, 1); k = k * k * (3 - 2 * k)
    return (np.array([10, 24, 66], np.float32) * (1 - k) + np.array([250, 170, 10], np.float32) * k) * .86 + np.minimum(v, 225) * .14


def recorte(an, al):
    """Nunes sin la orilla azul del fondo original, con contraste natural."""
    im = Image.open('parte4/rec/nunes.png').convert('RGBA').crop((0, 0, 763, int(763 * al / an))).resize((an, al), Image.LANCZOS)
    a = np.asarray(im, np.float32); al_ = im.split()[3].filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.1)); c = a[..., :3]
    orilla = 1 - np.asarray(im.split()[3].filter(ImageFilter.MinFilter(9)).filter(ImageFilter.GaussianBlur(9)), np.float32)[..., None] / 255
    pelo = (np.arange(al) < 330)[:, None, None]; g = c.mean(-1, keepdims=True); azul = np.clip((c[..., 2:] - c[..., :1]) / 40, 0, 1)
    c = np.where(pelo, c * (1 - azul) + g * azul, c); c = c * (1 - .12) + c.mean(-1, keepdims=True) * .12
    return Image.merge('RGBA', (*Image.fromarray(np.clip(c * .97 + 6, 0, 255).astype(np.uint8)).split(), al_))


def armar(n, base, masc, clip, ini, dur, crop, caja, eq, tono=None):
    """Pone el video dentro de la máscara. caja = x, y, ancho, alto."""
    x, y, w, h = caja; B = np.asarray(base, np.float32); M = np.asarray(masc, np.float32)[y:y + h, x:x + w, None] / 255
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(ini), '-t', str(dur), '-i', clip, '-vf', f'crop={crop},scale={w}:{h}:flags=lanczos,eq={eq},fps=30', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    def uno(r):
        o = B.copy(); o[y:y + h, x:x + w] = B[y:y + h, x:x + w] * (1 - M) + (tono or (lambda f: f))(np.frombuffer(r, np.uint8).reshape(h, w, 3)) * M
        return o.round().astype(np.uint8)
    nb = w * h * 3
    if len(ARG) > 1:
        Image.fromarray(uno(p.stdout.read(nb))).save(ARG[1]); p.kill(); return
    o = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W_}x{H_}', '-r', '30', '-i', '-', '-ss', str(ini), '-t', str(dur), '-i', clip, '-map', '0:v', '-map', '1:a',
        '-af', f'loudnorm=I=-16:TP=-1.5,afade=t=in:d=0.15,afade=t=out:st={dur - 1}:d=1', '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-ar', '48000', '-b:a', '192k', '-movflags', '+faststart', '-shortest', f'{OUT}/0{n}.mp4'], stdin=subprocess.PIPE)
    while len(r := p.stdout.read(nb)) == nb: o.stdin.write(uno(r).tobytes())
    o.stdin.close(); o.wait()


if ARG[0] == '1':
    s = V(1)
    s.t(X0, 150, '¿Qué puedes esperar de Tiago Nunes?', 34, 'semibold', TXT)
    s.t(X0 - 4, 268, 'Un Tigres', 116, 'heavy')
    s.t(X0, 700, 'Lo bueno y lo que', 34, 'bold'); s.t(X0, 746, 'te va a hacer sufrir.', 34, 'bold')
    s.t(X0, 826, 'Desliza →', 30, 'semibold', TXT)
    s.t(X0, 1290, 'Video:', 17, c='#7a756c', family=MONO); s.t(X0, 1290 + 25, '@eduardoalvarez127', 17, c='#7a756c', family=MONO); s.t(X0, 1262, 'Foto: Club Tigres', 17, c='#7a756c', family=MONO)
    s.fin(); base = Image.open(f'{OUT}/01.png').convert('RGB'); os.remove(f'{OUT}/01.png')
    m = capa('valiente', 58, 1024, 508); an, xn, yn = 790, 318, 480; al = 1342 - yn; nu = recorte(an, al)
    marco = mascara(1064, 1334, 18); f = Image.new('L', (W_, H_), 0); f.paste(marco, (8, 8))
    A = Image.new('L', (W_, H_), 0); A.paste(nu.split()[3], (xn, yn)); A = ImageChops.multiply(A, f)
    capa_n = Image.new('RGB', (W_, H_)); capa_n.paste(nu.convert('RGB'), (xn, yn)); base.paste(capa_n, (0, 0), A)
    sombra = np.asarray(A.filter(ImageFilter.GaussianBlur(16)), np.float32)[..., None] / 255 * .55
    m = ImageChops.multiply(m, ImageChops.invert(A)); x0, y0, x1, y1 = m.getbbox(); w, h = (x1 - x0 + 3) // 2 * 2, (y1 - y0 + 3) // 2 * 2; print((x0, y0, x1, y1))
    so = sombra[y0:y0 + h, x0:x0 + w]
    armar(1, base, m, 'valiente/video/aficion.mp4', 29.3, 9, f'800:{int(800 * h / w)}:90:225', (x0, y0, w, h), 'contrast=1.05', lambda f: dorado(f) * (1 - so))
else:
    s = V(9)
    s.tit('Los Tigres', 'siempre volvemos', 190, 104)
    s.t(X0, 376, 'En las buenas y en las malas, ahí se está.', 34, 'bold')
    s.cierre('Después de 23 Liguillas seguidas, tocó quedarse fuera.', ['El 9 de enero se empieza de nuevo. ¿Tú ahí vas a estar?'], 'azul', 1090)
    s.notas('Finales: @patux._ · Mosaico: TV Azteca', 'Frase: video de Navidad de Tigres. Racha: TUDN.')
    s.fin(); base = Image.open(f'{OUT}/09.png'); os.remove(f'{OUT}/09.png')
    m = Image.new('L', (W_, H_), 0); m.paste(mascara(952, 640, 22), (X0, 416))
    # la época dorada (comercial, sin el niño) y después el mosaico: inicio, duración, rótulo
    C_, F_ = 'comercial.mov', 'finales.mp4'
    T = [(63.67, 1.1, 'Final 2011', C_), (67.4, 1.5, 'Final 2015', C_), (79.73, 0.9, 'Final 2015', C_), (122.43, 1.2, 'Final 2016', C_), (163.2, 4.0, 'Final 2016', C_),
         (61.35, 1.3, 'Final 2017', F_), (71.2, 1.4, 'Final 2017', F_), (144.0, 1.5, 'Final 2019', F_),
         (163.05, 2.0, 'Final 2023 · Perdía 2-0', F_), (166.8, 1.4, 'Final 2023 · 2-1', F_), (182.0, 1.5, 'Final 2023 · 2-2', F_), (203.6, 3.0, 'Final 2023 · 3-2', F_), (261.75, 2.2, 'Campeón 2023', F_)]
    V_, X_, Y_, L_ = 'valiente/video/', X0, 416, 7.2
    sub = Image.new('RGBA', (952, 640), (0, 0, 0, 0)); fo = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf', 26)
    for i, (_, _, t, _) in enumerate(T):
        q = sub.copy(); d = ImageDraw.Draw(q); an = d.textlength(t, font=fo); d.rounded_rectangle((24, 570, 24 + an + 40, 618), 24, fill=(244, 241, 236, 240)); d.text((44, 594), t, font=fo, fill=(17, 17, 22), anchor='lm'); q.save(f'{TMP}/r{i}.png')
    m.save(f'{TMP}/m.png'); base.save(f'{TMP}/b.png'); mascara(952, 640, 22).save(f'{TMP}/mm.png')
    dg = sum(round(x[1] * 30) for x in T) / 30; tot = dg + L_
    ent = ['-loop', '1', '-framerate', '30', '-i', f'{TMP}/b.png', '-loop', '1', '-framerate', '30', '-i', f'{TMP}/mm.png']; f = ''; k = 2
    for i, (t0, du, r, ar) in enumerate(T):
        n = round(du * 30); ent += ['-ss', str(t0), '-t', str(du + .2), '-i', V_ + ar, '-i', f'{TMP}/r{i}.png']
        f += f"[{k}:v]fps=30,trim=end_frame={n},setpts=PTS-STARTPTS,crop=676:454:0:12,scale=952:640:flags=lanczos,eq=saturation=.88:contrast=1.04,unsharp=5:5:.5,setsar=1[a{i}];[a{i}][{k + 1}:v]overlay=0:0,format=yuv420p[v{i}];".replace('=.', '=0.').replace(':.5', ':0.5'); k += 2
    ent += ['-ss', '21', '-t', str(L_), '-i', V_ + 'mosaico.mp4', '-ss', str(max(0, 21 - dg)), '-t', str(tot), '-i', V_ + 'mosaico.mp4']; N = len(T)
    f += f'[{k}:v]crop=1000:672:40:440,scale=952:640:flags=lanczos,eq=brightness=0.05:saturation=1.15:gamma=1.12,fps=30,setsar=1,format=yuv420p[v{N}];' + ''.join(f'[v{i}]' for i in range(N + 1)) + f'concat=n={N + 1}:v=1[c];[1:v]format=gray[g];[c]format=yuva420p[cc];[cc][g]alphamerge[w];[0:v][w]overlay={X_}:{Y_}:shortest=1,format=yuv420p[o];'
    f += f'[{k + 1}:a]loudnorm=I=-16:TP=-1.5,afade=t=in:d=0.4,afade=t=out:st={tot - 1.2}:d=1.2[s]'; print(dg, tot)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ent, '-filter_complex', f, '-map', '[o]', '-map', '[s]', '-t', f'{tot:.3f}', '-c:v', 'libx264', '-crf', '18', '-c:a', 'aac', '-ar', '48000', '-b:a', '192k', '-movflags', '+faststart', f'{OUT}/09.mp4'], check=True)
