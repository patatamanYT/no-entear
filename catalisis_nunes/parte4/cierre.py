"""Cierre animado con el logo de catálisis: balonazo a la cámara, el gato cae de golpe y se arma el logo.
Uso: python3 cierre.py muestra salida.png | python3 cierre.py entrada.mp4 voz.wav salida.mp4"""
import sys, subprocess, cv2, numpy as np
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont
W, H, FPS, INI, FIN = 1080, 1920, 30, 62.2, 67.2       # el cierre entra cuando la voz ya terminó (61.7 s)
BG, CREMA, VERDE = np.float32((0,30,24)), np.float32((248,243,232)), np.float32((92,206,110))
CX, CY, S = 540, 850, 770; GOLPE = 1.3                 # centro del logo, tamaño y momento del impacto
lim = lambda u: min(1, max(0, u)); sale = lambda u: 1-(1-lim(u))**4; entra = lambda u: lim(u)**3
# ── piezas del logo
_a = cv2.resize(np.array(Image.open('rec/logo_catalisis.png')).astype(np.float32), (1504, 1504)); N = 1504
_al = np.clip((_a[..., :3].max(2)*(_a[..., 3]/255)-75)/130, 0, 1)
_n, _lab, _st, _ = cv2.connectedComponentsWithStats((_al > .5).astype(np.uint8), connectivity=8)
yy, xx = np.mgrid[:N, :N].astype(np.float32)
def pieza(x, y):                                       # la pieza cuyo recuadro empieza en (x, y)
    k = min(range(1, _n), key=lambda q: abs(_st[q][0]-x)+abs(_st[q][1]-y)+(999 if _st[q][4] < 60 else 0))
    return _al*cv2.dilate((_lab == k).astype(np.uint8), np.ones((7, 7)))
ARO, GATO, OREJA, LOMO, RAYA = pieza(7,7), pieza(425,170), pieza(941,270), pieza(306,628), pieza(589,1229)
CABEZA, LINEAS = GATO*(yy <= 700), np.maximum(LOMO, GATO*(yy > 700))
JUGADA = [(pieza(*p), c, t) for p, c, t in (((501,772),(525,795),1.5), ((768,722),(785,740),1.58), ((592,826),(600,840),1.66), ((609,788),(620,801),1.71), ((632,753),(643,767),1.76), ((661,722),(674,734),1.81), ((694,675),(722,700),1.86))]
LETRAS = [[pieza(*p), None, 1.42+.05*k] for k, p in enumerate(((244,1032),(385,1035),(525,1035),(630,1035),(798,1035),(912,1035),(964,1033),(1095,1036),(1149,1033)))]; LETRAS[3][0] = np.maximum(LETRAS[3][0], pieza(693,996))
for q in LETRAS: q[1] = (float(xx[q[0] > .5].mean()), 1105)
_ang = np.mod(np.arctan2(xx-N/2, N/2-yy), 2*np.pi)
_h, _hl = cv2.connectedComponents((_al[396:486, 885:1016] < .5).astype(np.uint8)); _OJO = cv2.dilate((_hl == _hl[49, 75]).astype(np.uint8), np.ones((7, 7)))
OJO = np.zeros((N, N), np.float32); OJO[396:486, 885:1016] = (1-_al[396:486, 885:1016])*_OJO
def parpado(h):
    m = CABEZA.copy(); c = m[396:486, 885:1016]; M = np.float32([[1,0,0],[0,h,74*(1-h)]])
    m[396:486, 885:1016] = np.clip(np.where(_OJO > 0, 1, c)-cv2.warpAffine((1-c)*_OJO, M, (131, 90)), 0, 1); return m
def pon(m, t, c=(N/2, N/2), z=1, g=0):                 # lleva una pieza a la pantalla: zoom y giro propios + empuje y sacudida de cámara
    k = S/N*(1+.035*lim((t-GOLPE)/3.7)); q = max(0, t-GOLPE); a = 17*np.exp(-7.5*q) if t >= GOLPE else 0
    M = np.vstack([cv2.getRotationMatrix2D(c, g, max(z, .01)), [0,0,1]]); B = np.array([[k,0,CX-k*N/2+a*np.sin(q*71)],[0,k,CY-k*N/2+a*np.cos(q*57)]])
    s = k*max(z, .01)
    if s < .8: m = cv2.GaussianBlur(m, (0, 0), min(4, .32/s))      # evita dientes al reducir
    return cv2.warpAffine(m, (B@M).astype(np.float32), (W, H), flags=cv2.INTER_LINEAR)
def rebote(u):
    u = lim(u); return 0 if u == 0 else 1+2.7*(u-1)**3+1.7*(u-1)**2
def trazos(t):
    """Cobertura crema, cobertura verde y brillo del ojo en el instante t."""
    A = np.zeros((H, W), np.float32); mas = lambda m: np.maximum(A, m, out=A)
    u = sale((t-.62)/.75)
    if u > 0: mas(pon(ARO*(np.clip((u*6.35-_ang)/.05, 0, 1) if u < .995 else 1), t))
    u = sale((t-.72)/.6)
    if u > 0: mas(pon(LINEAS*np.clip((270+u*860-xx)/26+.5, 0, 1), t))
    u = lim((t-1.06)/(GOLPE-1.06))
    if u > 0:                                          # la cabeza cae hacia la pantalla y pega en GOLPE
        z = 1+1.5*(1-u**2.2); h = 1
        for q in (3.35, 3.7): h = min(h, max(.17, abs(t-q)/.09))
        g = -13*np.sin((t-3.95)/.45*2*np.pi)*(1-(t-3.95)/.45) if 3.95 < t < 4.4 else 0
        mas(pon(parpado(h) if h < .99 else CABEZA, t, (780, 640), z)*min(1, u*1.6)); mas(pon(OREJA, t, (780, 640) if z > 1 else (975, 345), z, g)*min(1, u*1.6))
    for m, c, t0 in JUGADA:
        z = rebote((t-t0)/.3)
        if z > 0: mas(pon(m, t, c, z))
    for m, c, t0 in LETRAS:
        u = lim((t-t0)/.17)
        if u > 0: mas(pon(m, t, c, 1+2.2*(1-u**2))*u)
    G = np.zeros((H, W), np.float32); u = sale((t-1.98)/.4)
    if u > 0: G = pon(RAYA*np.clip((u*175-abs(xx-755))/4+.5, 0, 1), t)
    v = np.exp(-((t-2.62)/.2)**2) if t < 2.62 else np.exp(-((t-2.62)/.38)**2)
    return A, G, (pon(OJO, t), v) if v > .02 else (None, 0)
# ── fondo: luces de estadio detrás del logo
_y, _x = np.mgrid[:H//4, :W//4].astype(np.float32); _x = _x*4-CX; _y = _y*4-CY; _r = np.hypot(_x, _y); _t = np.arctan2(_y, _x)
def luces(t):
    v = sale((t-GOLPE)/.5)
    if v <= 0: return 0
    r = (.5+.5*np.sin(_t*9+t*.55))**3+.7*(.5+.5*np.sin(_t*14-t*.4))**4
    return cv2.resize((r*np.exp(-_r/560)*.30+np.exp(-(_r/520)**2)*.12)*v*(1+1.1*np.exp(-(t-GOLPE)*4)), (W, H))
rng = np.random.RandomState(7); NC = 130; _an = rng.uniform(0, 2*np.pi, NC); _ve = rng.uniform(500, 2500, NC); _vi = rng.uniform(.45, 1.25, NC); _gr = rng.randint(3, 8, NC); _co = rng.uniform(0, 1, NC) < .45
def chispas(C, t):
    q = t-GOLPE
    if not 0 <= q < 1.3: return
    L = np.zeros((H, W, 3), np.uint8)
    for a, v, d, g, c in zip(_an, _ve, _vi, _gr, _co):
        if q > d: continue
        p = []
        for w in (max(0, q-.035), q):
            r = 150+v*(1-np.exp(-3.2*w))/3.2; p.append((int(16*(CX+np.cos(a)*r)), int(16*(CY+np.sin(a)*r+420*w*w))))
        k = (1-q/d)**.8; cv2.line(L, p[0], p[1], [int(x*k) for x in (VERDE if c else CREMA)], g, cv2.LINE_AA, 4)
    np.maximum(C, L, out=C); C += cv2.resize(cv2.GaussianBlur(cv2.resize(L, (W//4, H//4), interpolation=cv2.INTER_AREA), (0, 0), 5), (W, H))*.9
    k = (1-q/.55) if q < .55 else 0                    # onda del golpe
    if k > 0:
        O = np.zeros((H, W), np.uint8); cv2.circle(O, (CX, CY), int(S/2+900*sale(q/.75)), 255, max(1, int(26*k)), cv2.LINE_AA); C += O[..., None]/255.*VERDE*k*.9
    C += CREMA*.55*np.exp(-q*13)
# ── balón que sale de la cancha y llena la pantalla con un gajo oscuro
_f = (1+5**.5)/2; _V = np.array([p for a in (-1, 1) for b in (-_f, _f) for p in ((0,a,b),(a,b,0),(b,0,a))]); _V = _V/np.linalg.norm(_V[0])
_K = np.array([(_V[i]+_V[j]+_V[k]) for i in range(12) for j in range(i) for k in range(j) if min(_V[i]@_V[j], _V[i]@_V[k], _V[j]@_V[k]) > .4]); _K /= np.linalg.norm(_K, axis=1)[:, None]
_z = _V[0]; _q = np.cross(_z, (0,1,.3)); _q /= np.linalg.norm(_q); _B = np.stack([_q, np.cross(_z, _q), _z])      # un gajo mira a la cámara
VUELO = .62
def balon(C, t):
    u = lim(t/VUELO); R = 15*np.exp(5.5*u**1.25); cx, cy = CX+22*(1-u), CY-150*(1-u); g = 5.2*(1-u)**1.2; k = 2
    x = (np.arange(0, W, k)+.5-cx)/R; y = (np.arange(0, H, k)+.5-cy)/R; X, Y = np.meshgrid(x, y); d = X*X+Y*Y; Z = np.sqrt(np.clip(1-d, 0, 1))
    c, s = np.cos(g), np.sin(g); Rm = np.array([[1,0,0],[0,c,-s],[0,s,c]])@np.array([[np.cos(g*.4),0,np.sin(g*.4)],[0,1,0],[-np.sin(g*.4),0,np.cos(g*.4)]])
    P = np.stack([X, Y, Z], -1)@(Rm@_B); p = (P@_V.T).max(-1)/2.3274; h = np.sort(P@_K.T, -1); h1, h2 = h[..., -1]/2.2673, h[..., -2]/2.2673
    osc = np.maximum(np.clip((p-h1)*900+.5, 0, 1), np.clip(1-(h1-h2)*260, 0, 1)*(h1 > p)*.75)[..., None]
    luz = np.clip(.5+.55*(-.35*X-.5*Y+.75*Z), .3, 1.06); luz = (luz+(1-luz)*lim((u-.6)/.4))[..., None]
    col = (CREMA*(1-osc))*luz+BG*osc; a = np.clip((1-np.sqrt(d))*R/k+.5, 0, 1)[..., None]
    if u >= 1: C[:] = BG; return
    so = np.clip(1-np.hypot(X, Y-.12)/1.25, 0, 1)[..., None]*.55; q = np.concatenate([col*a, a, so], -1).astype(np.float32); q = cv2.resize(q, (W, H)); C *= (1-q[..., 4:]*(1-q[..., 3:4])); C *= 1-q[..., 3:4]; C += q[..., :3]
def lema():
    f = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf', 54); w = int(f.getlength('futbol explicado con datos'))+8; im = Image.new('L', (w, 76)); ImageDraw.Draw(im).text((4, 56), 'futbol explicado con datos', font=f, fill=255, anchor='ls'); return np.array(im)/255.
LEMA = lema()
def cierre(g, t):
    t -= INI
    if t < VUELO:
        z = 1+.10*entra(t/VUELO); C0 = cv2.warpAffine(g, np.float32([[z,0,CX*(1-z)],[0,z,CY*(1-z)]]), (W, H)).astype(np.float32); T = t+np.linspace(-.009, .009, 11); C = 0
        for q in T: k = C0.copy(); balon(k, max(0, q)); C = C+k/11
        return np.clip(C, 0, 255).astype(np.uint8)
    T = list(t+np.linspace(-.01, .01, 9)) if 1.0 < t < 2.0 else [t]; Q = [trazos(q) for q in T]; A = sum(q[0] for q in Q)/len(Q); G = sum(q[1] for q in Q)/len(Q); O, v = Q[len(Q)//2][2]
    C = np.tile(BG, (H, W, 1)); l = luces(t)
    if t > GOLPE: C += np.asarray(l)[..., None]*np.float32((70,190,110))
    b = cv2.resize(cv2.GaussianBlur(cv2.resize(A, (W//4, H//4), interpolation=cv2.INTER_AREA), (0, 0), 9), (W, H))
    C += b[..., None]*np.float32((60,150,90))*(.42+.9*np.exp(-max(0, t-GOLPE)*5)*(t >= GOLPE))
    chispas(C, t)
    C = C*(1-A[..., None])+CREMA*A[..., None]; C = C*(1-G[..., None])+VERDE*G[..., None]
    u = lim((t-2.25)/.6)                               # destello verde que recorre el aro
    if 0 < u < 1:
        a = u*2*np.pi*1.05; r = S/2*(1+.035*lim((t-GOLPE)/3.7))-5; p = np.zeros((H//4, W//4), np.float32)
        for k in range(14): cv2.circle(p, (int((CX+r*np.sin(a-.035*k))/4), int((CY-r*np.cos(a-.035*k))/4)), 3, 1-k/14, -1)
        C += cv2.resize(cv2.GaussianBlur(p, (0, 0), 4), (W, H))[..., None]*VERDE*1.5*np.sin(np.pi*u)
    if v > 0:                                          # le brilla el ojo
        C = C*(1-O[..., None]*v)+np.float32((120,255,150))*O[..., None]*v; q = cv2.resize(cv2.GaussianBlur(cv2.resize(O, (W//4, H//4), interpolation=cv2.INTER_AREA), (0, 0), 7), (W, H)); C = C*(1-np.clip(q*v*1.6, 0, .75)[..., None])+VERDE*np.clip(q*v*1.6, 0, .75)[..., None]
    u = sale((t-2.05)/.5)
    if u > 0:
        h, w = LEMA.shape; d = int(h*(1-u)); m = np.zeros_like(LEMA); m[d:] = LEMA[:h-d]; y, x = 1310, (W-w)//2; C[y:y+h, x:x+w] = C[y:y+h, x:x+w]*(1-m[..., None])+CREMA*m[..., None]
    C += np.random.RandomState(int(t*1000)).uniform(-1, 1, (H, W, 1)); return np.clip(C, 0, 255).astype(np.uint8)
def sonido(voz):
    """Agrega al final un soplido (el balón) y un golpe seco (el gato). La voz no se toca."""
    sr = 48000; r = subprocess.run(['ffmpeg','-v','error','-i',voz,'-ac','1','-ar',str(sr),'-f','f32le','-'], capture_output=True, check=True).stdout
    o = np.zeros(int(FIN*sr), np.float32); v = np.frombuffer(r, np.float32)[:len(o)]; o[:len(v)] = v; rs = np.random.RandomState(3)
    n = int(.68*sr); t = np.arange(n)/sr; f = np.fft.rfft(rs.randn(n)); q = np.fft.rfftfreq(n, 1/sr); s = np.fft.irfft(f*np.exp(-((np.log(np.maximum(q, 1)/900))**2)/.9), n); s /= abs(s).max(); s *= np.exp(6*(t/.62-1))*np.clip((.68-t)/.06, 0, 1)
    i = int(INI*sr); o[i:i+n] += .30*s.astype(np.float32)
    n = int(1.6*sr); t = np.arange(n)/sr; fase = 2*np.pi*np.cumsum(52+120*np.exp(-t*20))/sr; g = np.tanh(2.6*np.sin(fase)*np.exp(-t*4.5))*.8; r = np.fft.irfft(np.fft.rfft(rs.randn(n))*(np.fft.rfftfreq(n, 1/sr) < 2600), n); g = g+.5*r/abs(r).max()*np.exp(-t*28); g *= np.clip((1.6-t)/.3, 0, 1)
    i = int((INI+GOLPE)*sr); o[i:i+n] += .42*g.astype(np.float32); return np.clip(o, -.89, .89)
def _uno(a): return cierre(*a)
if __name__ == '__main__':
    cv2.setNumThreads(1)
    if sys.argv[1] == 'muestra':
        c = cv2.VideoCapture('Nunes_pizarra_v6.mp4'); c.set(cv2.CAP_PROP_POS_FRAMES, int(INI*FPS)); g = c.read()[1][..., ::-1]; T = (.2,.4,.52,.6,.8,1.0,1.2,1.3,1.34,1.45,1.6,1.8,2.1,2.4,2.62,4.9); s = Image.new('RGB', (8*270, 2*480))
        with Pool(4) as p:
            for i, q in enumerate(p.imap(_uno, [(g, INI+t) for t in T])): s.paste(Image.fromarray(q).resize((270, 480), Image.LANCZOS), (i%8*270, i//8*480))
        s.save(sys.argv[2]); sys.exit()
    ent, voz, out = sys.argv[1:4]; n = W*H*3; aud = out+'.wav'; import wave
    w = wave.open(aud, 'wb'); w.setparams((1, 2, 48000, 0, 'NONE', '')); w.writeframes((sonido(voz)*32767).astype(np.int16).tobytes()); w.close()
    a = subprocess.Popen(['ffmpeg','-v','error','-i',ent,'-f','rawvideo','-pix_fmt','rgb24','-'], stdout=subprocess.PIPE)
    b = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',aud,'-map','0:v','-map','1:a','-c:v','libx264','-preset','fast','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t',str(FIN),'-movflags','+faststart',out], stdin=subprocess.PIPE)
    k0 = int(INI*FPS)
    for k in range(k0): g = a.stdout.read(n); b.stdin.write(g)
    a.kill(); g = np.frombuffer(g, np.uint8).reshape(H, W, 3)
    with Pool(4) as p:
        for q in p.imap(_uno, [(g, k/FPS) for k in range(k0, round(FIN*FPS))]): b.stdin.write(q.tobytes())
    b.stdin.close(); b.wait()
