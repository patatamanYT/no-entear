"""Reel navideño: Santa Claus, el refuerzo ideal. Correr desde catalisis_nunes/: python navidad/video.py salida.mp4 | muestra.png t1 t2 ..."""
import sys, subprocess, math
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageChops
W, H, FPS, FIN = 1080, 1920, 30, 18.8
BG, INK, SUB, AZUL, NAR = (244, 241, 236), (20, 20, 26), (74, 70, 63), (46, 111, 208), (224, 96, 60)
F = '/usr/share/fonts/opentype/inter/Inter-%s.otf'
fu = lru_cache(None)(lambda p, s: ImageFont.truetype(F % p, s))
cl = lambda v: max(0., min(1., v))
sale = lambda v: 1 - (1 - cl(v)) ** 4
io = lambda v: (lambda x: x * x * x * (x * (6 * x - 15) + 10))(cl(v))
mz = lambda a, b, k: tuple(round(x + (y - x) * k) for x, y in zip(a, b))


def txt(im, x, y, s, px, peso='ExtraBold', c=INK, a='ls', k=1., alto=None):
    """Texto que sube desde una máscara: k de 0 a 1."""
    if k <= 0: return
    f = fu(peso, px); w = int(f.getlength(s)) + 8; h = int(px * 1.35); k = sale(k)
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).text((2, px + (1 - k) * px * 1.1), s, font=f, fill=round(255 * min(1, k * 1.6)), anchor='ls')
    x -= {'l': 0, 'm': w / 2, 'r': w}[a[0]]; im.paste(c, (round(x), round(y - px)), m)


def caja(im, x, y, w, h, borde, relleno, g=3, r=18, k=1.):
    if k <= 0: return
    n = 2; q = Image.new('RGBA', (w * n, h * n), (0, 0, 0, 0)); ImageDraw.Draw(q).rounded_rectangle((1, 1, w * n - 2, h * n - 2), r * n, fill=relleno, outline=borde, width=g * n)
    q = q.resize((w, h), Image.LANCZOS); q.putalpha(q.split()[3].point(lambda v: round(v * sale(k)))); im.paste(q, (x, round(y + 30 * (1 - sale(k)))), q)


nast = Image.open('navidad/nast.jpg').convert('RGB')
SW = 900; _s = np.asarray(nast.resize((SW, round(1600 * SW / 1283)), Image.LANCZOS), np.float32) / np.array([247, 243, 232], np.float32)
_s = np.clip(_s, 0, 1); _m = _s.min(-1, keepdims=True); _k = np.clip((_m - .85) / .08, 0, 1); _s = _s * (1 - _k) + _k
_v = np.ones(_s.shape[:2], np.float32); _b = np.linspace(0, 1, 60); _v[:, :60] *= _b; _v[:, -60:] *= _b[::-1]; _v[:60] *= _b[:, None]; _v[-60:] *= _b[::-1][:, None]
SANTA = (1 - _s) * _v[..., None]
cara = nast.crop((612, 232, 1032, 652)).resize((210, 210), Image.LANCZOS); mc = Image.new('L', (840, 840), 0); ImageDraw.Draw(mc).rounded_rectangle((0, 0, 839, 839), 88, fill=255); mc = mc.resize((210, 210), Image.LANCZOS)
logo = Image.open('parte4/rec/logo_catalisis.png').convert('RGBA').resize((520, 520), Image.LANCZOS)


def cabeza(im):
    txt(im, 64, 230, 'catálisis', 38); d = ImageDraw.Draw(im); d.line((252, 198, 252, 236), fill=(200, 195, 186), width=2)
    d.text((270, 226), 'SCOUTING · EDICIÓN NAVIDAD', font=ImageFont.truetype(MONO, 25), fill=(100, 95, 87), anchor='ls')


MONO = subprocess.run(['fc-match', '-f', '%{file}', 'JetBrains Mono'], capture_output=True, text=True).stdout


def uno(t):
    im = Image.new('RGB', (W, H), BG); cabeza(im)
    if .45 < t:
        p = (t - .45) / .42                                                        # cae, rebota y se asienta
        dy = -1500 * (1 - cl(p) ** 2) if p < 1 else -70 * abs(math.sin((p - 1) * 2.6)) * math.exp(-(p - 1) * 2.2)
        ve = 1 - cl((t - 3.05) / .14) + cl((t - 4.1) / .1)
        y, x = round(650 + dy), 215; a0, b0 = max(0, -y), min(SANTA.shape[0], H - y); w = min(SW, W - x)
        if b0 > a0 and ve > 0:
            B = np.asarray(im, np.float32).copy(); B[y + a0:y + b0, x:x + w] *= 1 - SANTA[a0:b0, :w] * ve; im = Image.fromarray(B.astype(np.uint8))
    txt(im, 58, 372, 'Santa Claus,', 116); txt(im, 58, 500, 'el refuerzo ideal', 116); txt(im, 64, 586, 'para cualquier equipo de futbol', 42, 'Bold', SUB)
    for i, (a, b, t0) in enumerate((('Llega', 'por arriba.', 1.35), ('Nadie', 'lo ve.', 2.75), ('Nunca', 'falla.', 4.1))):
        y = 800 + 150 * i; txt(im, 64, y, a, 50, k=(t - t0) / .4); txt(im, 64, y + 58, b, 50, k=(t - t0 - .1) / .4)
    return im


E = [('Entrega', 100, 'nunca falla', 90), ('Desmarque', 99, 'nadie lo ve llegar', 30), ('Dieta', 2, 'puras galletas', -30), ('Regularidad', 5, 'juega una noche', -90), ('Retorno', 60, 'por la chimenea', 210), ('Velocidad', 98, 'con nueve renos', 150)]
ORDEN = ['Entrega', 'Desmarque', 'Velocidad', 'Retorno', 'Dieta', 'Regularidad']; T0, PASO = 1.5, .72


def dos(t):
    im = Image.new('RGB', (W, H), BG); cabeza(im)
    txt(im, 58, 362, 'El informe', 104); txt(im, 58, 478, 'del Polo Norte', 104)
    k = sale((t - .25) / .5)
    if k > 0: im.paste(cara, (64, round(534 + 30 * (1 - k))), mc.point(lambda v: round(v * k)))
    for i, (a, b) in enumerate((('Club', 'Polo Norte'), ('Posición', 'Llega por arriba'), ('Partidos', 'Uno al año'), ('Contrato', 'Vence hoy'))):
        x, y, k = 304 + (i % 2) * 238, 578 + (i // 2) * 104, (t - .4 - .14 * i) / .4; txt(im, x, y, a, 25, 'Medium', SUB, k=k); txt(im, x, y + 40, b, 31, k=k)
    fin = T0 + 6 * PASO + .3; caja(im, 812, 534, 204, 210, AZUL, (227, 236, 251), 4, k=(t - .9) / .4); txt(im, 914, 588, 'Encaje', 28, 'Bold', a='ms', k=(t - .95) / .4)
    if t > fin: txt(im, 914, 698, str(round(10 * sale((t - fin) / .6))), 110, c=AZUL, a='ms')
    elif t > 1.2: txt(im, 914, 698, '?', 110, c=(170, 188, 220), a='ms')
    caja(im, 64, 776, 952, 594, (226, 221, 211), (253, 252, 248), 2, k=(t - .8) / .4)
    if t > 1:
        n = 2; q = Image.new('RGB', (560 * n, 480 * n), (253, 252, 248)); cx, cy, R = 280, 240, 176
        P = lambda v, a: ((cx + R * v / 100 * math.cos(math.radians(a))) * n, (cy - R * v / 100 * math.sin(math.radians(a))) * n); d = ImageDraw.Draw(q)
        for r, c in ((100, (207, 200, 187)), (50, (214, 208, 197))): h = [P(r, a) for *_, a in E]; d.line(h + h[:2], fill=c, width=4, joint='curve')
        for *_, a in E: d.line([P(0, 0), P(100, a)], fill=(227, 221, 209), width=3)
        pts = [P(v * sale((t - T0 - PASO * ORDEN.index(nm)) / .5), a) for nm, v, _, a in E]
        if t > T0:
            o = Image.new('L', q.size, 0); ImageDraw.Draw(o).polygon(pts, fill=52); q.paste(AZUL, (0, 0), o); d.line(pts + pts[:2], fill=AZUL, width=8, joint='curve')
            for a, b in pts: d.ellipse((a - 14, b - 14, a + 14, b + 14), fill=(255, 255, 255)); d.ellipse((a - 11, b - 11, a + 11, b + 11), fill=AZUL)
        q = q.resize((560, 480), Image.LANCZOS); k = sale((t - 1) / .4); im.paste(Image.blend(Image.new('RGB', q.size, (253, 252, 248)), q, k), (260, 832))
        for nm, v, no, a in E:
            t1 = T0 + PASO * ORDEN.index(nm); k = (t - t1) / .35; c = AZUL if v > 50 else NAR; n_ = str(round(v * sale((t - t1) / .5)))
            x, y = 540 + R * math.cos(math.radians(a)), 1072 - R * math.sin(math.radians(a))
            if abs(a) == 90:
                y = y - 26 if a > 0 else y + 58; txt(im, 532, y, n_, 46, c=c, a='rs', k=k); txt(im, 548, y - 2, nm, 30, 'Bold', k=k); txt(im, 548 + fu('Bold', 30).getlength(nm) + 14, y - 2, no, 25, 'Regular', SUB, k=k - .5)
            else:
                g = 1 if x > 540 else -1; h = 'ls' if g > 0 else 'rs'; x += 24 * g
                txt(im, x, y - 14, nm, 30, 'Bold', a=h, k=k); txt(im, x, y + 34, n_, 48, c=c, a=h, k=k); txt(im, x, y + 68, no, 25, 'Regular', SUB, a=h, k=k - .5)
    t2 = fin + 1.1; caja(im, 64, 1398, 952, 142, AZUL, (227, 236, 251), 4, k=(t - t2) / .35)
    txt(im, 94, 1456, 'Lo único malo:', 38, k=(t - t2 - .15) / .35); txt(im, 94 + fu('ExtraBold', 38).getlength('Lo único malo: '), 1456, 'ocupa plaza de extranjero.', 38, k=(t - t2 - .95) / .35)
    txt(im, 94, 1508, 'Pero esta noche no falla.', 34, 'Medium', SUB, k=(t - t2 - 2) / .35)
    return im


C1, C2 = 5.6, 16.0


def cierre(t):
    im = Image.new('RGB', (W, H), BG); k = sale((t - .1) / .5); g = logo.copy(); g.putalpha(g.split()[3].point(lambda v: round(v * k))); im.paste(g, (280, round(520 + 40 * (1 - k))), g)
    txt(im, 540, 1190, '¡Feliz Navidad!', 108, a='ms', k=(t - .3) / .5); txt(im, 540, 1290, '@catalisisft', 46, 'Bold', AZUL, 'ms', (t - .55) / .5); txt(im, 540, 1500, 'Ilustración: Thomas Nast', 24, 'Medium', SUB, 'ms', (t - .7) / .5); return im


def cuadro(t):
    for c, a, b, d in ((C1, uno, dos, .25), (C2, dos, cierre, .1)):
        if c <= t < c + .5:                                                         # la hoja sube y entra la siguiente
            k = io((t - c) / .5); y = round(H * k); im = Image.new('RGB', (W, H), BG); im.paste(a(t - (0 if a is uno else C1 + .3)), (0, -y)); im.paste(b(0), (0, H - y)); return im
    return uno(t) if t < C1 else dos(t - C1 - .3) if t < C2 else cierre(t - C2 - .4)


def cuadro_b(t): return cuadro(t).tobytes()


if __name__ == '__main__':
    A = sys.argv[1:]
    if A[0].endswith('.png'):
        ts = [float(x) for x in A[1:]]; n = 6; g = Image.new('RGB', (n * 405, math.ceil(len(ts) / n) * 720))
        for i, t in enumerate(ts): g.paste(cuadro(t).resize((400, 711), Image.LANCZOS), (i % n * 405, i // n * 720))
        g.save(A[0]); sys.exit()
    from multiprocessing import Pool
    o = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-shortest', '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-movflags', '+faststart', A[0]], stdin=subprocess.PIPE)
    with Pool(4) as p:
        for f in p.imap(cuadro_b, [i / FPS for i in range(round(FIN * FPS))], 8): o.stdin.write(f)
    o.stdin.close(); o.wait()
