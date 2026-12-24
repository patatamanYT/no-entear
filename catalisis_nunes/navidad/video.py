"""Reel navideño: Santa Claus, el refuerzo ideal. Correr desde catalisis_nunes/: python navidad/video.py salida.mp4 | muestra.png t1 t2 ..."""
import sys, subprocess, math
from functools import lru_cache
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageChops
W, H, FPS, FIN = 1080, 1920, 30, 34.2
Q = 1.  # sobremuestreo del lienzo activo
BG, INK, SUB, AZUL, NAR = (244, 241, 236), (20, 20, 26), (74, 70, 63), (46, 111, 208), (224, 96, 60)
F = '/usr/share/fonts/opentype/inter/Inter-%s.otf'
fu = lru_cache(None)(lambda p, s: ImageFont.truetype(F % p, s))
cl = lambda v: max(0., min(1., v))
sale = lambda v: 1 - 2 ** (-10 * cl(v)) if v < 1 else 1.
io = lambda v: (lambda x: x * x * x * (x * (6 * x - 15) + 10))(cl(v))
mz = lambda a, b, k: tuple(round(x + (y - x) * k) for x, y in zip(a, b))


def txt(im, x, y, s, px, peso='ExtraBold', c=INK, a='ls', k=1., alto=None):
    """Texto que sube desde una máscara: k de 0 a 1."""
    if k <= 0: return
    x, y, px = x * Q, y * Q, round(px * Q); f = fu(peso, px); w = int(f.getlength(s)) + 8; h = int(px * 1.35); k = sale(k)
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).text((2, px + (1 - k) * px * 1.1), s, font=f, fill=round(255 * min(1, k * 1.6)), anchor='ls')
    x -= {'l': 0, 'm': w / 2, 'r': w}[a[0]]; im.paste(c, (round(x), round(y - px)), m)


def caja(im, x, y, w, h, borde, relleno, g=3, r=18, k=1.):
    if k <= 0: return
    x, y, w, h, r = (round(v * Q) for v in (x, y, w, h, r)); n = 2; q = Image.new('RGBA', (w * n, h * n), (0, 0, 0, 0)); ImageDraw.Draw(q).rounded_rectangle((1, 1, w * n - 2, h * n - 2), r * n, fill=relleno, outline=borde, width=g * n)
    q = q.resize((w, h), Image.LANCZOS); q.putalpha(q.split()[3].point(lambda v: round(v * sale(k)))); im.paste(q, (x, round(y + 30 * (1 - sale(k)))), q)


nast = Image.open('navidad/nast.jpg').convert('RGB')
_s = np.clip(np.asarray(nast, np.float32) / np.array([247, 243, 232], np.float32), 0, 1); _m = _s.min(-1, keepdims=True); _k = np.clip((_m - .85) / .08, 0, 1); _s = _s * (1 - _k) + _k
_v = np.ones(_s.shape[:2], np.float32); _b = np.linspace(0, 1, 86); _v[:, :86] *= _b; _v[:, -86:] *= _b[::-1]; _v[:86] *= _b[:, None]; _v[-86:] *= _b[::-1][:, None]
TINTA = (1 - _s) * _v[..., None]; TINTA_M = cv2.resize(TINTA, None, fx=.72, fy=.72, interpolation=cv2.INTER_AREA)
_g = np.random.default_rng(4); RUIDO = cv2.GaussianBlur(_g.random((H, W)).astype(np.float32), (0, 0), 1.1) + .16 * cv2.resize(cv2.GaussianBlur(_g.random((96, 54)).astype(np.float32), (0, 0), 4) * 6, (W, H), interpolation=cv2.INTER_CUBIC); RUIDO = RUIDO.argsort(axis=None).argsort().reshape(H, W).astype(np.float32) / (W * H)


def santa(im, e, x, y, masc=None):
    """Imprime el grabado sobre el papel a escala e con la esquina en (x, y)."""
    a, f = (TINTA, 1) if e > .72 else (TINTA_M, .72)
    z = cv2.warpAffine(a, np.float32([[e / f, 0, x], [0, e / f, y]]), (W, H), flags=cv2.INTER_CUBIC if e > 1 else cv2.INTER_LINEAR)
    if masc is not None: z = z * masc[..., None]
    return Image.fromarray(np.clip(np.asarray(im, np.float32) * (1 - z), 0, 255).astype(np.uint8))


NIEVE = [(_g.random() * W, _g.random() * H, p, _g.random() * 6.3) for p in (.35, .6, 1.) for _ in range({.35: 60, .6: 30, 1.: 9}[p])]


def nieve(im, t, op=1.):
    L, G = np.zeros((H, W), np.float32), np.zeros((H, W), np.float32)
    for x, y, p, f in NIEVE:
        X, Y = (x + 26 * p * math.sin(t * .9 + f)) % W, (y + t * 210 * p) % (H + 60) - 30; R = {.35: 2.6, .6: 5, 1.: 15}[p]
        cv2.circle(G if p == 1 else L, (round(X * 16), round(Y * 16)), round(R * 16), {.35: .75, .6: .8, 1.: .4}[p], -1, cv2.LINE_AA, 4)
    L = np.maximum(cv2.GaussianBlur(L, (0, 0), 1.8), cv2.GaussianBlur(G, (0, 0), 9))[..., None] * op; a = np.asarray(im, np.float32); return Image.fromarray((a + (255 - a) * L).astype(np.uint8))


logo = Image.open('parte4/rec/logo_catalisis.png').convert('RGBA').resize((520, 520), Image.LANCZOS)


def cabeza(im):
    txt(im, 64, 230, 'catálisis', 38); d = ImageDraw.Draw(im); d.line((252 * Q, 198 * Q, 252 * Q, 236 * Q), fill=(200, 195, 186), width=2)
    d.text((270 * Q, 226 * Q), 'SCOUTING · EDICIÓN NAVIDAD', font=ImageFont.truetype(MONO, round(25 * Q)), fill=(100, 95, 87), anchor='ls')


MONO = subprocess.run(['fc-match', '-f', '%{file}', 'JetBrains Mono'], capture_output=True, text=True).stdout


POS = (.7015, 215, 650); CARD = (.5, 64 - 306, 534 - 116); VIAJE = 8.4, 1.05                 # portada, ficha, salto entre las dos


def mezcla(a, b, k, fx=822, fy=442):
    """Cámara entre dos encuadres: escala geométrica y la cara como ancla."""
    e = a[0] * (b[0] / a[0]) ** k; p = [(a[0] * q + a[i]) * (1 - k) + (b[0] * q + b[i]) * k for i, q in ((1, fx), (2, fy))]; return e, p[0] - e * fx, p[1] - e * fy


def uno(t, fondo=None):
    im = Image.new('RGB', (W, H), BG) if fondo is None else fondo; ida = io((t - VIAJE[0]) / VIAJE[1]); sal = 1 - cl((t - VIAJE[0] + .1) / .3)
    m = 2.25 - .2 * t; macro = (m, 540 - m * 822, 1000 - m * 442); e = mezcla(macro, POS, io((t - .7) / 1.5)); msk = None
    if 5.6 < t < 7.3: v = 1.31 * io((t - 5.6) / .9); msk = np.clip((RUIDO - v) / .3 + 1, 0, 1) if v < 1.309 else np.zeros((H, W), np.float32)
    if t >= 6.8:
        p = (t - 7.2) / .42; e = (POS[0], POS[1], POS[2] - 1750 * (1 - cl(p) ** 1.7) + (34 * math.sin((p - 1) * 3.4) * math.exp(-(p - 1) * 2.4) if p > 1 else 0)); msk = None
    if ida > 0:
        e = mezcla(POS, CARD, ida); k = ida; R = [a * (1 - k) + b * k for a, b in ((0, 64), (0, 534), (W, 274), (H, 744))]
        c = Image.new('L', (W * 2, H * 2), 0); ImageDraw.Draw(c).rounded_rectangle([v * 2 for v in R], 44 * k, fill=255); msk = np.asarray(c.resize((W, H), Image.BILINEAR), np.float32) / 255
    if t < 6.8 or t > 7.2: im = santa(im, *e, msk)
    if fondo is None:
        im = nieve(im, t); h = cl((t - 1.5) / .5)
        if h > 0: c = im.copy(); cabeza(c); im = Image.blend(im, c, h)
    if sal > 0 and fondo is None:
        up = -60 * (1 - sal) ** 2; C = lambda c: mz(BG, c, sal)
        for y, a, px, pe, c, t0 in ((372, 'Santa Claus,', 116, 'ExtraBold', INK, 1.15), (500, 'el refuerzo ideal', 116, 'ExtraBold', INK, 1.3), (586, 'para cualquier equipo de futbol', 42, 'Bold', SUB, 1.85)): txt(im, 58 if px > 99 else 64, y + up, a, px, pe, C(c), k=(t - t0) / .9)
        for i, (a, b, t0) in enumerate((('Llega', 'por arriba.', 4.35), ('Nadie', 'lo ve.', 5.5), ('Nunca', 'falla.', 7.35))):
            y = 800 + 150 * i + up; txt(im, 64, y, a, 50, c=C(INK), k=(t - t0) / .8); txt(im, 64, y + 58, b, 50, c=C(INK), k=(t - t0 - .08) / .8)
    return im


E = [('Entrega', 100, 'nunca falla', 90), ('Desmarque', 99, 'nadie lo ve llegar', 30), ('Dieta', 2, 'puras galletas', -30), ('Regularidad', 5, 'juega una noche', -90), ('Retorno', 60, 'por la chimenea', 210), ('Velocidad', 98, 'con nueve renos', 150)]
ORDEN = ['Entrega', 'Desmarque', 'Velocidad', 'Retorno', 'Dieta', 'Regularidad']; C1 = 8.85  # nombre, número y nota de cada dato, amarrados a la voz
T = {'Entrega': (11.0, 11.8, 12.1), 'Desmarque': (12.7, 13.25, 13.6), 'Velocidad': (14.5, 15.4, 16.45), 'Retorno': (17.2, 17.3, 17.45), 'Dieta': (17.95, 18.95, 19.85), 'Regularidad': (21.25, 22.4, 23.3)}; DIEZ, MALO = 25.75, 27.1


def dos(t, q_=1.):
    global Q; Q = q_
    im = Image.new('RGB', (round(W * Q), round(H * Q)), BG); cabeza(im)
    txt(im, 58, 362, 'El informe', 104, k=t / .8); txt(im, 58, 478, 'del Polo Norte', 104, k=(t - .12) / .8)
    for i, (a, b) in enumerate((('Club', 'Polo Norte'), ('Posición', 'Llega por arriba'), ('Partidos', 'Uno al año'), ('Contrato', 'Vence hoy'))):
        x, y, k = 304 + (i % 2) * 238, 578 + (i // 2) * 104, (t - .3 - .1 * i) / .7; txt(im, x, y, a, 25, 'Medium', SUB, k=k); txt(im, x, y + 40, b, 31, k=k)
    fin = DIEZ - C1; caja(im, 812, 534, 204, 210, AZUL, (227, 236, 251), 4, k=(t - .6) / .6); txt(im, 914, 588, 'Encaje', 28, 'Bold', a='ms', k=(t - .7) / .6)
    if t > fin: txt(im, 914, 698, str(round(10 * sale((t - fin) / .8))), 110, c=AZUL, a='ms')
    elif t > .8: txt(im, 914, 698, '?', 110, c=(170, 188, 220), a='ms', k=(t - .8) / .6)
    caja(im, 64, 776, 952, 594, (226, 221, 211), (253, 252, 248), 2, k=(t - .7) / .6)
    if t > 1:
        n = round(2 * Q); q = Image.new('RGB', (560 * n, 480 * n), (253, 252, 248)); cx, cy, R = 280, 240, 176
        P = lambda v, a: ((cx + R * v / 100 * math.cos(math.radians(a))) * n, (cy - R * v / 100 * math.sin(math.radians(a))) * n); d = ImageDraw.Draw(q)
        for r, c in ((100, (207, 200, 187)), (50, (214, 208, 197))): h = [P(r, a) for *_, a in E]; d.line(h + h[:2], fill=c, width=2 * n, joint='curve')
        for *_, a in E: d.line([P(0, 0), P(100, a)], fill=(227, 221, 209), width=round(1.5 * n))
        pts = [P(v * sale((t + C1 - T[nm][1]) / .9), a) for nm, v, _, a in E]
        if t + C1 > T['Entrega'][1]:
            o = Image.new('L', q.size, 0); ImageDraw.Draw(o).polygon(pts, fill=52); q.paste(AZUL, (0, 0), o); d.line(pts + pts[:2], fill=AZUL, width=4 * n, joint='curve')
            for a, b in pts: d.ellipse((a - 7 * n, b - 7 * n, a + 7 * n, b + 7 * n), fill=(255, 255, 255)); d.ellipse((a - 5.5 * n, b - 5.5 * n, a + 5.5 * n, b + 5.5 * n), fill=AZUL)
        q = q.resize((round(560 * Q), round(480 * Q)), Image.LANCZOS); k = sale((t - 1) / .6); im.paste(Image.blend(Image.new('RGB', q.size, (253, 252, 248)), q, k), (round(260 * Q), round(832 * Q)))
        for nm, v, no, a in E:
            t1, kn = T[nm][1] - C1, (t + C1 - T[nm][2]) / .7; k = (t + C1 - T[nm][0]) / .7; kv = (t - t1) / .5; c = AZUL if v > 50 else NAR; n_ = str(round(v * sale((t - t1) / .9)))
            x, y = 540 + R * math.cos(math.radians(a)), 1072 - R * math.sin(math.radians(a))
            if abs(a) == 90:
                y = y - 26 if a > 0 else y + 58; txt(im, 532, y, n_, 46, c=c, a='rs', k=kv); txt(im, 548, y - 2, nm, 30, 'Bold', k=k); txt(im, 548 + fu('Bold', 30).getlength(nm) + 14, y - 2, no, 25, 'Regular', SUB, k=kn)
            else:
                g = 1 if x > 540 else -1; h = 'ls' if g > 0 else 'rs'; x += 24 * g
                txt(im, x, y - 14, nm, 30, 'Bold', a=h, k=k); txt(im, x, y + 34, n_, 48, c=c, a=h, k=kv); txt(im, x, y + 68, no, 25, 'Regular', SUB, a=h, k=kn)
    t2 = MALO - C1; caja(im, 64, 1398, 952, 142, AZUL, (227, 236, 251), 4, k=(t - t2) / .6)
    txt(im, 94, 1456, 'Lo único malo:', 38, k=(t - t2 - .1) / .7); txt(im, 94 + fu('ExtraBold', 38).getlength('Lo único malo: '), 1456, 'ocupa plaza de extranjero.', 38, k=(t - t2 - 1.25) / .7)
    txt(im, 94, 1508, 'Pero esta noche no falla.', 34, 'Medium', SUB, k=(t - t2 - 1.7) / .6)
    Q = 1.
    return im


C2 = 30.1; VERDE = logo.getpixel((260, 24))[:3]


def informe(t):
    """El informe con cámara: se acerca al radar mientras se arma y se aleja para el 10."""
    u = t - C1; z = 1 + .06 * (io((u - .9) / 1.1) - io((t - 24.9) / 1.1)); z += .012 * cl(u / 21); im = dos(u, 1.25)
    cy = 960 + 125 * min(1, (z - 1) / .06); w, h = W * 1.25 / z, H * 1.25 / z; x0, y0 = 540 * 1.25 - w / 2, min(max(0, cy * 1.25 - h / 2), H * 1.25 - h)
    return im.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h)), (z / 1, x0 / 1.25, y0 / 1.25)


def cierre(t):
    im = nieve(Image.new('RGB', (W, H), VERDE), t + 3, .85 * cl(t / .8)); k = sale((t - .35) / .9); g = logo.copy(); g.putalpha(g.split()[3].point(lambda v: round(v * k))); im.paste(g, (280, round(520 + 30 * (1 - k))), g)
    CR = (244, 241, 236)
    txt(im, 540, 1190, '¡Feliz Navidad!', 108, c=CR, a='ms', k=(t - .55) / .9); txt(im, 540, 1286, '@catalisisft', 46, 'Bold', (134, 201, 132), 'ms', (t - .8) / .9); txt(im, 540, 1500, 'Ilustración: Thomas Nast', 24, 'Medium', (150, 165, 158), 'ms', (t - 1) / .9); return im


def cuadro(t):
    if t < C1: return uno(t)
    im, (z, x0, y0) = informe(t)
    if t < VIAJE[0] + VIAJE[1]: im = uno(t, im)
    else:                                                                            # la ficha ya quedó en su lugar y sigue a la cámara
        c = Image.new('L', (W, H), 0); q = [((v - o) * z) for v, o in zip((64, 534, 274, 744), (x0, y0) * 2)]
        n = Image.new('L', (W * 2, H * 2), 0); ImageDraw.Draw(n).rounded_rectangle([v * 2 for v in q], 44 * z, fill=255); c = np.asarray(n.resize((W, H), Image.BILINEAR), np.float32) / 255
        im = santa(im, .5 * z, (CARD[1] - x0) * z, (CARD[2] - y0) * z, c)
    if t >= C2:                                                                      # iris del verde del logo
        R = 1130 * io((t - C2) / .8); n = Image.new('L', (W, H), 0); cv = np.zeros((H, W), np.uint8); cv2.circle(cv, (540 * 16, 780 * 16), round(R * 16), 255, -1, cv2.LINE_AA, 4)
        if R > 0: im = Image.composite(cierre(t - C2), im, Image.fromarray(cv)) if R < 1125 else cierre(t - C2)
    return im


MOV = [(.7, 2.2, 6), (7.15, 7.7, 14), (8.4, 9.45, 6), (9.75, 10.85, 3), (24.9, 26, 3)]      # tramos con desenfoque de movimiento


def cuadro_b(t):
    n = next((n for a, b, n in MOV if a <= t <= b), 1)
    if n == 1: return cuadro(t).tobytes()
    return (sum(np.asarray(cuadro(t + (i / n - .5) * .55 / FPS), np.float32) for i in range(n)) / n + .5).astype(np.uint8).tobytes()


if __name__ == '__main__':
    A = sys.argv[1:]
    if A[0].endswith('.png'):
        ts = [float(x) for x in A[1:]]; n = 6; g = Image.new('RGB', (n * 405, math.ceil(len(ts) / n) * 720))
        for i, t in enumerate(ts): g.paste(Image.frombytes('RGB', (W, H), cuadro_b(t)).resize((400, 711), Image.LANCZOS), (i % n * 405, i // n * 720))
        g.save(A[0]); sys.exit()
    from multiprocessing import Pool
    o = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', 'navidad/voz/mezcla.wav', '-af', 'apad', '-t', str(FIN), '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', A[0]], stdin=subprocess.PIPE)
    with Pool(4) as p:
        for f in p.imap(cuadro_b, [i / FPS for i in range(round(FIN * FPS))], 8): o.stdin.write(f)
    o.stdin.close(); o.wait()
