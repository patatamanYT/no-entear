"""Parte 3 con el diseño de catálisis (partes 1 y 2). Correr desde catalisis_nunes/:
   python parte3/carrusel_v3/laminas.py <carpeta_con_los_originales>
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
        super().__init__(enc, f'{n}/9')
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
for x, n, a, b in ((X0, '4', 'opciones para', 'los laterales'), (560, '2', 'ligas: México', 'y Ecuador')):
    s.t(x, 1108, n, 82, 'heavy')
    s.t(x + 66, 1077, a, 25, 'medium')
    s.t(x + 66, 1108, b, 25, 'medium')
s.linea(1150)
s.t(X0, 1210, '¿Cuánto valen?', 34, 'heavy')
s.t(X1, 1210, 'Desliza →', 34, 'heavy', AZUL, 'right')
s.notas('Video de @clubtigres · Foto vía ABC Noticias')
s.fin('01_a')

# 2 · Prioridad
s = S('TIGRES · LA PRIORIDAD', 2)
s.tit('¿Otro extremo', 'o un lateral?')
s.sub('Pases que terminaron en tiro de un compañero', 'Por cada 90 minutos en el Apertura 2026')
for i, (a, m, v, c) in enumerate((('Diego Sánchez', 'Extremo · 849 minutos', 1.48, AZUL),
                                  ('Emi Gómez¹', 'Extremo · 830 minutos', 1.30, AZUL),
                                  ('Laterales izquierdos²', 'Tres jugadores · 1,681 minutos', .43, NARANJA))):
    y = 408 + i * 186
    s.caja_px(X0, y, W, 168)
    s.esc('UANL', 122, y + 62, 40)
    s.t(178, y + 57, a, 32, 'heavy')
    s.t(178, y + 92, m, 23, c=C.INK_SUB)
    s.t(980, y + 78, f'{v:.2f}', 50, 'heavy', c, 'right')
    s.barra(94, y + 132, 886, v / 1.6, c, 20)
s.t(X0, 1006, '¹ Emi jugó 351 minutos con Puebla y 479 con Tigres.', 23, c=C.INK_SUB)
s.t(X0, 1040, '² Laínez, Loroña y Reyes, en conjunto. Farfán sigue lesionado.', 23, c=C.INK_SUB)
s.cierre('Primero reforzaríamos el lateral izquierdo.',
         ['Diego y Emi ya generan ocasiones por la banda. Buscaríamos', 'un lateral que los acompañe en ataque.'])
s.notas('Datos: FotMob · Liga MX · Fase regular · Posición principal', 'Escudo: Wikipedia')
s.fin('02', True)

# 3 · Quién genera
s = S('MERCADO · LIGA MX', 3)
s.tit('¿Quién genera más', 'por la izquierda?')
s.sub('Pases que terminaron en tiro de un compañero', 'Por cada 90 minutos en el Apertura 2026')
for i, (eq, a, m, v, c) in enumerate((('FC Juárez', 'Éder López', '349 minutos', 1.81, AZUL),
                                      ('Santos Laguna', 'Echeverría', '854 minutos', 1.37, AZUL),
                                      ('Atlético San Luis', 'Duarte', '1,002 minutos', 1.35, AZUL),
                                      ('Liga MX', 'Liga MX¹', 'El valor de en medio', 1.04, '#8d867a'),
                                      ('UANL', 'Tigres²', '1,681 minutos', .43, NARANJA))):
    y = 446 + i * 108
    if eq:
        s.esc(eq, 94, y, 36)
    s.t(140, y - 3, a, 31, 'heavy')
    s.t(140, y + 27, m, 21, c=C.INK_SUB)
    s.barra(400, y, 490, v / 2, c, 34)
    s.t(X1, y + 13, f'{v:.2f}', 38, 'heavy', C.INK if eq == 'Liga MX' else c, 'right')
    if i < 4:
        s.linea(y + 54)
s.t(X0, 977, '¹ Entre 12 laterales izquierdos con 600 minutos o más.', 23, c=C.INK_SUB)
s.t(X0, 1010, '² Laínez, Loroña y Reyes, en conjunto.', 23, c=C.INK_SUB)
s.t(X0, 1043, 'Los candidatos también jugaron como carrileros o volantes.', 23, c=C.INK_SUB)
s.cierre('Éder lidera, pero solo disputó 349 minutos.',
         ['También buscamos fuera de México. En Ecuador apareció un', 'lateral que vale la pena conocer.'])
s.notas('Datos: FotMob · Liga MX · Apertura 2026 · Fase regular', 'Escudos: Wikipedia')
s.fin('03', True)

# 4 · Loor
P = ('loor', 'Layan Loor', 'Independiente del Valle · 25 años', None)
s = S('ECUADOR · LIGAPRO 2026', 4)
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
s = S('ECUADOR · LIGAPRO 2026', 4)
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
s = S('MÉXICO · SANTOS LAGUNA', 5)
s.jugador(*P)
s.credito(974, 'Archivo · Santos vs. Rayados · Clausura 2026 · @arcangel.rap')
s.t(X0, 1052, '10 centros acabaron en tiro', 44, 'heavy')
s.cierre('Todos fueron en jugada abierta, en el Apertura.', ['Dos de sus centros encontraron a Bullaude', 'contra Tigres, en la jornada 6.'])
s.notas('Datos: ESPN · Apertura 2026 · 854 minutos')
s.fin('05_a')
s = S('MÉXICO · SANTOS LAGUNA', 5)
s.jugador(*P)
s.tit('Dos centros que', 'Tigres ya sufrió', 392, 74)
s.t(X0, 540, 'En la jornada 6, Echeverría entró al minuto 69.', 29, 'medium')
s.t(X0, 578, 'Ya en la compensación encontró dos veces a Bullaude.', 29, 'medium')
for y, m, a in ((640, '90+2’', 'Bullaude cabeceó y Nahuel atajó.'), (800, '90+6’', 'La defensa bloqueó el remate.')):
    s.caja_px(X0, y, W, 140)
    s.t(94, y + 90, m, 56, 'heavy', AZUL)
    s.t(330, y + 82, a, 32, 'heavy')
s.t(X0, 1010, 'Pases para tiro en el torneo: 13 según FotMob y 14 según ESPN.', 24, c=C.INK_SUB)
s.cierre('Nuestra primera opción en Liga MX.',
         ['Creó ocasiones en siete partidos. Según ESPN, diez centros', 'suyos acabaron en tiro en jugada abierta.'])
s.notas('Datos: FotMob y ESPN · Apertura 2026 · Fase regular', 'Foto: FotMob · Escudo: Wikipedia')
s.fin('05_b')

# 6 · Éder
s = S('MÉXICO · FC JUÁREZ', 6)
s.jugador('eder', 'Éder López', 'FC Juárez · 20 años', 'FC Juárez')
s.tit('Creó 4 de 7 ocasiones', 'en un solo partido', 392, 74)
s.t(X0, 540, 'Sus siete pases para tiro se repartieron entre tres rivales', 29, 'medium')
s.t(X0, 578, 'en 349 minutos de liga.', 29, 'medium')
for i, (eq, n) in enumerate((('Atlético San Luis', 4), ('Querétaro', 2), ('América', 1))):
    y = 690 + i * 142
    s.esc(eq, 98, y, 42)
    s.t(148, y + 11, eq.replace('Atlético ', ''), 32, 'heavy')
    s.t(X1, y + 20, str(n), 56, 'heavy', ha='right')
    for k in range(n):
        s.caja_px(370 + k * 132, y - 27, 118, 54, relleno=AZUL, borde='none', r=8)
    if i < 2:
        s.linea(y + 71)
s.cierre('La apuesta a futuro.',
         ['A sus 20 años, Éder fue titular dos veces como lateral y dos', 'como carrilero. Falta ver si puede mantener ese ritmo.'])
s.notas('Datos: FotMob y ESPN · Apertura 2026 · Fase regular', 'Foto: FotMob · Escudos: Wikipedia')
s.fin('06', True)

# 7 · Duarte
P = ('duarte', 'Anderson Duarte', 'Atlético San Luis · 22 años', 'Atlético San Luis')
s = S('MÉXICO · ATLÉTICO SAN LUIS', 7)
s.jugador(*P)
s.credito(890, 'Archivo · Mazatlán FC · @mazatlanfc')
s.trio(918, (('15', 'pases para tiro'), ('14', 'en jugada abierta'), ('2', 'asistencias')))
s.cierre('En San Luis, solo uno salió de un tiro de esquina.',
         ['Su facilidad para desbordar nos gusta', 'para jugar con tres centrales.'])
s.notas('Datos: ESPN y FotMob · Apertura 2026 · 1,002 minutos')
s.fin('07_a')
s = S('MÉXICO · ATLÉTICO SAN LUIS', 7)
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

# 8 · Valores
s = S('MERCADO · DÓLARES', 8)
s.tit('¿Cuánto', 'valen?')
s.sub('Valor de mercado estimado', 'En millones de dólares estadounidenses')
for i, (k, a, m, v) in enumerate((('loor', 'Layan Loor', 'Independiente del Valle', 1.04),
                                  ('eche', 'Emmanuel Echeverría', 'Santos Laguna', 1.39),
                                  ('duarte', 'Anderson Duarte', 'Atlético San Luis', 1.89),
                                  ('eder', 'Éder López', 'FC Juárez', 1.99))):
    y = 402 + i * 150
    c = AZUL if i == 0 else GRIS
    s.caja_px(X0, y, W, 136)
    s.pegar.append((k, 76, y + 12, 112))
    s.t(212, y + 48, a, 31, 'heavy')
    s.t(212, y + 80, m, 23, c=C.INK_SUB)
    s.t(988, y + 68, f'{v:.2f}', 48, 'heavy', AZUL if i == 0 else C.INK, 'right')
    s.barra(212, y + 108, 776, v / 2, c, 18)
s.t(X0, 1032, 'Estimaciones de SciSports en FotMob, convertidas a dólares al tipo de', 23, c=C.INK_SUB)
s.t(X0, 1064, 'cambio del 1 de diciembre de 2026.', 23, c=C.INK_SUB)
s.cierre('Loor tiene la valoración más baja.',
         ['El precio de venta depende de la negociación. Tampoco', 'conocemos los sueldos ni las primas que pedirían.'])
s.notas('Datos: SciSports · FotMob · Banco Central Europeo · 1 dic 2026', 'Fotos: FotMob')
s.fin('08', True)

# 9 · Cierre
s = S('TIGRES · NUESTRA ELECCIÓN', 9)
s.tit('Si solo llega uno,', '¿a quién eliges?')
for i, (k, a, m, ext) in enumerate((('loor', 'Layan Loor', 'Por lo que crea y su regularidad en Ecuador.', 1),
                                    ('eche', 'Emmanuel Echeverría', 'Si Tigres prefiere un lateral de Liga MX.', 0),
                                    ('eder', 'Éder López', 'Si hay tiempo para desarrollarlo.', 0),
                                    ('duarte', 'Anderson Duarte', 'Si Nunes quiere jugar con carrileros.', 1))):
    y = 310 + i * 180
    s.caja_px(X0, y, W, 164)
    s.pegar.append((k, 78, y + 14, 136))
    s.t(240, y + 56, a, 36, 'heavy')
    s.t(240, y + 95, m, 27, c=TXT)
    s.t(240, y + 135, 'Ocupa plaza de extranjero' if ext else 'No ocupa plaza de extranjero', 23, 'bold',
        NARANJA if ext else '#1a8447')
b, f = C.COLORES['azul']
s.caja_px(X0, 1050, W, 192, b, f, lw=1.8)
s.t(92, 1096, 'PRÓXIMAMENTE · CUARTA Y ÚLTIMA PARTE', 21, 'bold', AZUL, family=MONO)
s.t(92, 1152, 'Como aficionados de Tigres, ¿qué', 40, 'heavy')
s.t(92, 1204, 'podemos esperar de Tiago Nunes?', 40, 'heavy')
s.notas('Propuestas de catálisis · Parte 3 de 4 · Fotos: FotMob')
s.fin('09', True)

if not os.environ.get('CAPAS'):   # con CAPAS solo se dibujan las láminas; los videos los arma animacion.py
    video('01', (64, 366, 952, 688), 316, 8.8, audio=True)
    video('04', (64, 380, 576, 720), 320, 5.9, b=True)
    video('05', (64, 380, 952, 618), 320, 10.1, b=True)
    video('07', (64, 380, 952, 536), 320, 7.7, b=True)
