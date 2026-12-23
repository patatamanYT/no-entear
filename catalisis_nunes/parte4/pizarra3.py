"""Pizarra táctica de Nunes por fases de juego, sin jugadas de partidos (parte 4), 1080x1920 a 30 fps, sin audio.
Uso: python3 parte4/pizarra3.py cuadro 2.5 10 ... <salida.png>
Video: python3 parte4/pizarra3.py parte 0..3 <salida.mp4> (en paralelo) y se unen con ffmpeg -f concat.
Cancha en metros: x 0-68 de izquierda a derecha, y 0-105 hacia la portería rival. Los movimientos son ilustrativos."""
import sys, os, subprocess, functools
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.interpolate import PchipInterpolator
D = os.path.dirname(os.path.abspath(__file__)); W, H, FPS, FIN = 1080, 1920, 30, 69.0
AZUL, ROJO, AMAR, NEGRO = (47,111,190), (214,72,76), (250,190,30), (38,38,42)
BLANCO, ORO = (255,255,255), (255,214,64)
fuente = functools.lru_cache(None)(lambda n, s: ImageFont.truetype(f'{D}/rec/Barlow-{n}.ttf', s))
suave = lambda u: (lambda v: v*v*v*(v*(6*v-15)+10))(min(1, max(0, u)))
sale = lambda u: 1-(1-min(1, max(0, u)))**3
def visible(t, a, b, e=.35): return sale((t-a)/e)*(1-suave((t-b+e)/e))

# ── cancha en perspectiva ─────────────────────────────────────────
Y0, Y1 = 1590, 470
M = cv2.getPerspectiveTransform(np.float32([[0,0],[68,0],[68,105],[0,105]]), np.float32([[47,Y0],[1033,Y0],[950,Y1],[130,Y1]]))
def base(x, y):
    v = M@np.array([x, y, 1.]); return v[0]/v[2], v[1]/v[2]
SS = 2
def cesped(lineas=True):
    k, m = 16, 60                                   # px por metro, margen en metros
    w, h = int((68+2*m)*k), int((105+2*m)*k); g = np.zeros((h, w, 3), np.uint8)
    xs = ((np.arange(w)/k-m)//8.5).astype(int)%2; ys = ((np.arange(h)/k-m)//7.5).astype(int)%2
    tono = np.array([[0, 1], [1, 2]])[ys[:, None], xs[None]]
    g[:] = np.array([(84,152,78), (90,160,83), (97,168,89)], np.uint8)[tono]
    rng = np.random.default_rng(1); r = cv2.GaussianBlur(rng.normal(0, 1, (h//2, w//2)).astype(np.float32), (0, 0), 1.2)
    g = np.clip(g+cv2.resize(r, (w, h))[..., None]*5, 0, 255).astype(np.uint8)
    A = np.array([[1/k, 0, -m], [0, 1/k, -m], [0, 0, 1]]); S = np.diag([SS, SS, 1.])
    im = Image.fromarray(cv2.warpPerspective(g, S@M@A, (W*SS, H*SS), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REFLECT)); d = ImageDraw.Draw(im)
    if not lineas: return np.array(im)
    def L(p, w=5): d.line([tuple(c*SS for c in base(*q)) for q in p], fill=BLANCO, width=w, joint='curve')
    arco = lambda cx, cy, r, a, b: [(cx+r*np.cos(q), cy+r*np.sin(q)) for q in np.radians(np.linspace(a, b, 60))]
    L([(0,0),(68,0),(68,105),(0,105),(0,0)]); L([(0,52.5),(68,52.5)]); L(arco(34,52.5,9.15,0,360))
    for f in (lambda y: y, lambda y: 105-y):
        for a, b in ((20.16, 16.5), (9.16, 5.5)): L([(34-a,f(0)),(34-a,f(b)),(34+a,f(b)),(34+a,f(0))])
        L([(x, f(y)) for x, y in arco(34, 11, 9.15, 37, 143)])
        for q in ((34, f(11)), (34, 52.5)):
            x, y = base(*q); d.ellipse([x*SS-5, y*SS-4, x*SS+5, y*SS+4], fill=BLANCO)
    for a, y, s in ((34, 105, -1), (34, 0, 1)):     # porterías
        (x0, y0), (x1, _) = base(a-3.66, y), base(a+3.66, y); h = 44*s
        for i in range(11): q = x0+(x1-x0)*i/10; d.line([q*SS, y0*SS, q*SS, (y0+h)*SS], fill=(225,235,225), width=2)
        for i in range(6): d.line([x0*SS, (y0+h*i/5)*SS, x1*SS, (y0+h*i/5)*SS], fill=(225,235,225), width=2)
        d.line([(x0*SS,y0*SS),(x0*SS,(y0+h)*SS),(x1*SS,(y0+h)*SS),(x1*SS,y0*SS)], fill=BLANCO, width=6)
    f = fuente('700-normal', 27*SS)
    d.text((base(68,105)[0]*SS, (Y1-12)*SS), 'catálisis', font=f, fill=(214,236,208), anchor='rs')
    return np.array(im)

# ── curvas ────────────────────────────────────────────────────────
class Curva:
    def __init__(s, *k):
        k = sorted(k); t = [a[0] for a in k]; s.a, s.b = t[0], t[-1]
        s.f = PchipInterpolator(t, np.array([a[1:] for a in k], float)) if len(k) > 1 else (lambda q, v=np.array(k[0][1:], float): v)
    def __call__(s, t): return s.f(min(s.b, max(s.a, t)))
camara = Curva((0,1.0,540,0),(9.2,1.0,540,0),(10.8,1.12,540,114),(25.6,1.12,540,114),(27.4,1.0,540,0),(35.0,1.0,540,0),(37.0,1.16,500,0),(38.6,1.16,520,0),(43.6,1.16,520,0),(45.6,1.08,540,0),(47.6,1.08,540,0),(49.2,1.17,488,0),(53.0,1.17,488,0),(54.6,1.06,540,0),(60.6,1.06,540,0),(62.0,1.0,540,0),(69,1.0,540,0))
def pant(p, t):
    s, ax, oy = camara(t); x, y = base(*p); return ax+s*(x-540), Y1+s*(y-Y1)-oy

# ── jugadores: P portero · LI/LD laterales · CI/CD centrales · CC/PV contenciones · M1/D2 extremos · MV mediapunta · D1 delantero · R0-R10 rival
N4 = dict(P='Portero', LI='Lateral', CI='Central', CD='Central', LD='Lateral', CC='Contención', PV='Contención', M1='Extremo', MV='Mediapunta', D2='Extremo', D1='Delantero')
TIG = dict(P='Nahuel', LI='Mauro', CI='Franco', CD='Joaquim', LD='Garza o Loroña', CC='Gorriarán', PV='Araújo o Vigón', M1='E. Gómez', MV='Brunetta', D2='D. Lainez', D1='Ozziel')
F4 = dict(P=(34,5), LI=(8,30), CI=(25,21), CD=(43,21), LD=(59,30), CC=(24,43), PV=(44,43), M1=(11,65), MV=(34,62), D2=(57,65), D1=(34,81))
def R(*p): return {f'R{i}': q for i, q in enumerate(p)}
# (empieza a moverse, llega, posiciones); lo que no aparece se queda donde estaba
EST = [(9.2,10.8, dict(P=(34,6), CI=(20,13), CD=(48,13), LI=(6,29), LD=(62,29), CC=(27,29), PV=(42,31), M1=(9,60), D2=(59,60), MV=(34,57), D1=(34,74))),
  (17.0,18.6, dict(CC=(29,24), PV=(41,25), R9=(26,18.5), R10=(43,18), R6=(14,37), R5=(24,33), R7=(42,34), R8=(54,37))),
  (18.9,19.9, dict(CI=(18.5,14), R9=(22,17.5))),
  (19.6,21.4, dict(D1=(34,76), M1=(10,69), D2=(58,69), MV=(36,52), R1=(12,73), R2=(27,77), R3=(41,77), R4=(56,73))),
  (20.7,21.7, dict(CC=(31,24.5), R5=(26,30), R7=(41,31))),
  (23.8,25.8, dict(MV=(35,63), M1=(13,74), D2=(55,74), D1=(34,81), R2=(28,79), R3=(41,79), R5=(28,42), R7=(40,43))),
  (26.0,27.6, dict(P=(34,9), CI=(18,30), CD=(50,30), CC=(27,41), PV=(37,42), LI=(7,42), LD=(61,42), M1=(12,68), D2=(56,68), MV=(34,66), D1=(34,80), R0=(34,101), R1=(13,79), R2=(27,81), R3=(41,81), R4=(55,79), R6=(15,58), R5=(28,58), R7=(41,58), R8=(54,58), R9=(27,48), R10=(42,48))),
  (27.9,29.0, dict(CC=(34,25))),
  (29.8,31.6, dict(LI=(5,68), LD=(63,68), M1=(20,70), D2=(48,70), CC=(34,29), PV=(35,45))),
  (32.6,34.4, dict(LI=(5,77), LD=(63,77), M1=(20,76), D2=(48,76), MV=(35,68), D1=(34,83), CC=(34,38), CI=(17,41), CD=(51,41), PV=(35,54), P=(34,14), R1=(12,84), R2=(27,86), R3=(41,86), R4=(56,84), R6=(12,68), R5=(27,69.5), R7=(43,69), R8=(56,68))),
  (35.4,36.4, dict(M1=(18.5,70))), (36.2,37.1, dict(R1=(17,76.5), R6=(14,66))),
  (36.6,39.4, dict(LI=(9,95.5))), (37.4,40.0, dict(D2=(43,96.5), D1=(28,99), MV=(34,89), R1=(14,91), R2=(24,95), R3=(35,98.5), R4=(50,93), R5=(28,85), R7=(41,87), R0=(32,103), M1=(21,83), LD=(60,82), PV=(34,68))),
  (43.8,45.8, dict(P=(34,24), D1=(31,91.5), MV=(38,88), M1=(13,80), D2=(54,80), CC=(26,75), PV=(41,75), LI=(11,56), LD=(57,57), CI=(25,49), CD=(42,49), R0=(34,102.5), R2=(23,97), R3=(45,97), R1=(8,86), R4=(61,85), R5=(28,83), R7=(42.5,82), R6=(10,63), R8=(58,64), R9=(27,56), R10=(43,56))),
  (47.2,48.4, dict(D1=(41.5,95.5), MV=(38.5,84), CC=(29.5,79))),
  (48.5,49.8, dict(R4=(63,87), D2=(59,84.5), D1=(43,92.5), MV=(40,85.5), PV=(43,77), R7=(46,80.5), LD=(60,59.5), R8=(61.5,64.5), CD=(44,51.5), R10=(45,56.5), LI=(15,58))),
  (51.0,51.9, dict(MV=(49,84))),
  (53.2,54.8, dict(P=(34,16), LI=(6,72), LD=(62,73), M1=(20,75), D2=(49,75), D1=(34,80), MV=(36,68), PV=(41,57), CC=(27,55), CI=(20,42), CD=(48,42), R0=(34,101), R1=(13,82), R2=(27,84), R3=(41,84), R4=(56,82), R6=(12,65), R5=(30,67), R7=(44,66), R8=(58,66), R9=(25,48), R10=(40,49))),
  (55.6,56.7, dict(MV=(37.5,71.5), CC=(23,61), M1=(22,71.5), PV=(36.5,61))),
  (57.7,59.4, dict(R10=(57,36), CD=(51,34), CI=(28,33), LD=(62,60), LI=(9,58))),
  (60.7,62.2, F4)]
P0 = dict(F4, **R((34,99),(12,66),(27,70),(41,70),(56,66),(27,52),(12,50),(41,52),(56,50),(27,36),(41,36)))
_k = {n: [(0,)+q] for n, q in P0.items()}
for a, b, d in EST:
    for n, q in d.items():
        u = _k[n][-1]
        if a > u[0]+.05: _k[n].append((a,)+u[1:])
        _k[n].append((max(b, u[0]+.4),)+q)
KEY = {n: Curva(*v) for n, v in _k.items()}
RSALE = [(16.0,60.9)]
BAL = [[(17.6,'P',0),(18.6,'P',0),(19.4,'CI',0),(20.8,'CI',0),(21.4,'CC',0),(22.9,'CC',0),(23.7,'MV',0),(25.9,'MV',0)],
       [(27.4,'CC',0),(32.6,'CC',0),(33.4,'CI',0),(35.5,'CI',0),(36.3,'M1',0),(37.0,'M1',0),(37.7,'LI',0),(39.5,'LI',0),(40.2,'D2',0),(40.5,'D2',0),(40.9,(36,106),0),(43.8,(36,106),0)],
       [(45.6,'R0',0),(47.2,'R0',0),(47.9,'R3',0),(48.6,'R3',0),(49.4,'R4',0),(51.2,'R4',0),(51.8,'MV',0),(53.4,'MV',0)],
       [(54.4,'MV',0),(55.2,'MV',0),(55.6,'R5',0),(57.8,'R5',0),(59.1,'R10',.8),(60.5,'R10',0)]]
LADO = {'LI':(1.6,1.2), 'M1':(-1.3,1.3), 'D2':(-1.2,1.5), 'MV':(1.0,1.6), 'P':(0,2), 'CI':(1.3,1.6), 'CC':(1.2,1.6), 'R0':(0,-2.4), 'R3':(.6,-2.2), 'R4':(-1.4,-1.6), 'R5':(0,-2.2), 'R10':(0,-2.2)}
def balon(t):
    for B in BAL:
        if B[0][0] <= t <= B[-1][0]:
            for (a,p,_),(b,q,h) in zip(B, B[1:]):
                if a <= t <= b:
                    P = [np.array(KEY[z](t))+LADO[z] if isinstance(z, str) else np.array(z, float) for z in (p, q)]
                    u = (t-a)/max(1e-6, b-a); u = u if p != q else 0
                    return P[0]+(P[1]-P[0])*u, h*4*u*(1-u), visible(t, B[0][0], B[-1][0])
ESTELA = [('CC',27.9,29.0,30.0), ('LI',29.8,31.6,33.2), ('LD',29.8,31.6,33.2), ('LI',36.6,39.4,43.6), ('D2',37.4,40.0,43.6), ('R10',57.7,59.4,60.6)]
def pas(a, b, t0, t1, fin): return (tuple(KEY[a](t0)), tuple(KEY[b](t1)), t0, t1, fin)
PASE = [pas('P','CI',18.6,19.4,20.8), pas('CI','CC',20.8,21.4,22.8), pas('CC','MV',22.9,23.7,25.6), pas('CC','CI',32.6,33.4,35.0), pas('CI','M1',35.5,36.3,37.2), pas('M1','LI',37.0,37.7,38.8), pas('LI','D2',39.5,40.2,43.6)]
ZONA = [(20.0,25.6,(12,43,56,68)), (57.4,60.4,(47,20,67,53))]
HALO = [('CC',16.8,18.9), ('PV',16.8,18.9), ('MV',21.6,25.8), ('CC',27.8,30.0), ('LI',29.8,34.8), ('LD',29.8,34.8), ('M1',32.8,34.8), ('D2',32.8,34.8), ('D1',32.8,34.8), ('LI',36.6,40.2), ('D2',38.4,43.6), ('MV',51.0,53.3), ('MV',55.4,57.4), ('CC',55.4,57.4), ('M1',55.4,57.4), ('PV',55.4,57.4)]
UNE = [(['LI','CI','CD','LD'],4.4,9.0), (['CC','PV'],5.2,9.0), (['M1','MV','D2'],5.8,9.0), (['P','CI','CC','P'],10.9,15.9), (['P','PV','CD','P'],11.5,15.9), (['CI','LI','CC'],12.2,15.9), (['CD','LD','PV'],12.2,15.9), (['CC','PV'],12.9,15.9), (['CI','CC','CD'],28.8,30.2), (['LI','CI','CD','LD'],62.6,65.2)]
MARCA = [('D1','R3'),('D2','R4'),('MV','R7'),('LD','R8'),('CD','R10'),('CC','R5')]
TXT = [(3.8,9.0,'BASE 4-2-3-1','El dibujo que más ha usado'), (9.3,12.6,'1. CONSTRUCCIÓN','Sale en corto y arma triángulos'), (12.8,15.9,'SU PORTERO EN LDU','2 de cada 3 pases, en corto'),
       (16.2,19.4,'SI LO APRIETAN','Los dos contenciones se acercan'), (19.6,22.6,'SE ABRE UN HUECO','Los de arriba fijan a la defensa'), (22.8,25.7,'HOMBRE LIBRE','El mediapunta recibe y gira'),
       (26.2,29.5,'2. SALIDA DE 3','Un contención baja, como en Botafogo'), (29.7,32.4,'LATERALES ARRIBA','Los extremos se meten por dentro'), (32.6,35.2,'3. ATAQUE','5 arriba contra 4 defensas'),
       (35.4,38.6,'POR LA BANDA','El extremo atrae y el lateral pasa'), (38.8,41.2,'AL ÁREA','Cierra el extremo del otro lado'), (41.4,43.7,'2 DE CADA 3 GOLES','son de extremos y delanteros'),
       (44.2,47.6,'4. SIN BALÓN','Presiona desde la salida rival'), (47.8,50.9,'CONTRA LA BANDA','Cada quien toma una marca'), (51.1,53.4,'ROBA ARRIBA','LDU fue de los que más lo hizo'),
       (53.8,57.2,'5. SI LA PIERDE','Los cercanos van por ella al instante'), (57.4,60.5,'EL RIESGO','Si lo superan, queda campo atrás'), (61.0,65.0,'¿Y EN TIGRES?','4-2-3-1 en su primer amistoso'), (65.2,FIN+1,'9 DE ENERO VS SANTOS','¿Lo veremos así?')]

# ── piezas ────────────────────────────────────────────────────────
@functools.lru_cache(None)
def ficha(c, r):
    k = 4; R = r*k; n = R*2+24*k; im = Image.new('RGBA', (n, n)); d = ImageDraw.Draw(im); m = n//2
    d.ellipse([m-R, m-R+5*k, m+R, m+R+7*k], fill=(0,0,0,95)); im = im.filter(ImageFilter.GaussianBlur(3*k)); d = ImageDraw.Draw(im)
    osc = tuple(int(v*.68) for v in c); d.ellipse([m-R, m-R+3*k, m+R, m+R+3*k], fill=osc+(255,)); d.ellipse([m-R, m-R, m+R, m+R], fill=osc+(255,))
    yy, xx = np.mgrid[0:n, 0:n]; q = np.hypot(xx-m, yy-m); lum = np.clip(1.12-.22*(yy-m+R)/(2*R), 0, 2)[..., None]
    g = np.dstack([np.clip(np.array(c)*lum, 0, 255), np.clip((R-2.2*k-q)/k+.5, 0, 1)*255]).astype(np.uint8); im.alpha_composite(Image.fromarray(g))
    return im.resize((n//k, n//k), Image.LANCZOS)
@functools.lru_cache(None)
def placa(s, fz, oro):
    k = 3; f = fuente('700-normal', fz*k); w = int(f.getlength(s))+20*k; h = int(fz*1.18)*k; im = Image.new('RGBA', (w+12*k, h+12*k)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([6*k, 8*k, 6*k+w, 8*k+h], h//2.6, fill=(0,0,0,80)); im = im.filter(ImageFilter.GaussianBlur(2*k)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([6*k, 6*k, 6*k+w, 6*k+h], h//2.6, fill=(ORO if oro else BLANCO)+(255,)); d.text((6*k+w/2, 6*k+h/2), s, font=f, fill=(25,25,28), anchor='mm')
    return im.resize((im.width//k, im.height//k), Image.LANCZOS)
@functools.lru_cache(None)
def pelota(r):
    k = 6; R = r*k; n = 2*R+4; im = Image.new('RGBA', (n, n)); d = ImageDraw.Draw(im); m = n/2; d.ellipse([1,1,n-2,n-2], fill=(250,250,250,255), outline=(30,30,30,255), width=k)
    pent = lambda cx, cy, q, a: [(cx+q*np.cos(a+i*2*np.pi/5), cy+q*np.sin(a+i*2*np.pi/5)) for i in range(5)]
    d.polygon(pent(m, m, R*.36, -np.pi/2), fill=(25,25,28,255))
    for i in range(5):
        a = -np.pi/2+i*2*np.pi/5; d.line([m+R*.36*np.cos(a), m+R*.36*np.sin(a), m+R*.72*np.cos(a), m+R*.72*np.sin(a)], fill=(25,25,28,255), width=k); d.polygon(pent(m+R*.86*np.cos(a), m+R*.86*np.sin(a), R*.25, a+np.pi), fill=(25,25,28,255))
    mk = Image.new('L', (n, n)); ImageDraw.Draw(mk).ellipse([1,1,n-2,n-2], fill=255); o = Image.new('RGBA', (n, n)); o.paste(im, mask=mk); return o.resize((n//k, n//k), Image.LANCZOS)
@functools.lru_cache(None)
def titulo(s, n, fz, c, an):
    f = fuente(n, fz); w = int(f.getlength(s))+60; h = int(fz*1.5); im = Image.new('RGBA', (w, h)); d = ImageDraw.Draw(im)
    d.text((30, h/2+3), s, font=f, fill=(0,40,0,150), anchor='lm'); im = im.filter(ImageFilter.GaussianBlur(5)); ImageDraw.Draw(im).text((30, h/2), s, font=f, fill=c, anchor='lm'); return im
def pega(L, im, cx, cy, a=1, z=1):
    if a <= .01: return
    if z != 1: im = im.resize((max(1, int(im.width*z)), max(1, int(im.height*z))), Image.BICUBIC)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v*a)))
    x, y = round(cx-im.width/2), round(cy-im.height/2); sx, sy = max(0, -x), max(0, -y)
    if sx < im.width and sy < im.height and x < W and y < H: L.alpha_composite(im, (x+sx, y+sy), (sx, sy))
def trazo(L, hacer):                                   # líneas con antialias 2x
    o = Image.new('RGBA', (W*2, H*2)); hacer(ImageDraw.Draw(o)); L.alpha_composite(o.resize((W, H), Image.BILINEAR))
X2 = lambda p: (p[0]*2, p[1]*2)

PASTO = LISO = NUN = None
ARRIBA = False                                       # TikTok: título del inicio arriba y al centro
YAVISO, YDATOS = 0, 0                                # con subtítulos: altura fija del aviso y mínima de la fuente
def cuadro(t):
    global PASTO, LISO, NUN
    if PASTO is None:
        PASTO, LISO = cesped(), cesped(False); n = Image.open(f'{D}/rec/nunes.png').convert('RGBA'); k = Image.new('L', n.size, 255); ImageDraw.Draw(k).polygon([(716,1076),(763,1060),(763,1206),(676,1206),(680,1160),(694,1112)], fill=0); n.putalpha(Image.fromarray(np.minimum(np.array(n.getchannel('A')), np.array(k.filter(ImageFilter.GaussianBlur(1)))))); NUN = n.resize((int(n.width*.95), int(n.height*.95)), Image.LANCZOS)
    s, ax, oy = camara(t); A = np.array([[s/SS, 0, ax-s*540], [0, s/SS, Y1-s*Y1-oy]])
    vista = lambda p: cv2.warpAffine(p, A, (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REFLECT)
    g = vista(PASTO)
    if s < 1:                                         # al alejar, la orilla se llena con pasto sin líneas
        m = np.zeros(PASTO.shape[:2], np.uint8); m[3:-3, 3:-3] = 1
        m = cv2.warpAffine(m, A, (W, H), flags=cv2.INTER_NEAREST)[..., None]; g = np.where(m, g, vista(LISO))
    if oy > 1:                                        # limpia las líneas detrás del texto
        k = np.clip((445-np.arange(H))/45, 0, 1)*min(1, oy/60); g = (g*(1-k[:, None, None])+vista(LISO)*k[:, None, None]).astype(np.uint8)
    L = Image.fromarray(g).convert('RGBA')
    v = sale((t-3.5)/.4)
    if v > .01:
        for x, y in (('Movimientos ilustrativos', 0), ('Datos: FotMob' if t < 60.8 else 'Once: Milenio y Telediario', 1)):
            im = titulo(x, '700-normal', 27, (222,242,216), 0); pega(L, im, (17+im.width/2, 1063-im.width/2)[y], (YAVISO or min(1862, Y1+s*(Y0-Y1)-oy+34)) if y == 0 else max(YDATOS, min(1862, Y1+s*(Y0-Y1)-oy+34)), v)
    esc = lambda y: (.93+.12*(105-y)/105)*(1+.55*(s-1))
    def lineas(d):
        for a, b, (x0, y0, x1, y1) in ZONA:
            v = visible(t, a, b)
            if v > .01: d.polygon([X2(pant(p, t)) for p in ((x0,y0),(x1,y0),(x1,y1),(x0,y1))], fill=(255,255,255,int(62*v)))
        for ns, a, z in UNE:
            v = 1-suave((t-z+.4)/.4); u = suave((t-a)/.8)*(len(ns)-1)
            if t > a and v > .01:
                P = [np.array(pant(KEY[n](t), t)) for n in ns]; i = int(min(u, len(ns)-2)); Q = P[:i+1]+[P[i]+(P[i+1]-P[i])*(u-i)]
                d.line([X2(p) for p in Q], fill=(255,255,255,int(255*v)), width=15, joint='curve')
        v = visible(t, 48.2, 53.2)
        if v > .01:
            d.line([X2(pant(q, t)) for q in ((68,62),(68,105))], fill=ORO+(int(255*v),), width=22)
            for a, b in MARCA: d.line([X2(pant(KEY[a](t), t)), X2(pant(KEY[b](t), t))], fill=(255,255,255,int(255*v)), width=13)
        for n, a, b, c in ESTELA:                       # carrera: punteada
            v = visible(t, a, c, .4); f = min(t, b)
            if t > a and v > .01:
                P = [np.array(pant(KEY[n](q), t)) for q in np.linspace(a, f, 60)]; ac = 0
                for p, q in zip(P, P[1:]):
                    l = np.hypot(*(q-p)); 
                    if ac % 34 < 19: d.line([X2(p), X2(q)], fill=(ORO if n == 'D2' else BLANCO)+(int(235*v),), width=11)
                    ac += l
        for p, q, a, b, c in PASE:                       # pase: continua
            v = visible(t, a, c, .3); u = min(1, max(0, (t-a)/(b-a)))
            if t > a and v > .01:
                p, q = np.array(pant(p, t)), np.array(pant(q, t)); d.line([X2(p), X2(p+(q-p)*u)], fill=(255,255,255,int(255*v)), width=15)
        for n, a, b in HALO:
            v = visible(t, a, b); 
            if v > .01:
                x, y = pant(KEY[n](t), t); r = 27*esc(KEY[n](t)[1])*(1.62+.10*np.sin((t-a)*4.2))*(.6+.4*v); d.ellipse([2*(x-r), 2*(y-r), 2*(x+r), 2*(y+r)], fill=(255,255,255,int(85*v)), outline=(255,255,255,int(210*v)), width=5)
    trazo(L, lineas)
    pz = []
    for i in range(11):
        p = KEY[f'R{i}'](t); v = max(visible(t, a+.05*i, b, .5) if t > a+.05*i else 0 for a, b in RSALE)
        if v > .01: pz.append((p[1], p, NEGRO if i == 0 else ROJO, None, False, v, .6+.4*v))
    for i, n in enumerate(F4):
        p = KEY[n](t); g = sale((t-.15-.055*i)/.45); cb = suave((t-60.9-.06*i)/.5); giro = abs(np.cos(cb*np.pi)) if 0 < cb < 1 else 1; T = cb > .5; nom = (TIG if T else N4)[n]
        oro = any(h == n and x <= t <= y for h, x, y in HALO)
        pz.append((p[1], p, NEGRO if n == 'P' else (AMAR if T else AZUL), nom, oro, g, (.5+.5*g)*(.75+.25*giro)))
    pz.sort(key=lambda q: -q[0])
    for y, p, c, nom, oro, v, z in pz:
        X, Y = pant(p, t); pega(L, ficha(c, 27), X, Y, v, z*esc(y))
    for y, p, c, nom, oro, v, z in pz:
        if nom: X, Y = pant(p, t); pega(L, placa(nom, 29, oro), X, Y+48*esc(y), v, (1+.35*(s-1)))
    b = balon(t)
    if b:
        (p, h, v) = b; X, Y = pant(p, t); o = Image.new('RGBA', (60, 40)); ImageDraw.Draw(o).ellipse([12,12,48,30], fill=(0,0,0,110)); pega(L, o.filter(ImageFilter.GaussianBlur(4)), X+h*14, Y+9+h*16, v)
        pega(L, pelota(17), X, Y-h*70, v, 1+.7*h+.15*(s-1))
    for a, b, x, y in TXT:
        v = visible(t, a, b, .3)
        if v > .01:
            dy = 22*(1-sale((t-a)/.4)); pega(L, titulo(x, '800-italic', 92, BLANCO, 0), 540, 262+dy, v); pega(L, titulo(y, '800-italic', 58, ORO, 0), 540, 344+dy*1.5, v)
    e = sale((t-.25)/.6)-suave((t-3.1)/.55)
    if e > .001 or t < 3.7:
        pega(L, NUN, NUN.width/2-95-620*(1-e), 800+NUN.height/2+18*(1-min(1, t/3.2)), min(1, max(0, e*3)))
        for k, (x, c, fz, y) in enumerate((('LA PIZARRA DE', ORO, 92, 1560), ('TIAGO NUNES', BLANCO, 124, 1660))):
            q = sale((t-.6-.14*k)/.5)-suave((t-3.0-.06*k)/.4); im = titulo(x, '800-italic', fz, c, 0); pega(L, im, (540 if ARRIBA else 1062-im.width/2+30)+90*(1-q), (250, 358)[k] if ARRIBA else y, max(0, q))
    return np.array(L.convert('RGB'))

def principal(argv, cuadro=cuadro, FIN=FIN):
    if argv[1] == 'cuadro':
        ts = [float(x) for x in argv[2:-1]]; c = min(6, len(ts)); g = Image.new('RGB', (c*540, 960*((len(ts)-1)//c+1)))
        for i, t in enumerate(ts): g.paste(Image.fromarray(cuadro(t)).resize((540, 960), Image.LANCZOS), (i%c*540, i//c*960))
        g.save(argv[-1])
    elif argv[1] == 'parte':
        i, sal = int(argv[2]), argv[3]; cv2.setNumThreads(1); N = int(FIN*FPS); a, b = N*i//4, N*(i+1)//4
        p = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-threads','1','-preset','fast','-crf','17','-pix_fmt','yuv420p',sal], stdin=subprocess.PIPE)
        for k in range(a, b): p.stdin.write(cuadro(k/FPS).tobytes())
        p.stdin.close(); p.wait()
if __name__ == '__main__': principal(sys.argv)
