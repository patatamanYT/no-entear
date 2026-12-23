"""Motor de los videos de las partes 1 a 3 (1080x1920). Cada animación se amarra a una frase del guion:
al cambiar los tiempos de las frases (tiempos_N.json, medidos en la voz grabada), todo el video se reacomoda."""
import os, sys, json, subprocess, functools, numpy as np, cv2
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
W, H, FPS = 1080, 1920, 30
rgb = lambda h: tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
FONDO, TINTA, SUB, TENUE = map(rgb, ('#f4f1ec', '#111318', '#55514a', '#8d877c'))
AZUL, NARANJA, VERDE, MORADO, GRIS, PISTA, BLANCO, ORO = map(rgb, ('#2f6fd0', '#e0603c', '#1f9d55', '#7c4ddb', '#b9b2a6', '#e3ded4', '#fdfcf8', '#f5a81c'))
X0, X1 = 100, 980                                     # márgenes que dejan libres los botones de Instagram y TikTok
lim = lambda u: min(1., max(0., u)); sale = lambda u: 1-(1-lim(u))**4; suave = lambda u: lim(u)**2*(3-2*lim(u))
def rebote(u): u = lim(u); return 1+2.2*(u-1)**3+1.2*(u-1)**2
@functools.lru_cache(None)
def fuente(p, px): return ImageFont.truetype(f'/usr/share/fonts/opentype/inter/{"InterDisplay" if px >= 50 else "Inter"}-{p}.otf', px)
@functools.lru_cache(4000)
def letrero(s, px, p):
    f = fuente(p, px); im = Image.new('L', (int(f.getlength(s))+12, int(px*1.42))); ImageDraw.Draw(im).text((6, int(px*1.06)), s, font=f, fill=255, anchor='ls'); return np.array(im).astype(np.float32)/255
def mezcla(c, m, x, y, col):
    """Pinta un color (o imagen) con la máscara m en la esquina (x, y)."""
    h, w = m.shape; x, y = int(round(x)), int(round(y)); a, b, d, e = max(0, x), max(0, y), min(W, x+w), min(H, y+h)
    if a >= d or b >= e: return
    q = m[b-y:e-y, a-x:d-x, None]; k = col[b-y:e-y, a-x:d-x] if isinstance(col, np.ndarray) else np.float32(col); z = c[b:e, a:d]; z += (k-z)*q
def ancho(s, px, p='ExtraBold'): return fuente(p, px).getlength(s)
def cabe(s, px, w, p='ExtraBold'):
    while ancho(s, px, p) > w: px -= 1
    return px
def txt(c, s, x, y, px, p='ExtraBold', col=TINTA, al='l', u=1., mx=None):
    """Texto con la línea base en y. Con u<1 sube desde una máscara."""
    if u <= 0: return
    if mx: px = cabe(s, px, mx, p)
    m = letrero(s, px, p); w = m.shape[1]-12; x -= 6+{'l': 0, 'c': w/2, 'r': w}[al]
    if u < 1: d = int(m.shape[0]*(1-sale(u))); q = np.zeros_like(m); q[d:] = m[:m.shape[0]-d] if d else m; m = q*min(1, u*4)
    mezcla(c, m, x, y-int(px*1.06), col)
def disco(w, h, r, fx=0., fy=0.):
    y, x = np.mgrid[:int(h+fy)+2, :int(w+fx)+2].astype(np.float32); qx = abs(x+.5-fx-w/2)-(w/2-r); qy = abs(y+.5-fy-h/2)-(h/2-r)
    return np.clip(.5-(np.hypot(np.maximum(qx, 0), np.maximum(qy, 0))+np.minimum(np.maximum(qx, qy), 0)-r), 0, 1)
def caja(c, x, y, w, h, r, col, a=1.):
    if w < 1 or h < 1 or a <= 0: return
    r = min(r, w/2, h/2); mezcla(c, disco(w, h, r, x-int(x), y-int(y))*a, int(x), int(y), col)
def tarjeta(c, x, y, w, h, u=1., borde=PISTA, r=26, relleno=BLANCO, lw=3):
    a = lim(u*3); y += 40*(1-sale(u)); caja(c, x, y, w, h, r, borde, a); caja(c, x+lw, y+lw, w-2*lw, h-2*lw, r-lw, relleno, a); return y
def barra(c, x, y, w, h, f, col, u=1., pista=PISTA):
    if u <= 0: return
    caja(c, x, y, w, h, h/2, pista, lim(u*4)); caja(c, x, y, max(h, w*f*sale(u)), h, h/2, col, lim(u*4))
@functools.lru_cache(None)
def img(p):
    for d in (AQUI+'/rec/', RAIZ+'/escudos/', RAIZ+'/fotos/', RAIZ+'/parte4/rec/'):
        for e in ('', '.png', '.jpg'):
            if os.path.isfile(d+p+e): return np.array(Image.open(d+p+e).convert('RGBA')).astype(np.float32)
    raise FileNotFoundError(p)
@functools.lru_cache(600)
def chico(p, h, recorta=True):
    im = Image.fromarray(img(p).astype(np.uint8)); im = im.crop(im.getchannel('A').getbbox()) if recorta else im
    a = np.array(im).astype(np.float32); a[..., :3] *= a[..., 3:]/255; k = h/a.shape[0]
    a = cv2.resize(a, (max(1, round(a.shape[1]*k)), h), interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC); m = np.clip(a[..., 3]/255, 0, 1); return np.clip(a[..., :3]/np.maximum(m, .004)[..., None], 0, 255), m
def pega(c, p, x, y, h, u=1., a=1.):
    """Escudo o recorte centrado en (x, y), con altura h y entrada con rebote."""
    if u <= 0: return
    q, m = chico(p, max(4, int(round(h*(rebote(u) if u < 1 else 1))))); mezcla(c, m*a*lim(u*4), x-m.shape[1]/2, y-m.shape[0]/2, q)
def foto(c, f, x, y, w, h, r=30, z=1., cx=.5, cy=.5, a=1., fondo=None):
    """Imagen (nombre o arreglo) que cubre el recuadro, con acercamiento z."""
    if a <= 0: return
    q = img(f) if isinstance(f, str) else f; k = max(w/q.shape[1], h/q.shape[0])*z; i, j = int(w), int(h)
    M = np.float32([[k, 0, -(q.shape[1]*k-i)*cx], [0, k, -(q.shape[0]*k-j)*cy]]); o = cv2.warpAffine(q, M, (i, j), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    o = np.clip(o, 0, 255)
    if o.shape[2] == 4: b = o[..., 3:]/255; o = o[..., :3]*b+np.float32(fondo or FONDO)*(1-b)
    mezcla(c, disco(w, h, r)[:j, :i]*a, x, y, o.astype(np.float32))
def cara(c, p, x, y, l, u=1., fondo=(20, 74, 126), r=None):
    """Retrato sobre un recuadro de color."""
    if u <= 0: return
    k = l*(rebote(u) if u < 1 else 1); foto(c, p, x+(l-k)/2, y+(l-k)/2, k, k, r or l*.16, a=lim(u*4), fondo=fondo)
_v = {}
def clip(n, t):
    """Cuadro del clip n en el segundo t."""
    if n not in _v: _v[n] = [cv2.VideoCapture(f'{RAIZ}/videos/{n}.mp4'), -9, None]
    v = _v[n]; fps = v[0].get(cv2.CAP_PROP_FPS); k = int(t*fps)
    if k != v[1]:
        if not 0 < k-v[1] < 8: v[0].set(cv2.CAP_PROP_POS_FRAMES, k); v[1] = k-1
        while v[1] < k:
            ok, q = v[0].read(); v[1] += 1
            if ok: v[2] = q[..., ::-1].astype(np.float32)
    return v[2]
@functools.lru_cache(None)
def placa(s):
    px = cabe(s, 44, 890, 'SemiBold'); assert px >= 37, s; return s, px, ancho(s, px, 'SemiBold')+52
class Video:
    def __init__(self, n, etiqueta, guion, escenas, credito):
        """guion: párrafos con frases (clave, subtítulo, lo que se oye si es distinto). escenas: una función por párrafo."""
        self.n, self.etiqueta, self.escenas, self.credito = n, etiqueta, escenas, credito
        self.T, self.sub, self.corte, t = {}, [], [], .45
        real = json.load(open(f'{AQUI}/tiempos_{n}.json')) if os.path.isfile(f'{AQUI}/tiempos_{n}.json') else {}
        for par in guion:
            self.corte.append(t)
            for q in par:
                k, s, v = (*q, q[1])[:3]; d = len(v)/15.2+.16; a, b = real.get(k, (t, t+d)); self.T[k] = a; self.sub.append((a, b, s)); t = b+.04
            t += .5
        self.voz = t-.5; self.fin = t+({2: 2.3}.get(n, 1.7) if real else 1.1); self.corte = [0]+[min(self.T[par[0][0]] for par in guion[i:i+1])-.42 for i in range(1, len(guion))]+[1e9]
    def cuadro(self, t):
        i = max(k for k in range(len(self.escenas)) if t >= self.corte[k]); D = .5; L = []
        def hoja(j): c = np.empty((H, W, 3), np.float32); c[:] = FONDO; self.escenas[j](c, t, self.T.__getitem__); return c
        e = suave((t-self.corte[i])/D) if i else 1
        if e < 1:                                      # la escena nueva empuja a la anterior hacia arriba
            d = int(H*e); A, B = hoja(i-1), hoja(i); c = np.concatenate([A[d:], B[:d]]); v = int(H/D/FPS*6*lim((t-self.corte[i])/D)*(1-lim((t-self.corte[i])/D))*.45)
            if v > 2: c = cv2.blur(c, (1, v))
        else: c = hoja(i)
        txt(c, 'catálisis', X0, 208, 40, 'ExtraBold', TINTA); q = X0+ancho('catálisis', 40)+22; caja(c, q, 176, 3, 36, 1, GRIS); txt(c, self.etiqueta, q+24, 206, 27, 'SemiBold', SUB)
        for k, (a, b, s) in enumerate(self.sub):
            f = min(b+.35, self.sub[k+1][0]-.06 if k+1 < len(self.sub) else 1e9)
            if a-.06 <= t < f: z = min(1, (t-a+.06)/.1+.2, (f-t)/.08+.2); s, px, w = placa(s); caja(c, 540-w/2, 1424, w, 74, 20, TINTA, .9*z); txt(c, s, 540, 1476, px, 'SemiBold', BLANCO, 'c')
        if i or e < 1 or self.n != 1: txt(c, self.credito.get(i, self.credito[-1]), 540, 1546, 24, 'Medium', TENUE, 'c', mx=900)
        return np.clip(c, 0, 255).astype(np.uint8)
def _cuadro(t): return _VID.cuadro(t)
def correr(v):
    """muestra salida.png [n] | hoja t1 t2.. salida.png | salida.mp4 (TIKTOK=1 cambia el cierre)"""
    global _VID; _VID = v; cv2.setNumThreads(1); a = sys.argv[1:]
    if a[0] in ('muestra', 'hoja'):
        ts = [float(x) for x in a[1:-1]] if a[0] == 'hoja' else np.linspace(.9, v.voz-.1, int(a[2]) if len(a) > 2 else 24); out = a[-1] if a[0] == 'hoja' else a[1]
        with Pool(4) as p: q = p.map(_cuadro, list(ts), 2)
        n = min(8, len(q)); z = 1 if len(q) == 1 else .5 if len(q) <= 5 else .27; w, h = int(W*z), int(H*z); g = Image.new('RGB', (n*w, h*((len(q)-1)//n+1)))
        for i, x in enumerate(q): g.paste(Image.fromarray(x).resize((w, h), Image.LANCZOS), (i%n*w, i//n*h))
        g.save(out); print('dura', round(v.fin, 1), 'cortes', [round(x, 1) for x in v.corte[:-1]]); return
    out = os.path.abspath(a[0]); os.chdir(RAIZ+'/parte4'); sys.path.insert(0, '.'); import cierre as K
    K.FIN = v.fin+(K.FIN-K.INI); K.INI = v.fin; import wave; mudo, aud = out+'.0.wav', out+'.1.wav'; voz = f'{AQUI}/rec/voz_{v.n}.flac'
    for f, d in ((mudo, np.zeros(4800, np.int16)), (aud, None)):
        w = wave.open(f, 'wb'); w.setparams((1, 2, 48000, 0, 'NONE', '')); w.writeframes((d if d is not None else (K.sonido(voz if os.path.isfile(voz) else mudo)*32767).astype(np.int16)).tobytes()); w.close()
    b = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',aud,'-map','0:v','-map','1:a','-c:v','libx264','-preset','fast','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t',str(K.FIN),'-movflags','+faststart',out], stdin=subprocess.PIPE)
    n = round(v.fin*FPS)
    with Pool(4) as p:
        for q in p.imap(_cuadro, [k/FPS for k in range(n)], 24): b.stdin.write(q.tobytes())
    global _G; _G = (q, K)
    with Pool(4) as p:
        for q in p.imap(_fin, [k/FPS for k in range(n, round(K.FIN*FPS))], 8): b.stdin.write(q.tobytes())
    b.stdin.close(); b.wait(); os.remove(mudo); os.remove(aud); print(out, round(K.FIN, 1), 's')
def _fin(t): return _G[1].cierre(_G[0], t)
