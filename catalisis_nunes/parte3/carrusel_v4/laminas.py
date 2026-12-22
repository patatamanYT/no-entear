"""Parte 3 con el diseño de catálisis (partes 1 y 2). Correr desde catalisis_nunes/:
   python parte3/carrusel_v4/laminas.py <carpeta_con_los_originales>
De los originales solo se recortan fotos y clips. No se modifican."""
import os
import subprocess
import sys
import tempfile
sys.path.insert(0, 'carrusel')
from estilo import Lamina, C, MONO, plt, FancyBboxPatch   # noqa: E402
from PIL import Image, ImageDraw                          # noqa: E402

ORI, OUT, TMP = sys.argv[1], os.path.dirname(os.path.abspath(__file__)), os.environ.get('CAPAS') or tempfile.mkdtemp()
AZUL, NARANJA, GRIS, TXT = '#2f6fd0', '#e0603c', '#b9b2a6', '#4a463f'
PT = 1080 / 9 / 72
X0, X1 = 64, 1016
W = X1 - X0


class S(Lamina):
    """Lámina en pixeles de 1080×1350, medidos desde arriba."""
    def __init__(self, enc, n):
        super().__init__(enc, f'{n}/16')
        self.pegar = []

    def t(self, x, y, s, px, peso='normal', c=C.INK, ha='left', **k):
        return self.fig.text(x / 1080, 1 - y / 1350, s, fontsize=px / PT, fontweight=peso, color=c, ha=ha,
                             va='baseline', **k)

    def caja_px(self, x, y, w, h, borde=C.PANEL_EDGE, relleno=C.PANEL, r=14, lw=1.4):
        self.fig.add_artist(FancyBboxPatch(
            (x / 1080, 1 - (y + h) / 1350), w / 1080, h / 1350, transform=self.fig.transFigure,
            boxstyle=f'round,pad=0,rounding_size={r / 1080}', mutation_aspect=.8, facecolor=relleno,
            edgecolor=borde, linewidth=lw))

    def linea(self, y):
        self.fig.add_artist(plt.Line2D([X0 / 1080, X1 / 1080], [1 - y / 1350] * 2, color='#d9d3c8', lw=1.2))

    def barra(self, x, y, w, frac, c, h=30):
        self.caja_px(x, y - h / 2, w, h, relleno='#e9e4da', borde='none', r=6)
        self.caja_px(x, y - h / 2, w * frac, h, relleno=c, borde='none', r=6)

    def tit(self, a, b, y=172, px=78):
        self.t(X0 - 4, y, a, px, 'heavy')
        self.t(X0 - 4, y + px * 1.12, b, px, 'heavy')

    def sub(self, a, b, y=332):
        self.t(X0, y, a, 29, 'medium')
        self.t(X0, y + 38, b, 25, c=C.INK_SUB)

    def esc(self, eq, x, y, pt=30):
        self.escudo(eq, x / 1080, 1 - y / 1350, pt)

    def cierre(self, l1, cuerpo, color='azul', y=1094):
        b, f = C.COLORES[color]
        self.caja_px(X0, y, W, 76 + 36 * len(cuerpo), b, f, lw=1.8)
        self.t(X0 + 28, y + 46, l1, 28, 'heavy')
        for i, s in enumerate(cuerpo):
            self.t(X0 + 28, y + 84 + 35 * i, s, 25, c=TXT)

    def notas(self, *ls):
        for i, s in enumerate(ls):
            self.t(X0, 1290 + 27 * i, s, 18.5, c='#7a756c', family=MONO)

    def credito(self, y, s):
        self.t(X0, y, s, 18.5, c='#7a756c', family=MONO)

    def jugador(self, k, nombre, club, eq):
        self.pegar.append((k, X0, 100, 190))
        self.t(284, 190, nombre, 58, 'heavy')
        if eq:
            self.esc(eq, 306, 238, 26)
        else:
            self.pegar.append(('idv', 284, 212, 52))
        self.t(348, 247, club, 28, c=TXT)

    def trio(self, y, datos):
        w = (W - 32) / 3
        for i, (n, a) in enumerate(datos):
            x = X0 + i * (w + 16)
            self.caja_px(x, y, w, 158)
            self.t(x + w / 2, y + 78, n, 62, 'heavy', AZUL, 'center')
            for j, l in enumerate(a.split('\n')):
                self.t(x + w / 2, y + 114 + 27 * j, l, 23, c=TXT, ha='center')

    def fin(self, n, final=False):
        p = f'{TMP}/{n}.png'
        self.revisar()
        plt.savefig(p, dpi=self.fig.dpi, facecolor=C.BG)
        plt.close(self.fig)
        im = Image.open(p).convert('RGB').resize((1080, 1350), Image.LANCZOS)
        for k, x, y, lado in self.pegar:
            f = FOTOS[k].resize((lado, lado), Image.LANCZOS)
            im.paste(f, (x, y), None if k == 'idv' else mascara(lado, lado, 20 * lado // 190 + 4))
        im.save(f'{OUT}/{n}.png' if final else p)
        print('ok', n)


def mascara(w, h, r):
    m = Image.new('L', (w * 4, h * 4))
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w * 4 - 1, h * 4 - 1), r * 4, fill=255)
    return m.resize((w, h), Image.LANCZOS)


def cuadro(f, seg):
    p = f'{TMP}/c.png'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(seg), '-i', f'{ORI}/{f}', '-frames:v', '1', p], check=True)
    return Image.open(p).convert('RGB').copy()


FOTOS = {}
for k, im in (('loor', cuadro('04.mp4', .5)), ('eche', cuadro('05.mp4', .5)), ('duarte', cuadro('07.mp4', .5)),
              ('eder', Image.open(f'{ORI}/06.png').convert('RGB'))):
    FOTOS[k] = im.crop((67, 149, 263, 345))
    if k == 'loor':
        FOTOS['idv'] = im.crop((296, 258, 350, 312))

for _k in ('garza', 'mauro'):      # retratos de FotMob
    _p = Image.open(f'parte3/carrusel_v4/{_k}.png').convert('RGBA').resize((196, 196), Image.LANCZOS)
    _f = Image.new('RGBA', (196, 196), '#12305c'); _f.alpha_composite(_p); FOTOS[_k] = _f.convert('RGB')
_n = 'parte3/carrusel_v4/nevarez.png'
if os.path.exists(_n):      # retrato de FotMob sobre fondo verde, como los demás
    _p = Image.open(_n).convert('RGBA').resize((196, 196), Image.LANCZOS)
    FOTOS['nev'] = Image.new('RGBA', (196, 196), '#1f3d2c')
    FOTOS['nev'].alpha_composite(_p)
    FOTOS['nev'] = FOTOS['nev'].convert('RGB')
else:
    FOTOS['nev'] = Image.new('RGB', (196, 196), '#1f3d2c')


def video(n, caja, y, hasta, b=False, audio=False, cola=5.5):
    """Clip recortado del original (primeros `hasta` s) sobre la lámina n_a; luego funde a n_b."""
    cx, cy, w, h = caja
    mascara(w, h, 22).save(f'{TMP}/m.png')
    fija = ['-loop', '1', '-framerate', '30']
    f = (f'[1:v]trim=0:{hasta},setpts=PTS-STARTPTS,crop={w}:{h}:{cx}:{cy},format=rgba[c];[2:v]format=gray[m];'
         f'[c][m]alphamerge[k];[0:v][k]overlay={X0}:{y}:shortest=1,fps=30,format=yuv420p,settb=AVTB[a]')
    ent = [*fija, '-t', str(hasta), '-i', f'{TMP}/{n}_a.png', '-i', f'{ORI}/{n}.mp4', *fija, '-t', str(hasta), '-i', f'{TMP}/m.png']
    if b:
        ent += [*fija, '-t', str(cola + .4), '-i', f'{TMP}/{n}_b.png']
        f += f';[3:v]fps=30,format=yuv420p,settb=AVTB[b];[a][b]xfade=transition=fade:duration=0.4:offset={hasta - .4:.2f}[v]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ent, '-filter_complex', f, '-map', '[v]' if b else '[a]',
                    *(['-map', '1:a', '-c:a', 'copy'] if audio else ['-an']), '-c:v', 'libx264', '-crf', '17',
                    '-pix_fmt', 'yuv420p', '-movflags', '+faststart', f'{OUT}/{n}.mp4'], check=True)
    print('ok video', n)


# 1 · Portada
s = S('ESPECIAL NUNES · 3 DE 4', 1)
s.tit('¿A quién debería', 'fichar Tigres?', y=180, px=82)
s.esc('UANL', 962, 196, 84)
for x, n, a, b in ((X0, '5', 'opciones para', 'los laterales'), (560, '2', 'bandas: izquierda', 'y derecha')):
    s.t(x, 1108, n, 82, 'heavy')
    s.t(x + 66, 1077, a, 25, 'medium')
    s.t(x + 66, 1108, b, 25, 'medium')
s.linea(1150)
s.t(X0, 1210, '¿Cuánto valen?', 34, 'heavy')
s.t(X1, 1210, 'Desliza →', 34, 'heavy', AZUL, 'right')
s.notas('Video de @clubtigres · Foto vía ABC Noticias')
s.fin('01_a')

# 4 · Loor
P = ('loor', 'Layan Loor', 'Independiente del Valle · 25 años', None)
s = S('ECUADOR · LIGAPRO 2026', 6)
s.jugador(*P)
for i, (n, a) in enumerate((('45', 'pases para tiro'), ('15', 'ocasiones claras\ncreadas'), ('5', 'asistencias'))):
    y = 320 + i * 246
    s.caja_px(664, y, 352, 228)
    s.t(694, y + 112, n, 88, 'heavy', AZUL)
    for j, l in enumerate(a.split('\n')):
        s.t(694, y + 154 + 34 * j, l, 28, 'medium')
s.credito(1072, 'Archivo · Universidad Católica · @independientedelvalle')
s.cierre('En Ecuador, nadie creó más en su puesto.',
         ['Por 90 minutos, entre laterales y carrileros izquierdos', 'con 900 minutos o más.'])
s.notas('Datos: FotMob · LigaPro 2026 · 1,835 minutos')
s.fin('04_a')
s = S('ECUADOR · LIGAPRO 2026', 6)
s.jugador(*P)
s.tit('El líder en', 'pases para tiro', 392, 74)
s.t(X0, 540, 'Con 2.21 por 90 minutos, fue primero entre 24 laterales', 29, 'medium')
s.t(X0, 578, 'y carrileros izquierdos de Ecuador (900 minutos o más).', 29, 'medium')
s.trio(640, (('45', 'pases para tiro'), ('15', 'ocasiones claras\ncreadas'), ('5', 'asistencias')))
s.caja_px(X0, 826, W, 200)
s.t(94, 886, 'También en 2025', 31, 'heavy')
s.t(94, 934, 'El año pasado dio otras 5 asistencias.', 27, c=TXT)
s.t(94, 976, 'Sus números de 2026 son en 1,835 minutos de liga.', 27, c=TXT)
s.cierre('Nuestra primera llamada sería por Loor.',
         ['Falta confirmar si puede salir y cuánto de lo que genera', 'viene de jugadas a balón parado.'])
s.notas('Datos: FotMob · LigaPro 2025 y 2026 · Foto: FotMob')
s.fin('04_b')

# 5 · Echeverría
P = ('eche', 'Emmanuel Echeverría', 'Santos Laguna · 23 años', 'Santos Laguna')
s = S('MÉXICO · SANTOS LAGUNA', 8)
s.jugador(*P)
s.credito(974, 'Archivo · Santos vs. Rayados · Clausura 2026 · @arcangel.rap')
s.t(X0, 1052, '10 centros acabaron en tiro', 44, 'heavy')
s.cierre('Todos fueron en jugada abierta, en el Apertura.', ['Dos de sus centros encontraron a Bullaude', 'contra Tigres, en la jornada 6.'])
s.notas('Datos: ESPN · Apertura 2026 · 854 minutos')
s.fin('05_a')
s = S('MÉXICO · SANTOS LAGUNA', 8)
s.jugador(*P)
s.tit('Dos centros que', 'Tigres ya sufrió', 392, 74)
s.t(X0, 540, 'En la jornada 6, Echeverría entró al minuto 69.', 29, 'medium')
s.t(X0, 578, 'Ya en la compensación encontró dos veces a Bullaude.', 29, 'medium')
for y, m, a in ((640, '90+2’', 'Bullaude cabeceó y Nahuel atajó.'), (800, '90+6’', 'La defensa bloqueó el remate.')):
    s.caja_px(X0, y, W, 140)
    s.t(94, y + 90, m, 56, 'heavy', AZUL)
    s.t(330, y + 82, a, 32, 'heavy')
s.t(X0, 1010, 'Pases para tiro en el torneo: 13 según FotMob y 14 según ESPN.', 24, c=C.INK_SUB)
s.cierre('Nuestra primera opción de Liga MX por izquierda.',
         ['Creó ocasiones en siete partidos. Según ESPN, diez centros', 'suyos acabaron en tiro en jugada abierta.'])
s.notas('Datos: FotMob y ESPN · Apertura 2026 · Fase regular', 'Foto: FotMob · Escudo: Wikipedia')
s.fin('05_b')

# 7 · Duarte
P = ('duarte', 'Anderson Duarte', 'Atlético San Luis · 22 años', 'Atlético San Luis')
s = S('MÉXICO · ATLÉTICO SAN LUIS', 10)
s.jugador(*P)
s.credito(890, 'Archivo · Mazatlán FC · @mazatlanfc')
s.trio(918, (('15', 'pases para tiro'), ('14', 'en jugada abierta'), ('2', 'asistencias')))
s.cierre('En San Luis, solo uno salió de un tiro de esquina.',
         ['Su facilidad para desbordar nos gusta', 'para jugar con tres centrales.'])
s.notas('Datos: ESPN y FotMob · Apertura 2026 · 1,002 minutos')
s.fin('07_a')
s = S('MÉXICO · ATLÉTICO SAN LUIS', 10)
s.jugador(*P)
s.tit('Si Nunes juega con', 'tres centrales…', 392, 74)
s.t(X0, 540, 'Duarte sería nuestra elección como carrilero.', 29, 'medium')
s.t(X0, 578, 'Creó ocasiones en 11 de sus 16 partidos.', 29, 'medium')
s.caja_px(X0, 640, W, 380)
s.t(94, 700, '14 de sus 15 pases para tiro', 34, 'heavy')
s.t(94, 740, 'llegaron en jugada abierta. El otro nació de un córner.', 26, c=TXT)
for k in range(15):
    s.caja_px(94 + k * 59.6, 780, 50, 110, relleno=AZUL if k < 14 else GRIS, borde='none', r=8)
s.t(94, 966, 'Sus dos asistencias fueron centros en jugada abierta.', 26, c=TXT)
s.cierre('¿Cómo defendería en una línea de cuatro?',
         ['Lo superaron en regate 24 veces en 1,002 minutos. Queda por', 'ver cómo responde sin un tercer central que lo cubra.'], 'naranja')
s.notas('Datos: FotMob y ESPN · Apertura 2026 · Fase regular', 'Foto: FotMob · Escudo: Wikipedia')
s.fin('07_b')

# ── Radares ──
import numpy as np        # noqa: E402
import pandas as pd       # noqa: E402
EJES = [('pases_clave', 'Pases\npara tiro', 67.5), ('centros_precisos', 'Centros\nprecisos', 22.5), ('regates_exitosos', 'Regates\nexitosos', -22.5),
        ('toques_area_rival', 'Toques en el\nárea rival', -67.5), ('intercepciones', 'Intercepciones', -112.5), ('recuperaciones', 'Recuperaciones', -157.5),
        ('entradas', 'Entradas', 157.5), ('duelos_ganados', 'Duelos\nganados', 112.5)]
j = pd.read_csv('datos/jugadores_apertura2026.csv')
LIGA = j[j.posicion.isin(['LB', 'LWB', 'RB', 'RWB']) & (j.minutos >= 600)]


def tasa(d, c):
    d = d[d[c].notna()]
    return d[c].sum() / d.minutos.sum() * 90


def pct(v, c):
    """% de laterales y carrileros de las dos bandas (600+ min) a los que supera v; los empates cuentan medio."""
    x = (LIGA[c] / LIGA.minutos * 90).dropna()
    assert len(x) in (33, 34)
    return 100 * ((x < v - 1e-9).sum() + .5 * (abs(x - v) <= 1e-9).sum()) / len(x)


def perfil(nombres):
    if isinstance(nombres, dict):
        return [pct(nombres[c], c) for c, _, _ in EJES]
    d = j[j.jugador.isin(nombres)]
    assert len(d) == len(nombres), nombres
    return [pct(tasa(d, c), c) for c, _, _ in EJES]


TIG = perfil(['Jesús Garza', 'Mauro Laínez', 'Vladimir Loroña', 'Francisco Reyes'])
# Promedio simple por 90 min de los laterales de la liga (600+ min), y a cuántos supera ese promedio en cada dato
PROM = {c: (LIGA[c] / LIGA.minutos * 90).dropna().mean() for c, _, _ in EJES}
P50 = [pct(PROM[c], c) for c, _, _ in EJES]
print('promedio liga', {c: round(v, 2) for c, v in PROM.items()}, [round(v) for v in P50])
CX, CY, R = 540, 762, 222


def punto(v, ang):
    a = np.radians(ang)
    return CX + R * v / 100 * np.cos(a), CY - R * v / 100 * np.sin(a)


def radar(s, V, TG, na, ng, ca=AZUL, cg=NARANJA, nums=None):
    """nums: textos (V, TG) por eje; sin él se escribe el % de laterales que supera cada uno."""
    print(na, [round(v) for v in V], '|', ng, [round(v) for v in TG], 'gana en', sum(a > b for a, b in zip(V, TG)))
    for x, c, tx in ((X0 + 8, ca, na), (X0 + 62 + 15.5 * len(na), cg, ng)):
        s.fig.add_artist(plt.Line2D([x / 1080], [1 - 407 / 1350], marker='o', ms=10, color=c, ls=''))
        s.t(x + 20, 416, tx, 26, 'bold')
    s.caja_px(X0, 440, W, 632)
    s.t(94, 484, 'DEFENSA', 21, 'bold', '#7a756c', family=MONO)
    s.t(986, 484, 'ATAQUE', 21, 'bold', '#7a756c', 'right', family=MONO)
    ax = s.fig.add_axes([0, 0, 1, 1], zorder=5)
    ax.set_xlim(0, 1080); ax.set_ylim(1350, 0); ax.axis('off'); ax.patch.set_alpha(0)
    ang = [a for _, _, a in EJES]
    cierra = lambda q: ([p[0] for p in q] + [q[0][0]], [p[1] for p in q] + [q[0][1]])
    for rs, est, cc in (([100] * 8, '-', '#cfc8bb'), (P50, (0, (3, 2)), '#5d584f')):      # punteada = promedio de la liga
        ax.plot(*cierra([punto(r, a) for r, a in zip(rs, ang)]), color=cc, lw=1.8, ls=est)
    if cg == NARANJA:
        s.esc('Liga MX', 112, 1034, 22)
        ax.plot([142, 178], [1036, 1036], color='#7a756c', lw=2, ls=(0, (3, 2)))
        s.t(188, 1043, 'Promedio de laterales', 21, 'bold', '#5d584f')
    for a in ang:
        ax.plot([CX, punto(100, a)[0]], [CY, punto(100, a)[1]], color='#e3ddd1', lw=1.2)
    for vals, c, al, lw in ((TG, cg, .14, 2.4), (V, ca, .2, 3)):
        q = [punto(v, a) for v, a in zip(vals, ang)]
        ax.fill(*cierra(q), color=c, alpha=al, lw=0)
        ax.plot(*cierra(q), color=c, lw=lw, solid_joinstyle='round')
        ax.scatter(*zip(*q), s=62, color=c, edgecolor='white', lw=1.6, zorder=6)
    tv, tg = nums or ([f'{v:.0f}' for v in V], [f'{g:.0f}' for g in TG])
    for (c, et, a), v, g in zip(EJES, tv, tg):
        x, y = punto(100, a)
        der = np.cos(np.radians(a)) > 0
        x += 26 if der else -26
        li = et.split('\n')
        arriba, lado = np.sin(np.radians(a)) > 0, abs(np.cos(np.radians(a))) > .5
        y0 = y - (20 + 28 * (len(li) - 1) + (0 if lado else 22)) if arriba or lado else y + 6
        ha = 'left' if der else 'right'
        for i, l in enumerate(li):
            s.t(x, y0 + 27 * i, l, 24, 'bold', ha=ha)
        yn = y0 + 27 * len(li) + 14
        s.t(x, yn, v, 42, 'heavy', ca, ha)
        dx = 27 * len(v.replace('.', '')) + 12 * v.count('.') + 20
        s.t(x + (dx if der else -dx), yn, g, 27, 'bold', cg, ha)


# 2 · Por qué los laterales: cada posición de Tigres contra la misma posición de los otros equipos
s = S('TIGRES · EL PORQUÉ', 2)
s.tit('La mayor área de', 'oportunidad: laterales', 172, 78)
s.sub('Pases para tiro de cada posición, contra los demás equipos', 'Cada punto es un equipo de la Liga MX, del peor al mejor')
un = j[~j.equipo.str.contains('/')]                       # fuera los que jugaron en dos equipos
s.t(330, 432, '← generan menos', 21, 'bold', '#7a756c', family=MONO)
s.t(850, 432, 'más →', 21, 'bold', '#7a756c', 'right', family=MONO)
for i, (g, pos) in enumerate((('Centrales', ['CB']), ('Mediapuntas', ['AM']), ('Medios', ['DM', 'CM']), ('Extremos', ['LW', 'RW', 'LM', 'RM']),
                              ('Delanteros', ['ST', 'FW']), ('Laterales', ['LB', 'LWB', 'RB', 'RWB']))):
    d = un[un.posicion.isin(pos) & un.pases_clave.notna()].groupby('equipo')[['pases_clave', 'minutos']].sum()
    v = d.pases_clave / d.minutos * 90
    t = v[[k for k in v.index if 'UANL' in k][0]]
    lug, n = int((v > t + 1e-9).sum()) + 1, len(v)
    print(g, lug, 'de', n, round(t, 2), 'mediana del resto', round(v[~v.index.str.contains('UANL')].median(), 2))
    y, ult = 478 + i * 66, g == 'Laterales'
    if ult:
        s.caja_px(X0 - 8, y - 33, W + 16, 66, NARANJA, C.COLORES['naranja'][1], lw=1.8)
    s.t(X0 + 10, y + 10, g, 28, 'heavy' if ult else 'bold')
    ax = s.fig.add_axes([0, 0, 1, 1], zorder=5)
    ax.set_xlim(0, 1080); ax.set_ylim(1350, 0); ax.axis('off'); ax.patch.set_alpha(0)
    xs = [336 + 508 * k / (n - 1) for k in range(n)]
    ax.scatter(xs, [y] * n, s=62, color='#cfc8bb', lw=0)
    ax.scatter([xs[n - lug]], [y], s=330, color=NARANJA if ult else '#16151a', edgecolor='white', lw=1.6)
    s.t(1006, y + 10, f'{lug} de {n}', 28, 'heavy', NARANJA if ult else C.INK, 'right')
lat = un[un.equipo.str.contains('UANL') & un.posicion.isin(['LB', 'LWB', 'RB', 'RWB'])]
print('laterales', len(lat), lat.minutos.sum(), lat.goles.sum(), lat.asistencias.sum())
assert lat.minutos.sum() == 2775 and lat.goles.sum() == 0 and lat.asistencias.sum() == 0
w = (W - 32) / 3
for i, (n, a) in enumerate((('0.49', 'pases para tiro por 90 min.\nPromedio: 1.01'), ('0.16', 'centros precisos por 90 min.\nPromedio: 0.65'),
                            ('0', 'goles y 0 asistencias\nen 2,775 minutos'))):
    x = X0 + i * (w + 16)
    s.caja_px(x, 880, w, 186)
    s.t(x + w / 2, 956, n, 66, 'heavy', NARANJA, 'center')
    for k, l in enumerate(a.split('\n')):
        s.t(x + w / 2, 1000 + 30 * k, l, 21.5, c=TXT, ha='center')
s.cierre('Son los que menos generan de la liga.', ['Defender no es el problema: son segundos en duelos ganados.', 'Buscaríamos laterales que también ayuden en ataque.'])
s.notas('FotMob · Apertura 2026, fase regular · Garza, Laínez, Loroña, Reyes', 'Tigres: punto grande · No todos los equipos usan cada posición')
s.fin('02', True)

# 3 · Los laterales en los equipos de Nunes
s = S('NUNES · SUS LATERALES', 3)
s.tit('Con Nunes, los', 'laterales sí atacan', 172, 78)
s.sub('Pases para tiro de los laterales de cada equipo', 'Por cada 90 minutos en su liga')
LAT = ['LB', 'LWB', 'RB', 'RWB']
FILAS = (('Athletico', 'Athletico 2019', 'jugadores_athletico_2019', 'Dirigió 30 de 38 partidos', AZUL),
         ('LDU Quito', 'LDU 2025', 'jugadores_ldu_2025', 'Dirigió 24 de 40 partidos', AZUL),
         ('UANL', 'Tigres, Apertura 2026', None, 'Antes de Nunes', NARANJA))
for i, (eq, a, arch, m, c) in enumerate(FILAS):
    d = pd.read_csv(f'datos/{arch}.csv') if arch else un[un.equipo.str.contains('UANL')]
    d = d[d.posicion.isin(LAT)]
    v, g, asi = d.pases_clave.sum() / d.minutos.sum() * 90, int(d.goles.sum()), int(d.asistencias.sum())
    print(a, len(d), d.minutos.sum(), round(v, 3), g, asi)
    y = 408 + i * 180
    s.caja_px(X0, y, W, 164)
    s.esc(eq, 122, y + 60, 40)
    s.t(178, y + 54, a, 32, 'heavy')
    s.t(178, y + 89, f"{m} · {g} {'gol' if g == 1 else 'goles'} y {asi} asistencias", 23, c=C.INK_SUB)
    s.t(980, y + 76, f'{v:.2f}', 50, 'heavy', c, 'right')
    s.barra(94, y + 130, 886, v / 1.6, c, 20)
s.t(X0, 984, 'Madson, lateral derecho de Athletico, metió 5 goles en 2019.', 26, 'medium')
s.t(X0, 1022, 'José Quintero, lateral derecho de LDU, dio 6 asistencias en 2025.', 26, 'medium')
s.t(X0, 1060, 'Son ligas distintas: es una referencia, no una comparación exacta.', 23, c=C.INK_SUB)
s.cierre('Eso es lo que hoy no tiene Tigres.', ['Sus laterales generan poco más de un tercio de lo que', 'daban aquellos. Para jugar así, Nunes necesita otro perfil.'])
s.notas('Datos: FotMob · Temporadas completas, con y sin Nunes', 'Solo jugadores registrados como laterales · Escudos: Wikipedia')
s.fin('03', True)

# 4 · El problema
s = S('TIGRES · EL PROBLEMA', 4)
s.tit('Defienden, pero', 'casi no generan', 172, 78)
s.t(X0, 332, 'Sus laterales contra el promedio de la Liga MX', 29, 'medium')
s.t(X0, 370, 'Promedio por cada 90 minutos', 25, c=C.INK_SUB)
D4 = j[j.jugador.isin(['Jesús Garza', 'Mauro Laínez', 'Vladimir Loroña', 'Francisco Reyes'])]
N4 = ([f'{tasa(D4, c):.2f}' for c, _, _ in EJES], [f'{PROM[c]:.2f}' for c, _, _ in EJES])
print('lamina 4', N4)
radar(s, TIG, P50, 'Laterales de Tigres¹', 'Promedio Liga MX', NARANJA, '#5d584f', N4)
s.esc('Liga MX', 728, 407, 32)
s.cierre('Menos de la mitad de pases para tiro.', ['Y una cuarta parte de los centros precisos del promedio.', 'En defensa sí cumplen: ganan más duelos que el promedio.'])
s.notas('¹ Garza, Laínez, Loroña y Reyes, en conjunto. Farfán sigue lesionado.', 'FotMob · Apertura 2026, fase regular · Liga: laterales con 600+ min')
s.fin('04', True)

# 5 · Mauro y Garza: calificación promedio de FotMob en Liga MX, temporada pasada contra esta
s = S('TIGRES · LOS TITULARES', 5)
s.tit('Mauro sorprendió,', 'Chuy bajó')
s.sub('Los dos laterales que más jugaron en Tigres', 'Calificación promedio de FotMob en Liga MX')
VERDE = '#1a8447'
w = (W - 24) / 2
for i, (k, nom, rol, a, b, c, filas, comp, ctx) in enumerate((
        ('mauro', 'Mauro\nLaínez', 'Izquierda', '6.52', '6.93', VERDE, ('68%', '10'), '7% menos que el promedio', ('Llegó como extremo', 'y acabó de titular')),
        ('garza', 'Chuy\nGarza', 'Derecha', '7.05', '6.71', NARANJA, ('47%', '19'), '56% más que el promedio', ('Golpe en el pie derecho', 'en septiembre')))):
    x = X0 + i * (w + 24)
    s.caja_px(x, 400, w, 662)
    s.pegar.append((k, int(x + 24), 424, 150))
    n1, n2 = nom.split('\n')
    s.t(x + 194, 470, n1, 38, 'heavy'); s.t(x + 194, 513, n2, 38, 'heavy')
    s.t(x + 194, 553, rol, 25, c=TXT)
    s.t(x + 26, 668, a, 44, 'bold', '#7a756c')
    s.t(x + 146, 666, '→', 40, 'bold', '#7a756c')
    s.t(x + 208, 674, b, 78, 'heavy', c)
    s.t(x + 26, 708, '2025-26', 21, c='#7a756c'); s.t(x + 212, 708, 'Apertura 2026', 21, c='#7a756c')
    for y in (736, 834, 956):
        s.fig.add_artist(plt.Line2D([(x + 24) / 1080, (x + w - 24) / 1080], [1 - y / 1350] * 2, color='#e3ddd1', lw=1.2))
    s.t(x + 26, 802, filas[0], 46, 'heavy', c); s.t(x + w - 26, 799, 'duelos ganados', 25, 'medium', TXT, 'right')
    s.t(x + 26, 912, filas[1], 46, 'heavy', c); s.t(x + w - 26, 886, 'veces regateado', 25, 'medium', TXT, 'right')
    s.t(x + w - 26, 924, comp, 23, 'bold', c, 'right')
    s.t(x + 26, 1002, ctx[0], 26, 'bold'); s.t(x + 26, 1035, ctx[1], 26, 'bold')
s.cierre('Pero ninguno de los dos genera mucho.', ['Juntos dieron 10 pases para tiro en 2,060 minutos.', 'Por eso buscaríamos laterales que también ataquen.'])
s.notas('Mauro: 966 min; 2025-26 en Mazatlán · Garza: 1,094 min', 'Promedio: 35 laterales de Liga MX, por 90 min · FotMob, ABC Noticias')
s.fin('05', True)

PIE = ('Promedio por 90 min · Dibujo: lugar entre los de Liga MX, 600+ min', 'FotMob · Apertura 2026, fase regular · Foto: FotMob')
textos = lambda q: [f'{q[c] if isinstance(q, dict) else tasa(j[j.jugador == q], c):.2f}' for c, _, _ in EJES]
LOOR = dict(pases_clave=45, centros_precisos=43, regates_exitosos=12, toques_area_rival=28, intercepciones=23, recuperaciones=91,
            entradas=22, duelos_ganados=60)      # FotMob, Serie A de Ecuador 2026, 1,835 min
LOOR = {k: v / 1835 * 90 for k, v in LOOR.items()}
TI = 'Laterales de Tigres, las dos bandas'
sys.path.insert(0, 'parte3')
from encaje import T as ENC      # calificación de encaje: fórmula y pesos en parte3/encaje.py
for n, arch, enc, foto, nombre, club, eq, V, TG, na, ng, tit, l1, cuerpo, col, pie in (
    (7, '07', 'IZQUIERDA · NUESTRA ELECCIÓN', 'loor', 'Layan Loor', 'Independiente del Valle · 25 años', None, perfil(LOOR), TIG, 'Loor', TI,
     'El que más genera de todos', 'Disputa pocos duelos, pero gana el 57%.', ['Y solo lo superaron 11 veces en regate en toda la liga.', 'Ojo: sus números son de la liga de Ecuador.'], 'azul',
     ('Promedio por 90 min · Dibujo: lugar entre los de Liga MX, 600+ min', 'FotMob · Loor: Ecuador 2026, 1,835 min · Tigres: Apertura 2026')),
    (9, '09', 'IZQUIERDA · LIGA MX', 'eche', 'Emmanuel Echeverría', 'Santos Laguna · 23 años', 'Santos Laguna', perfil(['Emmanuel Echeverría']), TIG, 'Echeverría', TI,
     'Genera, pero defiende menos', 'Le daría a Tigres lo que le falta en ataque.', ['A cambio, gana menos duelos y hace menos entradas que', 'los laterales que ya tiene.'], 'azul', PIE),
    (11, '11', 'IZQUIERDA · LIGA MX', 'duarte', 'Anderson Duarte', 'Atlético San Luis · 22 años', 'Atlético San Luis', perfil(['Anderson Duarte']), TIG, 'Duarte', TI,
     'Mucho ataque, con riesgo', 'Supera a los de Tigres en siete de ocho datos.', ['El riesgo: perdió más duelos de los que ganó. Disputa', 'muchos, pero solo se quedó con el 47%.'], 'azul', PIE),
    (12, '12', 'IZQUIERDA · LIGA MX', 'eder', 'Éder López', 'FC Juárez · 20 años', 'FC Juárez', perfil(['Eder López']), TIG, 'Éder', TI,
     'Promete, con pocos minutos', 'Ojo: solo jugó 349 minutos.', ['Y 4 de sus 7 pases para tiro fueron en un solo partido.', 'Es una apuesta a futuro, no una certeza.'], 'naranja', PIE),
    (13, '13', 'DERECHA · LIGA MX', 'nev', 'Francisco Nevárez', 'FC Juárez · 26 años', 'FC Juárez', perfil(['Francisco Nevárez']), TIG, 'Nevárez', TI,
     'Para competirle a Garza', 'Genera más del doble de pases para tiro.', ['1.38 por 90 minutos, contra 0.58 de Garza. En julio lo', 'quiso Cruz Azul, según El Futbolero.'], 'azul', PIE)):
    s = S(enc, n)
    s.jugador(foto, nombre, club, eq)
    s.t(X0 - 3, 368, tit, 54, 'heavy')
    s.caja_px(872, 268, 144, 150, AZUL, C.PANEL, lw=2.2)
    s.t(944, 299, 'ENCAJE', 20, 'bold', AZUL, 'center', family=MONO)
    s.t(944, 365, f'{ENC.nota["Eder López" if foto == "eder" else nombre]:.1f}', 62, 'heavy', AZUL, 'center')
    s.t(944, 401, 'de 10', 22, 'medium', TXT, 'center')
    nums = (textos(LOOR if foto == 'loor' else 'Eder López' if foto == 'eder' else nombre), N4[0])
    print(nombre, nums[0])
    radar(s, V, TG, na, ng, nums=nums)
    s.cierre(l1, cuerpo, col)
    s.notas(*pie)
    s.fin(arch, True)

# 14 · Encaje con Nunes
s = S('NUNES · EL ENCAJE', 14)
s.tit('¿Quién encaja', 'mejor con Nunes?')
s.sub('Nuestra calificación, del 1 al 10', 'Genera vale 40%, llega 20% y defiende 40%')
COLS = (('genera', 'Genera', 420), ('llega', 'Llega', 562), ('cuida', 'Defiende', 704))
CLUB = {'Layan Loor': ('loor', 'Loor', 'Izquierda'), 'Francisco Nevárez': ('nev', 'Nevárez', 'Derecha'), 'Anderson Duarte': ('duarte', 'Duarte', 'Izquierda'),
        'Emmanuel Echeverría': ('eche', 'Echeverría', 'Izquierda'), 'Eder López': ('eder', 'Éder López', 'Izquierda')}
for _, et, x in COLS:
    s.t(x, 414, et, 23, 'bold', TXT)
s.t(988, 414, 'Nota', 23, 'bold', TXT, 'right')
for i, (n, q) in enumerate(ENC.loc[list(CLUB)].sort_values('nota', ascending=False).iterrows()):
    k, a, lado = CLUB[n]
    y = 430 + i * 114
    s.caja_px(X0, y, W, 104, AZUL if i == 0 else C.PANEL_EDGE, C.PANEL, lw=2.4 if i == 0 else 1.4)
    s.pegar.append((k, 76, y + 10, 84))
    s.t(178, y + 49, a, 31, 'heavy'); s.t(178, y + 80, lado, 23, c=C.INK_SUB)
    for c, _, x in COLS:
        s.t(x, y + 46, f'{q[c] / 10:.1f}', 28, 'bold')
        s.barra(x, y + 72, 118, q[c] / 100, AZUL if i == 0 else GRIS, 14)
    s.t(988, y + 72, f'{q.nota:.1f}', 58, 'heavy', AZUL if i == 0 else C.INK, 'right')
s.t(X0, 1042, 'Hoy en Tigres, con la misma fórmula:', 25, c=TXT)
s.t(1012, 1042, f'Mauro {ENC.nota["Mauro Laínez"]:.1f}  ·  Chuy {ENC.nota["Jesús Garza"]:.1f}', 27, 'heavy', NARANJA, 'right')
s.cierre('Loor es el que mejor combina las dos cosas.', ['Pero sus datos son de Ecuador, y Éder solo jugó 349', 'minutos. Es una guía, no una garantía.'])
s.notas('Genera: pases para tiro y centros · Llega: regates y toques en el área', 'Defiende: % de duelos, regateado, intercepciones, recuperaciones')
s.fin('14', True)

# 11 · Valores
s = S('MERCADO · DÓLARES', 15)
s.tit('¿Cuánto', 'valen?')
s.sub('Valor de mercado estimado', 'En millones de dólares estadounidenses')
for i, (k, a, m, v) in enumerate((('nev', 'Francisco Nevárez', 'FC Juárez · Derecha', .82), ('loor', 'Layan Loor', 'Independiente del Valle · Izquierda', 1.04),
                                  ('eche', 'Emmanuel Echeverría', 'Santos Laguna · Izquierda', 1.39), ('duarte', 'Anderson Duarte', 'Atlético San Luis · Izquierda', 1.89),
                                  ('eder', 'Éder López', 'FC Juárez · Izquierda', 1.99))):
    y = 396 + i * 122
    s.caja_px(X0, y, W, 112)
    s.pegar.append((k, 74, y + 10, 92))
    s.t(188, y + 42, a, 30, 'heavy')
    s.t(188, y + 71, m, 22, c=C.INK_SUB)
    s.t(988, y + 60, f'{v:.2f}', 46, 'heavy', AZUL if i < 2 else C.INK, 'right')
    s.barra(188, y + 92, 800, v / 2, AZUL if i < 2 else GRIS, 16)
s.t(X0, 1034, 'Estimaciones de SciSports en FotMob, convertidas a dólares al tipo de', 23, c=C.INK_SUB)
s.t(X0, 1065, 'cambio del 1 de diciembre de 2026.', 23, c=C.INK_SUB)
s.cierre('Nevárez y Loor son los de menor valoración.',
         ['Uno por banda. Pero el precio de venta depende de la', 'negociación, y no conocemos los sueldos.'])
s.notas('Datos: SciSports · FotMob · Banco Central Europeo · 1 dic 2026', 'Fotos: FotMob')
s.fin('15', True)

# 12 · Cierre
s = S('TIGRES · NUESTRA ELECCIÓN', 16)
s.tit('Si solo llega uno,', '¿a quién eliges?')
for i, (k, a, m, ext) in enumerate((('loor', 'Layan Loor', 'El que más genera y casi no lo superan.', 1), ('eche', 'Emmanuel Echeverría', 'Genera y ya conoce la Liga MX.', 0),
                                    ('duarte', 'Anderson Duarte', 'Si Nunes quiere jugar con carrileros.', 1), ('eder', 'Éder López', 'Si hay tiempo para desarrollarlo.', 0),
                                    ('nev', 'Francisco Nevárez', 'Si la prioridad es la banda derecha.', 0))):
    y = 296 + i * 148
    if i == 0:
        s.caja_px(X0, y, W, 136, AZUL, C.PANEL, lw=2.4)
        s.t(988, y + 44, 'NUESTRA ELECCIÓN', 20, 'bold', AZUL, 'right', family=MONO)
    else:
        s.caja_px(X0, y, W, 136)
    s.pegar.append((k, 76, y + 12, 112))
    s.t(212, y + 45, a, 33, 'heavy')
    s.t(212, y + 81, m, 26, c=TXT)
    s.t(212, y + 115, 'Ocupa plaza de extranjero' if ext else 'No ocupa plaza de extranjero', 22, 'bold', NARANJA if ext else '#1a8447')
b, f = C.COLORES['azul']
s.caja_px(X0, 1056, W, 186, b, f, lw=1.8)
s.t(92, 1100, 'PRÓXIMAMENTE · CUARTA Y ÚLTIMA PARTE', 21, 'bold', AZUL, family=MONO)
s.t(92, 1154, 'Como aficionados de Tigres, ¿qué', 40, 'heavy')
s.t(92, 1205, 'podemos esperar de Tiago Nunes?', 40, 'heavy')
s.notas('Propuestas de catálisis · Parte 3 de 4 · Fotos: FotMob')
s.fin('16', True)
