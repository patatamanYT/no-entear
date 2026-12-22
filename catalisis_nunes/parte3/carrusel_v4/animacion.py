"""Anima los cuatro videos de la parte 3 a partir de las láminas de laminas.py.
   CAPAS=<capas> python parte3/carrusel_v4/laminas.py <originales>
   python parte3/carrusel_v4/animacion.py <originales> <capas> 01|04|05|07
Reglas: entradas con frenado (expo), salidas cortas, cascada de 60-100 ms, obturador de 180° (4 submuestras),
y objetos que permanecen (foto, nombre, caja de conclusión) en lugar de fundir dos láminas completas."""
import os
import subprocess
import sys
import numpy as np
from PIL import Image, ImageDraw

ORI, CAP, N = sys.argv[1:4]
OUT = os.path.dirname(os.path.abspath(__file__))
SALE_COMO = {'01': '01', '04': '04', '05': '06', '07': '08'}      # número del original -> número en el carrusel
FPS, SUB = 30, 5
BG = np.array([244, 241, 236], np.float32)
PANEL = np.array([252, 251, 248], np.float32)


def lee(n):
    return np.asarray(Image.open(f'{CAP}/{n}.png').convert('RGB'), np.float32)


# ── curvas ──
def pr(t, t0, d): return min(max((t - t0) / d, 0.), 1.)
def expo(p): return 1. if p >= 1 else 1 - 2 ** (-10 * p)
def inout(p): return 4 * p ** 3 if p < .5 else 1 - (-2 * p + 2) ** 3 / 2
def entra(p): return p ** 2.4


def corre(a, dx, dy, fondo):
    """Desplaza con subpixel y rellena con `fondo`."""
    h, w = a.shape[:2]
    im = Image.fromarray(np.clip(a + .5, 0, 255).astype(np.uint8))
    c = tuple(int(round(v)) for v in fondo)
    return np.asarray(im.transform((w, h), Image.AFFINE, (1, 0, -dx, 0, 1, -dy), Image.BILINEAR, fillcolor=c), np.float32)


def redondeada(w, h, x0, y0, x1, y1, r):
    k = 4
    m = Image.new('L', (w * k, h * k))
    if x1 - x0 > .5:
        ImageDraw.Draw(m).rounded_rectangle((x0 * k, y0 * k, x1 * k - 1, y1 * k - 1), min(r, (x1 - x0) / 2) * k, fill=255)
    return np.asarray(m.resize((w, h), Image.BOX), np.float32)[..., None] / 255


def fondo_de(a):
    return a[2, 2].copy()


# ── capas (x, y, w, h en la lámina) ──
def sube(cv, src, r, t, t0, d=.75, fondo=BG):
    """Texto que sube desde una máscara."""
    x, y, w, h = r
    p = expo(pr(t, t0, d))
    if p <= 0:
        cv[y:y + h, x:x + w] = fondo
    else:
        a = src[y:y + h, x:x + w]
        cv[y:y + h, x:x + w] = a if p >= .9995 else corre(a, 0, (1 - p) * h * 1.02, fondo)


def tarjeta(cv, src, r, t, t0, hijos=(), d=.7, alza=34):
    """Tarjeta que aparece y sube; adentro, sus textos salen de su propia máscara."""
    x, y, w, h = r
    q = pr(t, t0, d)
    if q <= 0:
        return
    a = src[y:y + h, x:x + w].copy()
    for f in hijos:
        f(a, x, y)
    p, al = expo(q), min(q * 2.6, 1)
    dy = (1 - p) * alza
    zona = slice(y, min(y + h + alza, 1350)), slice(x, x + w)
    base = cv[zona]
    lienzo = np.empty_like(base)
    lienzo[:] = BG
    lienzo[:h] = a
    if dy > .02:
        lienzo = corre(lienzo, 0, dy, BG)
    cv[zona] = base * (1 - al) + lienzo * al


def hijo(src, r, t, t0, fondo=PANEL, d=.65):
    x, y, w, h = r

    def f(a, ox, oy):
        p = expo(pr(t, t0, d))
        s = src[y:y + h, x:x + w]
        a[y - oy:y - oy + h, x - ox:x - ox + w] = fondo if p <= 0 else (s if p >= .9995 else corre(s, 0, (1 - p) * h * 1.02, fondo))
    return f


def bloque(r, t, t0, fondo=PANEL, d=.5):
    """Bloque que crece desde abajo."""
    x, y, w, h = r

    def f(a, ox, oy):
        s = a[y - oy:y - oy + h, x - ox:x - ox + w].copy()
        p = expo(pr(t, t0, d))
        z = a[y - oy:y - oy + h, x - ox:x - ox + w]
        z[:] = fondo if p <= 0 else (s if p >= .9995 else corre(s, 0, (1 - p) * h, fondo))
    return f


def sale(cv, src, r, t, t0, d=.24):
    x, y, w, h = r
    p = pr(t, t0, d)
    if p >= 1:
        return
    a = src[y:y + h, x:x + w]
    cv[y:y + h, x:x + w] = a if p <= 0 else BG * p + corre(a, 0, -16 * entra(p), BG) * (1 - p)


CAJA = (60, 1088, 960, 164)


def caja(cv, A, B, t, t0):
    """La caja de conclusión se queda; solo cambian sus renglones (y su color)."""
    x, y, w, h = CAJA
    ren = [(1108, 40), (1152, 34), (1187, 36)]
    fa, fb = A[1200, 1000], B[1200, 1000]
    k = inout(pr(t, t0, .5))
    ba, bb = A[y:y + h, x:x + w].copy(), B[y:y + h, x:x + w].copy()
    for yy, hh in ren:
        ba[yy - y:yy - y + hh, 24:-24] = fa
        bb[yy - y:yy - y + hh, 24:-24] = fb
    z = ba * (1 - k) + bb * k
    fz = fa * (1 - k) + fb * k
    for i, (yy, hh) in enumerate(ren):
        ps, pe = pr(t, t0 + i * .05, .26), expo(pr(t, t0 + .22 + i * .08, .7))
        s = slice(yy - y, yy - y + hh), slice(24, w - 24)
        if ps < 1:
            r = A[yy:yy + hh, x + 24:x + w - 24] - fa
            z[s] = fz + (r if ps <= 0 else corre2(r, -entra(ps) * hh * 1.05))
        elif pe > 0:
            r = B[yy:yy + hh, x + 24:x + w - 24] - fb
            z[s] = fz + (r if pe >= .9995 else corre2(r, (1 - pe) * hh * 1.05))
    cv[y:y + h, x:x + w] = z


def corre2(r, dy):
    """Desplazamiento vertical subpixel de una diferencia (puede ser negativa)."""
    h = r.shape[0]
    yy = np.arange(h) - dy
    y0 = np.floor(yy).astype(int)
    f = (yy - y0)[:, None, None]
    g = np.concatenate([r, np.zeros((1,) + r.shape[1:], r.dtype)])
    ix = lambda v: np.where((v >= 0) & (v < h), v, h)
    return g[ix(y0)] * (1 - f) + g[ix(y0 + 1)] * f


def mide(im, r):
    """Caja ajustada (con 2 px de aire) de lo que está dibujado dentro de r."""
    x, y, w, h = r
    ys, xs = np.where(np.abs(im[y:y + h, x:x + w] - im[y, x]).max(2) > 12)
    return x + xs.min() - 2, y + ys.min() - 2, xs.max() - xs.min() + 5, ys.max() - ys.min() + 5


def acerca(a, z):
    if z <= 1.0005:
        return a
    h, w = a.shape[:2]
    cw, ch = w / z, h / z
    x, y = (w - cw) / 2, (h - ch) / 2
    return np.asarray(Image.fromarray(a.astype(np.uint8)).resize((w, h), Image.BICUBIC, box=(x, y, x + cw, y + ch)), np.float32)


def clip(cv, cuadros, r, t, t0, d=.8):
    """Clip a velocidad original. Sale con una cortina hacia la derecha; la jugada no se encoge."""
    x, y, w, h = r
    p = inout(pr(t, t0, d))
    if p >= 1:
        return
    f = cuadros[min(int(t * FPS + 1e-6), len(cuadros) - 1)].astype(np.float32)
    f = acerca(f, 1 + .045 * (1 - expo(pr(t, 0, 1.6))))
    if p > 0:
        f = np.roll(f, int(round(p * w * .14)), 1)
    m = redondeada(w, h, p * w, 0, w, h, 22) if p > 0 else MASC
    cv[y:y + h, x:x + w] = cv[y:y + h, x:x + w] * (1 - m) + f * m


def trae(n, caja_, fin):
    x, y, w, h = caja_
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{ORI}/{n}.mp4', '-frames:v', str(fin), '-vf', f'crop={w}:{h}:{x}:{y}',
                        '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.uint8).reshape(-1, h, w, 3)


def graba(n, dibuja, total, activos, rapidos, audio=False):
    """`activos`: tramos (ini, fin) con animación gráfica; solo ahí se submuestrea para el desenfoque."""
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1350', '-r', str(FPS), '-i', '-']
    if audio:
        cmd += ['-i', f'{ORI}/{n}.mp4', '-map', '0:v', '-map', '1:a', '-c:a', 'copy']
    cmd += ['-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-crf', '15', '-preset', 'medium', '-threads', '2',
            '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', f'{OUT}/{SALE_COMO[n]}.mp4']
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    quieto = None
    for i in range(round(total * FPS)):
        t = i / FPS
        mueve = any(a <= t <= b for a, b in activos)
        if mueve:
            n_ = 14 if any(a <= t <= b for a, b in rapidos) else SUB      # más submuestras donde algo cruza la lámina
            im = sum(dibuja(t + k * .5 / FPS / n_) for k in range(n_)) / n_
            quieto = None
        elif t > activos[-1][1] and quieto is not None:
            im = quieto
        else:
            im = dibuja(t)
            quieto = im if t > activos[-1][1] else None
        ff.stdin.write(np.clip(im + .5, 0, 255).astype(np.uint8).tobytes())
    ff.stdin.close()
    assert ff.wait() == 0
    print('ok', n, total)


def cabecera(A):
    cv = np.empty((1350, 1080, 3), np.float32)
    cv[:] = BG
    cv[:304] = A[:304]
    for s in (np.s_[304:, :12], np.s_[304:, -12:], np.s_[1338:, :]):   # marco fino de la lámina
        cv[s] = A[s]
    return cv


def notas(cv, A, B, t, t0):
    r = (60, 1270, 960, 64)
    if t < t0 + .24:
        sale(cv, A, r, t, t0)
    else:
        x, y, w, h = r
        p = pr(t, t0 + .24, .4)
        cv[y:y + h, x:x + w] = BG * (1 - p) + B[y:y + h, x:x + w] * p


def titular(cv, B, t, t0):
    for i, r in enumerate(((56, 322, 968, 89), (56, 411, 968, 86), (60, 512, 960, 38), (60, 550, 960, 40))):
        sube(cv, B, r, t, t0 + (0, .09, .2, .27)[i], .85 if i < 2 else .7)


if N == '01':
    A = lee('01_a')
    r = (64, 316, 952, 688)
    q = trae('01', (64, 366, 952, 688), 264)
    foto = q[0]
    MASC = redondeada(952, 688, 0, 0, 952, 688, 22)
    base = A.copy()
    fl = (970, 1180, 50, 40)                                     # flecha de «Desliza»
    base[fl[1]:fl[1] + fl[3], fl[0]:fl[0] + fl[2]] = BG
    I0, I1, D = 25 / 30, 232 / 30, .75                            # tramo limpio del video, sin los fundidos viejos

    def dibuja(t):
        cv = base.copy()
        x, y, w, h = r
        if t < I0 + D:
            a, b, p = acerca(foto, 1 + .035 * inout(pr(t, 0, I0 + D))), q[min(max(int(t * FPS + 1e-6), 25), 245)], inout(pr(t, I0, D))
        elif t < I1:
            a, b, p = q[int(t * FPS + 1e-6)], None, 0
        else:
            a, b, p = q[min(int(t * FPS + 1e-6), 245)], acerca(foto, 1 + .035 * (1 - expo(pr(t, I1, 1.05)))), inout(pr(t, I1, D))
        f = np.asarray(a, np.float32)
        if p > 0:                                                 # la toma nueva entra por la derecha y empuja despacio a la anterior
            c = p * w
            k = int(round(c))
            f = np.roll(f, -int(round(c * .3)), 1).copy()
            if k:
                nb = np.roll(np.asarray(b, np.float32), int(round((1 - p) * w * .3)), 1)
                f[:, w - k:] = nb[:, w - k:]
        cv[y:y + h, x:x + w] = cv[y:y + h, x:x + w] * (1 - MASC) + f * MASC
        g = sum(np.sin(np.pi * pr(t, s, .9)) ** 2 for s in (1.9, 4.6, 7.0)) * 11
        fx, fy, fw, fh = fl
        cv[fy:fy + fh, fx:fx + fw] = corre(A[fy:fy + fh, fx:fx + fw], g - 0, 0, BG) if g > .02 else A[fy:fy + fh, fx:fx + fw]
        return cv
    graba('01', dibuja, 8.8, [(I0, I0 + D), (I1, I1 + D), (1.9, 2.8), (4.6, 5.5), (7.0, 7.9)], [(I0, I0 + D), (I1, I1 + D)], audio=True)

else:
    A, B = lee(f'{N}_a'), lee(f'{N}_b')
    hw, hh, fin = {'04': (576, 720, 177), '05': (952, 618, 303), '07': (952, 536, 231)}[N]
    q = trae(N, (64, 380, hw, hh), fin)
    MASC = redondeada(hw, hh, 0, 0, hw, hh, 22)
    T0 = fin / FPS - .75
    CREDITO = {'04': (60, 1052, 960, 30), '05': (60, 954, 960, 30), '07': (60, 870, 960, 30)}[N]
    TRIO = [(int(64 + i * (920 / 3 + 16)), y, 308, 160) for i in range(3) for y in ({'04': 639, '07': 917}.get(N, 0),)]

    def tarjeta_morf(cv, i, t, t0):
        """La tarjeta de la columna viaja y se acomoda en la fila."""
        a, b = (664, 320 + 246 * i, 352, 228), (64 + i * (920 / 3 + 16), 640, 920 / 3, 158)
        p = inout(pr(t, t0, .95))
        if p <= 0 or p >= 1:
            s = A if p <= 0 else B
            x, y, w, h = (a[0] - 2, a[1] - 2, a[2] + 4, a[3] + 4) if p <= 0 else (int(b[0]) - 2, 638, 312, 162)
            m = redondeada(w, h, 1, 1, w - 1, h - 1, 16)
            cv[y:y + h, x:x + w] = cv[y:y + h, x:x + w] * (1 - m) + s[y:y + h, x:x + w] * m
            return
        x, y, w, h = (u + (v - u) * p for u, v in zip(a, b))
        ix, iy, iw, ih = int(x) - 3, int(y) - 3, int(w) + 8, int(h) + 8
        mo = redondeada(iw, ih, x - ix, y - iy, x - ix + w, y - iy + h, 15)
        mi = redondeada(iw, ih, x - ix + 2, y - iy + 2, x - ix + w - 2, y - iy + h - 2, 13)
        z = cv[iy:iy + ih, ix:ix + iw]
        z[:] = z * (1 - mo) + np.array([232, 227, 218]) * mo
        z[:] = z * (1 - mi) + PANEL * mi

        def pega(src, rec, cx, cy, esc, al):
            rx, ry, rw, rh = rec
            s = Image.fromarray(src[ry:ry + rh, rx:rx + rw].astype(np.uint8))
            W_, H_ = max(int(rw * esc), 1), max(int(rh * esc), 1)
            px, py = int(np.floor(cx - W_ / 2)), int(np.floor(cy - H_ / 2))
            fx, fy = cx - W_ / 2 - px, cy - H_ / 2 - py
            d = 255 - np.asarray(s.resize((W_, H_), Image.LANCZOS), np.float32)
            d = np.pad(np.maximum(d - (255 - PANEL), 0), ((0, 1), (0, 1), (0, 0)))
            d = d * (1 - fx) * (1 - fy) + np.roll(d, 1, 1) * fx * (1 - fy) + np.roll(d, 1, 0) * (1 - fx) * fy + np.roll(np.roll(d, 1, 0), 1, 1) * fx * fy
            cv[py:py + H_ + 1, px:px + W_ + 1] = np.maximum(cv[py:py + H_ + 1, px:px + W_ + 1] - d * al, 0)
        na, nb = mide(A, (684, a[1] + 30, 316, 86)), mide(B, (int(b[0]) + 16, 650, 274, 72))
        ca, cb = [(r[0] + r[2] / 2, r[1] + r[3] / 2) for r in (na, nb)]
        pega(A, na, ca[0] + (cb[0] - ca[0]) * p, ca[1] + (cb[1] - ca[1]) * p, 1 + (nb[3] / na[3] - 1) * p, 1)
        sa, sb = max(1 - p * 3, 0), max((p - .66) * 3, 0)
        if sa:
            pega(A, (690, a[1] + 126, 300, 80), x + 26 + 150, y + 166, 1, sa)
        if sb:
            pega(B, (int(b[0]) + 14, 726, 280, 66), x + w / 2, y + 119, 1, sb)

    def dibuja(t):
        cv = cabecera(A)
        s = t - T0
        titular(cv, B, s, .68 if N == '04' else .28)
        if N == '04':
            if s > 0:
                tarjeta(cv, B, (62, 824, 956, 204), s, .85, [hijo(B, (90, 852, 880, 46), s, 1.0), hijo(B, (90, 906, 880, 40), s, 1.08), hijo(B, (90, 948, 880, 40), s, 1.14)])
        if N == '05':
            for i, y in enumerate((640, 800)):
                tarjeta(cv, B, (62, y - 2, 956, 144), s, .55 + .32 * i, [hijo(B, (90, y + 36, 210, 68), s, .68 + .32 * i), hijo(B, (326, y + 48, 640, 48), s, .76 + .32 * i)])
            sube(cv, B, (60, 984, 960, 36), s, 1.45, .7)
        if N == '07':
            hijos = [hijo(B, (90, 664, 860, 48), s, .68), hijo(B, (90, 714, 880, 36), s, .76), hijo(B, (90, 940, 880, 38), s, 1.85)]
            hijos += [bloque((int(92 + k * 59.6), 778, 56, 114), s, .85 + .05 * k) for k in range(15)]
            tarjeta(cv, B, (62, 638, 956, 384), s, .55, hijos)
        sale(cv, A, CREDITO, s, 0)
        if N == '05':
            if s <= 0:
                sube(cv, A, (60, 1008, 960, 62), t, .25)
            else:
                sale(cv, A, (60, 1008, 960, 62), s, .04)
        if N == '07' and s < .5:
            for i, r in enumerate(TRIO):
                if s <= 0:
                    x, y, w, h = r
                    tarjeta(cv, A, r, 9, 0, [hijo(A, (x + 20, y + 26, w - 40, 58), t, .06 + .1 * i), hijo(A, (x + 20, y + 90, w - 40, 34), t, .25 + .1 * i)])
                else:
                    sale(cv, A, r, s, .04 * i)
        clip(cv, q, (64, 320, hw, hh), t, T0)
        if N == '04':
            for i in range(3):
                if t < 1.4:
                    y = 320 + 246 * i
                    tarjeta(cv, A, (662, y - 2, 356, 232), 9, 0, [hijo(A, (690, y + 40, 290, 76), t, .06 + .1 * i), hijo(A, (690, y + 126, 290, 80), t, .25 + .1 * i)])
                else:
                    tarjeta_morf(cv, i, s, .1 + .07 * i)
        caja(cv, A, B, s, .55)
        notas(cv, A, B, s, .3)
        return cv
    graba(N, dibuja, T0 + 2.6 + 5.4, [(0, 1.3), (T0 - .04, T0 + 2.6)], [(T0 - .04, T0 + (1.15 if N == '04' else .8))])
