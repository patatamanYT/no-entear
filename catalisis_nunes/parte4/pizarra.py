"""Pizarra táctica de Nunes (parte 4), 1080x1920 a 30 fps, sin audio.
Uso: python3 parte4/pizarra.py cuadro 2.5 10 ... <salida.png>
Video: python3 parte4/pizarra.py parte 0|1|2|3 <salida.mp4> (en paralelo) y se unen con ffmpeg -f concat.
Cancha en metros: x 0-68 de izquierda a derecha, y 0-105 hacia la portería rival.
Alineación y lugar de los tiros: FotMob, partido 4821784. Los recorridos son aproximados, vistos en el video."""
import sys, os, subprocess, functools
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.interpolate import PchipInterpolator
D = os.path.dirname(os.path.abspath(__file__)); W, H, FPS, FIN = 1080, 1920, 30, 43.0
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
def cesped():
    k, m = 16, 60                                   # px por metro, margen en metros
    w, h = int((68+2*m)*k), int((105+2*m)*k); g = np.zeros((h, w, 3), np.uint8)
    xs = ((np.arange(w)/k-m)//8.5).astype(int)%2; ys = ((np.arange(h)/k-m)//7.5).astype(int)%2
    tono = np.array([[0, 1], [1, 2]])[ys[:, None], xs[None]]
    g[:] = np.array([(84,152,78), (90,160,83), (97,168,89)], np.uint8)[tono]
    rng = np.random.default_rng(1); r = cv2.GaussianBlur(rng.normal(0, 1, (h//2, w//2)).astype(np.float32), (0, 0), 1.2)
    g = np.clip(g+cv2.resize(r, (w, h))[..., None]*5, 0, 255).astype(np.uint8)
    A = np.array([[1/k, 0, -m], [0, 1/k, -m], [0, 0, 1]]); S = np.diag([SS, SS, 1.])
    im = Image.fromarray(cv2.warpPerspective(g, S@M@A, (W*SS, H*SS), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REFLECT)); d = ImageDraw.Draw(im)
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
camara = Curva((0,1.0,540),(12.2,1.0,540),(14.0,1.22,470),(19.6,1.22,480),(21.0,1.0,540),(24.3,1.0,540),(26.2,1.22,562),(30.4,1.22,562),(31.8,1.0,540),(35.2,1.0,540),(36.8,1.2,568),(39.6,1.2,568),(41.0,1.0,540),(43,1.0,540))
def pant(p, t):
    s, ax = camara(t); x, y = base(*p); return ax+s*(x-540)+(540-ax)*0, Y1+s*(y-Y1)

# ── jugadores: (tiempo, x, y) ─────────────────────────────────────
F = dict(Dominguez=(34,5), Ade=(17,23), Mina=(34,20), Minda=(51,23), Quinonez=(7,50), Medina=(21,47), Gruezo=(34,38), Villamil=(46,47), Quintero=(61,50), Ramirez=(24,73), Alzugaray=(44,73))
ETI = dict(Dominguez='Domínguez', Ade='Adé', Quinonez='Quiñónez', Ramirez='Ramírez')
TIG = dict(Dominguez='Nahuel', Ade='Rômulo', Mina='Joaquim', Minda='Franco', Quinonez='Mauro', Medina='Araujo', Gruezo='Gorriarán', Villamil='Brunetta', Quintero='Garza', Ramirez='Aguirre', Alzugaray='Lainez')
A1, A3, AT = 12.2, 21.0, 35.0                         # inicio de cada jugada
gol1 = dict(Dominguez=[(0,34,12)], Ade=[(0,18,40),(6,20,52)], Mina=[(0,34,36),(6,35,48)], Minda=[(0,50,40),(6,49,52)],
  Quinonez=[(0,8,60),(1.0,8,63),(2.6,8.5,83),(3.9,15,95),(6,16.5,95.5)], Medina=[(0,22,66),(2,29,80),(3.9,24.5,98.5),(6,25,101.5)],
  Gruezo=[(0,32,54),(6,34,70)], Villamil=[(0,42,58),(1.2,42,62),(3.0,38,80),(4.55,30.6,94.8),(6,30.6,95.6)],
  Quintero=[(0,60,60),(6,57,78)], Ramirez=[(0,21,79),(3,21,84),(6,23,87)], Alzugaray=[(0,50,77),(6,50,87)])
gol3 = dict(Dominguez=[(0,34,12)], Ade=[(0,18,28),(7,20,42)], Mina=[(0,34,26),(7,34,42)], Minda=[(0,50,28),(7,49,46)],
  Quinonez=[(0,8,46),(7,10,66)], Medina=[(0,22,56),(3,19,74),(6,24,93),(7,24.5,96)], Gruezo=[(0,33,42),(7,36,64)],
  Villamil=[(0,42,50),(2.0,42,54),(4.2,41,78),(6.2,37.6,92.6),(7,37,94)], Quintero=[(0,61,54),(7,60,70)],
  Ramirez=[(0,50,62),(1.6,55,68),(3.4,57,84),(5.2,51,94.5),(7,50.5,95)], Alzugaray=[(0,32,66),(7,31,82)])
jtig = dict(Dominguez=[(0,34,10)], Ade=[(0,18,36),(5,20,46)], Mina=[(0,34,32),(5,34,42)], Minda=[(0,51,36),(5,53,48)],
  Quinonez=[(0,8,58),(5,9,74)], Medina=[(0,25,52),(5,27,64)], Gruezo=[(0,40,50),(5,42,64)],
  Villamil=[(0,36,62),(1,36,65),(3.6,36.6,91),(5,36.6,93.4)], Quintero=[(0,60,62),(.4,60,64),(2.6,58,92),(5,57,93)],
  Ramirez=[(0,33,78),(2.8,30,97),(5,30,99)], Alzugaray=[(0,49,72),(3,48,82),(5,47,84)])
KEY = {}
for n in F:
    T0 = (31.8,)+F[n]
    KEY[n] = Curva((0,)+F[n], (A1-1.6,)+F[n], *[(A1+a,b,c) for a,b,c in gol1[n]], (A3-1.4,)+gol1[n][-1][1:],
                   *[(A3+a,b,c) for a,b,c in gol3[n]], (30.3,)+gol3[n][-1][1:], T0, (AT-1.3,)+F[n],
                   *[(AT+a,b,c) for a,b,c in jtig[n]], (40.1,)+jtig[n][-1][1:], (41.2,)+F[n], (FIN,)+F[n])
R0 = [(34,101),(12,80),(27,83),(41,83),(56,80),(34,72),(15,62),(34,60),(53,62),(27,50),(41,50)]
R1 = [(34,103.2),(21.5,93),(38.5,101),(41,96),(50,93),(37,88),(13.5,87),(30,76),(50,76),(28,56),(42,58)]
R3 = [(35.5,103.2),(20,92),(33,97.5),(46.5,96),(54,88),(30.5,89.5),(18,80),(39,76),(50,80),(26,46),(42,44)]
RT = [(34.5,103.2),(20,92),(24.5,99),(38,99.5),(50,94),(44,87),(20,80),(32,78),(52,84),(30,46),(46,45)]
R3s = R0[:7]+[(37,58),(56,57),(26,37),(43,37)]
RTs = R0[:7]+[(27,67),(54,56),(30,43),(46,42)]
RIV = [Curva((0,)+R0[i], (A1,)+R0[i], (A1+4,)+R1[i], (A3-1.4,)+R1[i], (A3,)+R3s[i], (A3+1.4,)+R3s[i], (A3+5.4,)+R3[i], (30.3,)+R3[i], (31.8,)+RTs[i], (AT,)+RTs[i], (AT+2.9,)+RT[i], (40,)+RT[i], (41.2,)+R0[i]) for i in range(11)]
# balón: (t, dueño o punto, altura del pase que llega)
BAL = [[(A1-.6,'Quinonez',0),(A1+4.0,'Quinonez',0),(A1+4.65,'Villamil',0),(A1+5.0,'Villamil',0),(A1+5.4,(34.5,106),0),(19.4,(34.5,106),0)],
       [(A3-.4,'Dominguez',0),(A3+.7,'Dominguez',0),(A3+2.5,(57,77),1),(A3+2.75,'Ramirez',0),(A3+5.5,'Ramirez',0),(A3+6.2,'Villamil',0),(A3+6.6,'Villamil',0),(A3+7.0,(34,106),0),(30.1,(34,106),0)],
       [(AT-.4,'Quintero',0),(AT+3.0,'Quintero',0),(AT+3.75,'Villamil',0),(39.8,'Villamil',0)]]
LADO = {'Quinonez':(1.6,1.2), 'Ramirez':(-1.5,1.2), 'Quintero':(-1.5,1.4), 'Villamil':(1.0,1.6), 'Dominguez':(0,2)}
def balon(t):
    for B in BAL:
        if B[0][0] <= t <= B[-1][0]:
            for (a,p,_),(b,q,h) in zip(B, B[1:]):
                if a <= t <= b:
                    P = [np.array(KEY[z](t))+LADO[z] if isinstance(z, str) else np.array(z, float) for z in (p, q)]
                    u = (t-a)/max(1e-6, b-a); u = u if p != q else 0
                    return P[0]+(P[1]-P[0])*u, h*4*u*(1-u), visible(t, B[0][0], B[-1][0])
ESTELA = [('Quinonez',A1+.6,A1+4.0,19.3), ('Villamil',A1+1.0,A1+4.6,19.3), ('Ramirez',A3+2.7,A3+5.3,30.1), ('Villamil',A3+1.8,A3+6.2,30.1), ('Quintero',AT+.4,AT+3.0,39.8), ('Villamil',AT+.8,AT+3.6,39.8)]
PASE = [((15,95),(30.6,94.8),A1+4.0,A1+4.65,19.3), ((51,94.5),(37.6,92.8),A3+5.5,A3+6.2,30.1), ((57.6,92.6),(36.8,91.8),AT+3.0,AT+3.75,39.8)]
ZONA = [(A1+2.2,19.3), (A3+4.2,30.1), (AT+1.6,39.8)]
HALO = [('Villamil',9.0,30.3), ('Quinonez',A1-.6,19.3), ('Ramirez',A3+1.8,30.1), ('Villamil',33.2,FIN), ('Quintero',AT-.4,39.8)]
UNE = [(['Ade','Mina','Minda'],6.0), (['Quinonez','Medina','Gruezo','Villamil','Quintero'],6.6), (['Ramirez','Alzugaray'],7.4)]
TXT = [(3.8,5.8,'LDU 3-0 PALMEIRAS','Semifinal de Libertadores 2025'), (6.0,8.6,'3-5-2','3 atrás · 5 en medio · 2 arriba'), (8.8,11.6,'SIGUE A VILLAMIL','Empieza en el medio campo'),
       (11.8,14.9,'MINUTO 16','Quiñónez se va por la banda'), (15.1,17.3,'PASE AL ÁREA','¿Quién llega?'), (17.45,19.6,'1-0','Villamil, desde el medio campo'),
       (19.9,23.2,'MINUTO 45+2','Saque largo de Domínguez'), (23.4,27.7,'AHORA POR DERECHA','Ramírez corre y la mete al área'), (27.85,30.6,'3-0','Otra vez llega Villamil'),
       (31.2,34.6,'¿Y EN TIGRES?','Brunetta podría llegar igual'), (34.8,38.0,'EL RETO','Que Garza y Mauro pongan ese pase'), (38.2,40.3,'ASÍ LO IMAGINAMOS','Todavía no se ha visto'), (40.5,FIN+1,'9 DE ENERO VS SANTOS','Sigue a Brunetta')]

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

PASTO = NUN = None
def cuadro(t):
    global PASTO, NUN
    if PASTO is None:
        PASTO = cesped(); n = Image.open(f'{D}/rec/nunes.png').convert('RGBA'); k = Image.new('L', n.size, 255); ImageDraw.Draw(k).polygon([(716,1076),(763,1060),(763,1206),(676,1206),(680,1160),(694,1112)], fill=0); n.putalpha(Image.fromarray(np.minimum(np.array(n.getchannel('A')), np.array(k.filter(ImageFilter.GaussianBlur(1)))))); NUN = n.resize((int(n.width*.95), int(n.height*.95)), Image.LANCZOS)
    s, ax = camara(t); A = np.array([[s/SS, 0, ax-s*540], [0, s/SS, Y1-s*Y1]])
    L = Image.fromarray(cv2.warpAffine(PASTO, A, (W, H), flags=cv2.INTER_AREA if s < 1.5 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)).convert('RGBA')
    v = (1-min(1, (s-1)/.06))*sale((t-3.5)/.4)
    if v > .01:
        for x, y in (('Movimientos aproximados', 0), ('Datos: FotMob', 1)):
            im = titulo(x, '700-normal', 27, (222,242,216), 0); pega(L, im, (17+im.width/2, 1063-im.width/2)[y], Y0+34, v)
    esc = lambda y: (.93+.12*(105-y)/105)*(1+.55*(s-1))
    def lineas(d):
        for a, b in ZONA:
            v = visible(t, a, b)
            if v > .01: d.polygon([X2(pant(p, t)) for p in ((24,88.5),(44,88.5),(44,99.5),(24,99.5))], fill=(255,255,255,int(62*v)))
        for ns, a in UNE:
            v = 1-suave((t-8.5)/.5); u = suave((t-a)/.8)*(len(ns)-1)
            if t > a and v > .01:
                P = [np.array(pant(KEY[n](t), t)) for n in ns]; i = int(min(u, len(ns)-2)); Q = P[:i+1]+[P[i]+(P[i+1]-P[i])*(u-i)]
                d.line([X2(p) for p in Q], fill=(255,255,255,int(255*v)), width=15, joint='curve')
        for n, a, b, c in ESTELA:                       # carrera: punteada
            v = visible(t, a, c, .4); f = min(t, b)
            if t > a and v > .01:
                P = [np.array(pant(KEY[n](q), t)) for q in np.linspace(a, f, 60)]; ac = 0
                for p, q in zip(P, P[1:]):
                    l = np.hypot(*(q-p)); 
                    if ac % 34 < 19: d.line([X2(p), X2(q)], fill=(ORO if n == 'Villamil' else BLANCO)+(int(235*v),), width=11)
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
    for i, c in enumerate(RIV):
        p = c(t); v = sale((t-10.2-.05*i)/.4)*(1-suave((t-30.6)/.5)*(1-suave((t-34.2)/.6))*1)*(1-suave((t-40.2)/.6))
        if v > .01: pz.append((p[1], p, NEGRO if i == 0 else ROJO, None, False, v, .6+.4*v))
    for i, n in enumerate(F):
        p = KEY[n](t); a = .15+.055*i; g = sale((t-a)/.45); tg = suave((t-31.3-.07*i)/.5); giro = abs(np.cos(tg*np.pi)) if 0 < tg < 1 else 1; T = tg > .5
        oro = any(h == n and x <= t <= y for h, x, y in HALO); nom = TIG[n] if T else ETI.get(n, n)
        pz.append((p[1], p, NEGRO if n == 'Dominguez' else (AMAR if T else AZUL), nom, oro and n == 'Villamil', g, (.5+.5*g)*(.75+.25*giro)))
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
            q = sale((t-.6-.14*k)/.5)-suave((t-3.0-.06*k)/.4); im = titulo(x, '800-italic', fz, c, 0); pega(L, im, 1062-im.width/2+30+90*(1-q), y, max(0, q))
    return np.array(L.convert('RGB'))

if __name__ == '__main__':
    if sys.argv[1] == 'cuadro':
        ts = [float(x) for x in sys.argv[2:-1]]; c = min(6, len(ts)); g = Image.new('RGB', (c*540, 960*((len(ts)-1)//c+1)))
        for i, t in enumerate(ts): g.paste(Image.fromarray(cuadro(t)).resize((540, 960), Image.LANCZOS), (i%c*540, i//c*960))
        g.save(sys.argv[-1])
    elif sys.argv[1] == 'parte':
        i, sal = int(sys.argv[2]), sys.argv[3]; cv2.setNumThreads(1); N = int(FIN*FPS); a, b = N*i//4, N*(i+1)//4
        p = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-threads','1','-preset','fast','-crf','17','-pix_fmt','yuv420p',sal], stdin=subprocess.PIPE)
        for k in range(a, b): p.stdin.write(cuadro(k/FPS).tobytes())
        p.stdin.close(); p.wait()
