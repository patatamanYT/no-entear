"""Pizarra táctica de Nunes, versión por capítulos (parte 4), 1080x1920 a 30 fps, sin audio.
Uso: python3 parte4/pizarra2.py cuadro 2.5 10 ... <salida.png>
Video: python3 parte4/pizarra2.py parte 0..3 <salida.mp4> (en paralelo) y se unen con ffmpeg -f concat.
Cancha en metros: x 0-68 de izquierda a derecha, y 0-105 hacia la portería rival.
Alineación y lugar de los tiros: FotMob, partido 4821784. Los recorridos son aproximados, vistos en el resumen de CONMEBOL."""
import sys, os, subprocess, functools
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.interpolate import PchipInterpolator
D = os.path.dirname(os.path.abspath(__file__)); W, H, FPS, FIN = 1080, 1920, 30, 60.0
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
camara = Curva((0,1.0,540),(20.6,1.0,540),(22.6,1.2,482),(28.3,1.2,482),(29.7,1.0,540),(33.9,1.0,540),(36.0,1.22,562),(40.0,1.22,562),(41.4,1.0,540),(50.2,1.0,540),(52.2,1.2,482),(55.8,1.2,482),(57.2,1.0,540),(60,1.0,540))
def pant(p, t):
    s, ax = camara(t); x, y = base(*p); return ax+s*(x-540)+(540-ax)*0, Y1+s*(y-Y1)

# ── jugadores: puesto -> [(tiempo, x, y)] ─────────────────────────
# P portero · LI/LD banda · CI/CC/CD centrales (CC es contención con línea de 4) · PV M1 MV medios · D1 D2 arriba
N4 = dict(P='Portero', LI='Lateral', CI='Central', CD='Central', LD='Lateral', CC='Contención', PV='Contención', M1='Extremo', MV='Mediapunta', D2='Extremo', D1='Delantero')
LDU = dict(P='Domínguez', LI='Quiñónez', CI='Central', CC='Central', CD='Central', LD='Quintero', M1='Medina', PV='Gruezo', MV='Villamil', D1='Ramírez', D2='Alzugaray')
TIG = dict(P='Nahuel', LI='Mauro', CI='Franco', CD='Joaquim', LD='Garza o Loroña', CC='Gorriarán', PV='Araújo o Vigón', M1='E. Gómez', MV='Brunetta', D2='D. Lainez', D1='Ozziel')
F4 = dict(P=(34,5), LI=(8,30), CI=(25,21), CD=(43,21), LD=(59,30), CC=(24,43), PV=(44,43), M1=(11,65), MV=(34,62), D2=(57,65), D1=(34,81))
F3 = dict(P=(34,5), LI=(7,50), CI=(17,23), CC=(34,20), CD=(51,23), LD=(61,50), M1=(21,47), PV=(34,38), MV=(46,47), D1=(24,73), D2=(44,73))
B0, C0, D0 = 14.6, 31.0, 47.2
gol1 = dict(P=[(0,38,17),(4,35,14),(11,34,14)], CI=[(0,17,33),(1.4,16,28),(4.0,15,28),(5.4,15.5,32),(8,18,44),(11,20,52)], CC=[(0,33,32),(3,34,28),(8,35,42),(11,35,48)], CD=[(0,53,32),(3,53,28),(8,50,44),(11,49,52)],
  LI=[(0,4.5,52),(6.3,4.5,53),(7.0,5,57),(8.2,7.5,78),(9.9,15,95),(11,16.5,95.5)], M1=[(0,25,64),(7,27,70),(9.9,24.5,98.5),(11,25,101.5)], PV=[(0,36,54),(8,34,62),(11,35,70)],
  MV=[(0,45,60),(6.6,43,63),(8.8,38,80),(10.45,30.6,94.8),(11,30.6,95.4)], LD=[(0,62,54),(7,60,62),(11,57,78)], D1=[(0,17,70),(6.2,15,69),(7.2,14,67),(8,15,68),(10,20,82),(11,22,87)], D2=[(0,46,76),(7,48,78),(11,50,87)])
gol3 = dict(P=[(0,37,14),(.7,37,16)], CI=[(0,23,14),(1.2,22,15),(4,18,32),(7,20,42)], CC=[(0,38,32),(1.2,37,33),(4,35,38),(7,34,44)], CD=[(0,53,25),(4,50,36),(7,49,46)],
  LI=[(0,6,25),(1.2,6,28),(7,10,62)], M1=[(0,22,54),(3,19,74),(6,24,93),(7,24.5,96)], PV=[(0,30,41),(2,31,46),(7,36,64)], MV=[(0,44,50),(2.0,44,55),(4.2,41,78),(6.2,37.6,92.6),(7,37,94)],
  LD=[(0,62,46),(3,62,58),(7,60,70)], D1=[(0,50,62),(1.6,55,68),(3.4,57,84),(5.2,51,94.5),(7,50.5,95)], D2=[(0,32,66),(7,31,82)])
jtig = dict(P=[(0,34,9)], CI=[(0,17,26),(1.9,16,30),(6,19,42),(8.6,20,46)], CC=[(0,34,22),(6,35,38),(8.6,35,42)], CD=[(0,51,26),(6,50,42),(8.6,49,46)],
  LI=[(0,5.5,53),(2.7,5.5,54),(3.4,6,58),(4.5,8,78),(6.2,14.5,94),(8.6,15.5,95)], LD=[(0,60,54),(8.6,57,72)], PV=[(0,34,41),(6,36,58),(8.6,37,62)],
  M1=[(0,17,69),(2.6,15,69),(3.6,14.5,68),(6.5,23,83),(8.6,24,86)], MV=[(0,40,63),(2.8,39,64),(5,36.5,79),(6.75,32.5,93.5),(8.6,32.5,94.5)], D2=[(0,54,70),(6.2,47,92),(8.6,46,94)], D1=[(0,34,80),(6.2,26.5,99),(8.6,26.5,100.5)])
SAL3 = dict(F4, CC=(34,17), CI=(18,24), CD=(50,24), LI=(6,48), LD=(60,48), PV=(34,39), M1=(16,67), MV=(38,61), D2=(54,68))
KEY = {}
for n in F4:
    KEY[n] = Curva((0,)+F4[n], (9.2,)+F4[n], (10.4,)+F3[n], (12.7,)+F3[n], *[(B0+a,b,c) for a,b,c in gol1[n]], (28.6,)+gol1[n][-1][1:], *[(C0+a,b,c) for a,b,c in gol3[n]], (40.0,)+gol3[n][-1][1:],
                   (41.6,)+F4[n], (44.1,)+F4[n], (45.4,)+SAL3[n], (46.4,)+SAL3[n], *[(D0+a,b,c) for a,b,c in jtig[n]], (56.0,)+jtig[n][-1][1:], (57.3,)+F4[n], (FIN,)+F4[n])
RB = [(34,101),(13,80),(27,83),(41,83),(55,80),(33,73),(13,61),(35,63),(53,63),(27,45),(41,46)]
RB1 = [(34,103.2),(21.5,93),(38.5,101),(41,96),(50,93),(37,88),(12.5,86),(30,76),(50,76),(28,54),(42,56)]
RC = [(34,101),(12,80),(27,84),(41,84),(58,79),(37,73),(15,56),(35,57),(54,55),(15,33),(36,23.5)]
RC1 = [(35.5,103.2),(20,92),(33,97.5),(46.5,96),(54,88),(30.5,89.5),(18,80),(39,76),(50,80),(26,46),(42,44)]
RD = [(34,101),(12,81),(27,84),(41,84),(57,81),(31,72),(11,62),(42,71),(52,60),(27,46),(42,46)]
RD1 = [(34,103.2),(21,92),(30.5,101.5),(38.5,99),(49,96),(38,86.5),(11,85),(30,77),(50,79),(28,55),(43,56)]
RIV = [Curva((0,)+RB[i], (B0+6.3,)+RB[i], (B0+9.9,)+RB1[i], (28.6,)+RB1[i], (30.4,)+RC[i], (C0+1.4,)+RC[i], (C0+5.4,)+RC1[i], (40,)+RC1[i], (41.5,)+RD[i], (D0+2.7,)+RD[i], (D0+6.2,)+RD1[i], (56,)+RD1[i], (57,)+RD[i]) for i in range(11)]
RSALE = [(12.9,40.2), (46.2,56.2)]
# balón: (t, dueño o punto, altura del pase que llega)
BAL = [[(B0-.9,'CC',0),(B0+.6,'CC',0),(B0+1.4,'P',0),(B0+3.0,'P',0),(B0+4.0,'CI',0),(B0+5.4,'CI',0),(B0+6.3,'LI',0),(B0+6.7,'LI',0),(B0+7.2,'D1',0),(B0+7.6,'D1',0),(B0+8.3,'LI',0),(B0+9.9,'LI',0),(B0+10.55,'MV',0),(B0+10.9,'MV',0),(B0+11.3,(34.5,106),0),(28.5,(34.5,106),0)],
       [(C0-1.4,'P',0),(C0+.7,'P',0),(C0+2.5,(57,77),1),(C0+2.75,'D1',0),(C0+5.5,'D1',0),(C0+6.2,'MV',0),(C0+6.6,'MV',0),(C0+7.0,(34,106),0),(40.1,(34,106),0)],
       [(D0-.8,'CC',0),(D0+.6,'CC',0),(D0+1.3,'CI',0),(D0+1.9,'CI',0),(D0+2.7,'LI',0),(D0+3.0,'LI',0),(D0+3.5,'M1',0),(D0+3.9,'M1',0),(D0+4.6,'LI',0),(D0+6.2,'LI',0),(D0+6.85,'MV',0),(55.9,'MV',0)]]
LADO = {'LI':(1.6,1.2), 'D1':(-1.5,1.2), 'M1':(-1.4,1.3), 'MV':(1.0,1.6), 'P':(0,2), 'CI':(1.3,1.6), 'CC':(1.2,1.6)}
def balon(t):
    for B in BAL:
        if B[0][0] <= t <= B[-1][0]:
            for (a,p,_),(b,q,h) in zip(B, B[1:]):
                if a <= t <= b:
                    P = [np.array(KEY[z](t))+LADO[z] if isinstance(z, str) else np.array(z, float) for z in (p, q)]
                    u = (t-a)/max(1e-6, b-a); u = u if p != q else 0
                    return P[0]+(P[1]-P[0])*u, h*4*u*(1-u), visible(t, B[0][0], B[-1][0])
ESTELA = [('LI',B0+6.7,B0+9.9,28.4), ('MV',B0+7.0,B0+10.5,28.4), ('D1',C0+2.7,C0+5.3,40.1), ('MV',C0+1.8,C0+6.2,40.1), ('LI',D0+3.0,D0+6.2,55.9), ('MV',D0+3.0,D0+6.75,55.9), ('CC',44.1,45.4,46.7)]
def pas(a, b, t0, t1, fin): return (tuple(KEY[a](t0)), tuple(KEY[b](t1)), t0, t1, fin)
PASE = [pas('CC','P',B0+.6,B0+1.4,17.0), pas('P','CI',B0+3.0,B0+4.0,20.8), pas('CI','LI',B0+5.4,B0+6.3,21.6), pas('LI','D1',B0+6.7,B0+7.2,23.6), pas('D1','LI',B0+7.6,B0+8.3,24.2), pas('LI','MV',B0+9.9,B0+10.55,28.4),
        pas('D1','MV',C0+5.5,C0+6.2,40.1), pas('CC','CI',D0+.6,D0+1.3,49.8), pas('CI','LI',D0+1.9,D0+2.7,50.6), pas('LI','M1',D0+3.0,D0+3.5,51.6), pas('M1','LI',D0+3.9,D0+4.6,52.4), pas('LI','MV',D0+6.2,D0+6.85,55.9)]
ZONA = [(B0+8.2,28.4), (C0+4.2,40.1), (D0+4.8,55.9)]
HALO = [('P',B0+.4,18.9), ('CI',B0+3.3,20.9), ('LI',B0+5.4,28.4), ('MV',B0+8.0,28.5), ('P',28.9,33.2), ('D1',C0+1.8,40.1), ('MV',C0+3.6,40.1), ('CC',43.8,47.8), ('LI',D0+1.9,55.9), ('MV',D0+3.6,FIN)]
UNE = [(['LI','CI','CD','LD'],4.4,9.0), (['CC','PV'],5.0,9.0), (['M1','MV','D2'],5.5,9.0), (['CI','CC','CD'],10.6,12.8), (['LI','CI','CD','LD'],42.0,44.0), (['CI','CC','CD'],45.5,47.3)]
TXT = [(3.8,6.3,'1. CÓMO SE PARA','4-2-3-1, su dibujo más usado'), (6.5,9.1,'4 ATRÁS','En 167 de sus 210 partidos'), (9.5,12.6,'EN LDU CAMBIÓ','3 o 5 atrás en 32 de 43 partidos'),
       (12.9,15.9,'2. CÓMO SALE','Así empezó el 1-0 a Palmeiras'), (16.1,18.9,'EN CORTO','Solo 1 de 3 pases del portero fue largo'), (19.1,21.1,'POR IZQUIERDA','El central busca a Quiñónez'),
       (21.3,24.2,'3. CÓMO ATACA','Quiñónez toca y sigue corriendo'), (24.4,25.8,'PASE AL ÁREA','¿Quién llega?'), (25.95,28.5,'1-0','Villamil, desde el medio campo'),
       (28.8,31.5,'¿Y SI LO APRIETAN?','Palmeiras tapa la salida corta'), (31.7,34.2,'LA MANDA LARGA','Domínguez salta la presión'), (34.4,37.7,'AHORA POR DERECHA','Ramírez corre y la mete al área'), (37.95,40.2,'3-0','Otra vez llega Villamil'),
       (40.9,43.7,'4. ¿Y EN TIGRES?','Línea de 4 en su primer amistoso'), (43.9,46.8,'UNA OPCIÓN','Baja un contención y salen 3'), (47.0,50.0,'POR FUERA','Mauro toca y sigue corriendo'), (50.2,53.2,'EL RETO','Que Mauro ponga ese pase'), (53.4,55.9,'ASÍ LO IMAGINAMOS','Falta verlo en la cancha'), (56.3,FIN+1,'9 DE ENERO VS SANTOS','Sigue a Brunetta')]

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
        for x, y in (('Movimientos aproximados', 0), ('Datos: FotMob' if t < 40.6 else 'Once: Milenio y Telediario', 1)):
            im = titulo(x, '700-normal', 27, (222,242,216), 0); pega(L, im, (17+im.width/2, 1063-im.width/2)[y], Y0+34, v)
    esc = lambda y: (.93+.12*(105-y)/105)*(1+.55*(s-1))
    def lineas(d):
        for a, b in ZONA:
            v = visible(t, a, b)
            if v > .01: d.polygon([X2(pant(p, t)) for p in ((24,88.5),(44,88.5),(44,99.5),(24,99.5))], fill=(255,255,255,int(62*v)))
        for ns, a, z in UNE:
            v = 1-suave((t-z+.4)/.4); u = suave((t-a)/.8)*(len(ns)-1)
            if t > a and v > .01:
                P = [np.array(pant(KEY[n](t), t)) for n in ns]; i = int(min(u, len(ns)-2)); Q = P[:i+1]+[P[i]+(P[i+1]-P[i])*(u-i)]
                d.line([X2(p) for p in Q], fill=(255,255,255,int(255*v)), width=15, joint='curve')
        for n, a, b, c in ESTELA:                       # carrera: punteada
            v = visible(t, a, c, .4); f = min(t, b)
            if t > a and v > .01:
                P = [np.array(pant(KEY[n](q), t)) for q in np.linspace(a, f, 60)]; ac = 0
                for p, q in zip(P, P[1:]):
                    l = np.hypot(*(q-p)); 
                    if ac % 34 < 19: d.line([X2(p), X2(q)], fill=(ORO if n == 'MV' else BLANCO)+(int(235*v),), width=11)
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
        p = c(t); v = max(visible(t, a+.05*i, b, .5) if t > a+.05*i else 0 for a, b in RSALE)
        if v > .01: pz.append((p[1], p, NEGRO if i == 0 else ROJO, None, False, v, .6+.4*v))
    for i, n in enumerate(F4):
        p = KEY[n](t); g = sale((t-.15-.055*i)/.45); ca, cb = suave((t-9.4-.06*i)/.5), suave((t-40.6-.06*i)/.5)
        giro = min(abs(np.cos(u*np.pi)) if 0 < u < 1 else 1 for u in (ca, cb)); T = cb > .5; nom = (TIG if T else LDU if ca > .5 else N4)[n]
        if T and t > 47.0: nom = nom.split(' o ')[0] if t < 56.6 else nom
        oro = n == 'MV' and any(h == n and x <= t <= y for h, x, y in HALO)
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
