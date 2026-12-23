"""Carrusel "Un Tigres valiente": ¿qué puedes esperar de Tiago Nunes? Correr desde catalisis_nunes/:
   python valiente/laminas.py [números de lámina]"""
import os, sys
SOLO = sys.argv[1:]
AQUI = os.path.dirname(os.path.abspath(__file__))
_s = open('parte3/carrusel_v4/laminas.py').read()          # mismas piezas que la parte 3
sys.argv = [sys.argv[0], '']
exec(_s[:_s.index('def cuadro(')])
from PIL import ImageChops   # noqa: E402
OUT, VERDE, AMBAR, N = AQUI, '#1f9d55', '#c98a12', 9
ENC = 'TIGRES · TIAGO NUNES'


class V(S):
    def __init__(self, n):
        Lamina.__init__(self, ENC, f'{n}/{N}'); self.pegar = []; self.imgs = []; self.n = n

    def img(self, im, x, y, w, h, r=16):
        self.imgs.append((im, x, y, w, h, r))

    def cara(self, k, x, y, lado, fondo='#12305c'):
        for d in ('valiente/rec', 'reels/rec', 'parte3/carrusel_v4'):
            if os.path.exists(f'{d}/{k}.png'): break
        p = Image.open(f'{d}/{k}.png').convert('RGBA').resize((lado * 2, lado * 2), Image.LANCZOS)
        f = Image.new('RGBA', p.size, fondo); f.alpha_composite(p)
        self.img(f.convert('RGB'), int(x), int(y), lado, lado, lado // 2 if lado < 110 else 18)

    def fin(self):
        n = f'{self.n:02d}'
        if SOLO and str(self.n) not in SOLO: plt.close(self.fig); return
        p = f'{TMP}/{n}.png'; print(n); self.revisar()
        plt.savefig(p, dpi=self.fig.dpi, facecolor=C.BG); plt.close(self.fig)
        b = Image.open(p).convert('RGB').resize((1080, 1350), Image.LANCZOS)
        for im, x, y, w, h, r in self.imgs:
            if im.mode == 'RGBA': im = im.resize((w, h), Image.LANCZOS); b.paste(im, (x, y), ImageChops.multiply(im.split()[3], mascara(w, h, 22)))
            else: b.paste(im.resize((w, h), Image.LANCZOS), (x, y), mascara(w, h, r))
        b.save(f'{OUT}/{n}.png')


def recorte(f, w, h, cy=.5):
    im = Image.open(f).convert('RGB'); k = max(w / im.width, h / im.height)
    a, b = w / k, h / k; x, y = (im.width - a) / 2, (im.height - b) * cy
    return im.crop((int(x), int(y), int(x + a), int(y + b)))


# 1. Portada (la ventana 64,420,952,560 se cambia por el video de la afición)
s = V(1)
s.tit('Un Tigres', 'valiente', 190, 118)
s.t(X0, 392, 'Eso puedes esperar de Tiago Nunes.', 34, 'bold')
# Recuadro gráfico con Nunes y ventana (64,430,952,600) para el video: portada_video.py
s.img(Image.new('RGB', (316, 322), '#f2b21b'), 700, 88, 316, 322, 22)
nu = Image.open('parte4/rec/nunes.png').convert('RGBA').crop((60, 0, 703, 655))
s.img(nu, 700, 88, 316, 322)
s.img(Image.new('RGB', (9, 9), '#0d1b33'), X0, 430, 952, 600, 22)
s.t(X0, 1096, 'Y también lo que te va a hacer sufrir.', 34, 'medium', TXT)
s.t(X0, 1184, 'Desliza →', 42, 'heavy')
s.notas('Video: @eduardoalvarez127 en TikTok', 'Fotos: Club Tigres')
s.fin()

# 2. La historia
s = V(2)
s.tit('Le bastaba el 1-1.', 'No se metió atrás.', 172, 80)
s.sub('Copa de Brasil 2019, vuelta de la final, en casa del Inter.', 'Athletico ganó 1-0 la ida: así como iban, era campeón.')
s.caja_px(X0, 408, W, 170)
s.esc('Internacional', 180, 493, 58); s.esc('Athletico', 900, 493, 62)
s.t(540, 512, '1 - 1', 84, 'heavy', ha='center'); s.t(540, 552, 'minuto 67', 25, c=TXT, ha='center')
s.t(X0, 646, 'Lo que hizo Nunes', 30, 'heavy')
w = (W - 90) / 2
for x, a, b, c, col in ((X0, 'SALE', 'Marco Ruben', 'su delantero centro', GRIS), (X0 + w + 90, 'ENTRA', 'Marcelo Cirino', 'otro atacante', VERDE)):
    s.caja_px(x, 672, w, 176, borde=col, lw=2.2)
    s.t(x + 28, 716, a, 23, 'heavy', TXT if col == GRIS else col); s.t(x + 28, 770, b, 42, 'heavy'); s.t(x + 28, 812, c, 26, c=TXT)
s.t(540, 778, '→', 58, 'heavy', ha='center')
s.t(X0, 936, "90+6'", 74, 'heavy', VERDE)
s.t(330, 906, 'Cirino se quita a dos en la banda', 30, 'bold'); s.t(330, 946, 'y Rony mete el 2-1.', 30, 'bold')
s.cierre('En toda la noche no metió un defensa de más.', ['Lateral por lateral, delantero por delantero, medio por medio.', 'Y el que entró fabricó el gol que lo sentenció.'], 'verde', 1010)
s.notas('Datos: Wikipedia (alineaciones y cambios) y Sports Illustrated', '(la jugada). Es un ejemplo: otras veces sí cerró con un defensa.')
s.fin()

# 3. El balón
POS = POSESION = [tuple(x) for x in __import__('json').load(open(f'{AQUI}/posesion.json'))]
s = V(3)
arriba = sum(p > l for _, p, l in POS)
s.tit('Va a querer', 'el balón', 172, 82)
s.sub(f'En {arriba} de sus 8 clubes tuvo más posesión que el promedio de su liga.', 'Porcentaje de posesión en los partidos de liga que dirigió.')
x0, x1 = 420, 930; esc = lambda v: x0 + (x1 - x0) * (v - 40) / 25
y = 446
s.t(esc(50), 420, 'Mitad: 50%', 23, 'bold', TXT, 'center')
s.fig.add_artist(plt.Line2D([esc(50) / 1080] * 2, [1 - 434 / 1350, 1 - 968 / 1350], color='#8d877c', lw=1.6, ls=(0, (4, 3))))
for i, (k, p, l) in enumerate(sorted(POS, key=lambda z: -z[1])):
    yy = 470 + 66 * i; col = AZUL if p > l else GRIS
    s.esc(k, 92, yy, 27); s.t(132, yy + 9, k, 27, 'medium')
    a, b = sorted((esc(50), esc(p))); s.caja_px(a, yy - 15, b - a, 30, borde='none', relleno=col, r=5)
    s.t(1016, yy + 11, f'{p:.0f}%', 32, 'heavy', col if col == AZUL else TXT, 'right')
s.cierre('Y lo va a buscar arriba.', ['Su LDU fue 2.º de 16 en recuperar balones cerca del área rival.', 'Tigres ya fue 2.º de 18: esa base la tiene.'], 'azul', 1016)
s.notas('Datos: FotMob, solo liga. LDU en 2025: temporada completa,', 'con y sin Nunes, empatada en ese lugar.')
s.fin()

# 4. El once y Brunetta
s = V(4)
s.tit('Brunetta va a ser', 'la figura', 172, 80)
s.sub('Así salió Tigres en el primer amistoso, según la prensa.', '3-2 a Juárez, a puerta cerrada. No es un once confirmado.')
px, py, pw, ph = X0, 402, W, 690
s.caja_px(px, py, pw, ph, borde='#c9d6c4', relleno='#e6eee1', r=16)
from matplotlib.patches import Ellipse, Rectangle
def rect(x, y, w, h): s.fig.add_artist(Rectangle((x / 1080, 1 - (y + h) / 1350), w / 1080, h / 1350, transform=s.fig.transFigure, fill=False, ec='#c2d0bc', lw=1.8))
rect(px + 256, py + ph - 105, 440, 105); rect(px + 256, py, 440, 60)
s.fig.add_artist(plt.Line2D([px / 1080, (px + pw) / 1080], [1 - 732 / 1350] * 2, color='#c2d0bc', lw=1.8))
XI = [('guzman', 'Guzmán', 540, 1010), ('mauro', 'M. Lainez', 160, 862), ('franco', 'Franco', 405, 890), ('joaquim', 'Joaquim', 675, 890), ('garza', 'Garza', 920, 862),
      ('araujo', 'Araujo', 405, 758), ('gorriaran', 'Gorriarán', 675, 758), ('emi', 'Emi Gómez', 180, 590), ('lainez', 'D. Lainez', 900, 590), ('ozziel', 'Ozziel', 540, 456)]
for k, nom, x, y in XI:
    s.cara(k, x - 41, y - 41, 82); s.t(x, y + 66, nom, 24, 'bold', ha='center')
s.fig.add_artist(Ellipse((540 / 1080, 1 - 612 / 1350), 150 / 1080, 150 / 1350, transform=s.fig.transFigure, fc=AMBAR, ec='none'))
s.cara('brunetta', 540 - 68, 612 - 68, 136); s.imgs[-1] = s.imgs[-1][:5] + (68,)
s.t(540, 718, 'Brunetta', 31, 'heavy', ha='center')
s.cierre('Participó en 14 de los 18 goles del Apertura.', ['Metió 10 y asistió 4. Y Nunes lo puso detrás del delantero,', 'cerca del área rival.'], 'ambar', 1108)
s.notas('Datos: FotMob, solo liga. Once: Récord y Milenio.', 'Los lados de los extremos son aproximados.')
s.fin()

# 5. Los de afuera
s = V(5)
s.tit('Les va a exigir', 'a los de afuera', 172, 80)
s.sub('En sus equipos, extremos y laterales pesan mucho en ataque.', 'En Tigres es donde más falta. Apertura 2026.')
s.caja_px(X0, 402, W, 318); s.t(X0 + 28, 448, 'Los extremos casi no metieron gol', 31, 'heavy')
for i, (k, nom, g) in enumerate((('lainez', 'Lainez', 0), ('sanchez', 'Sánchez', 1), ('ozziel', 'Ozziel', 1), ('emi', 'Emi Gómez', 0), ('monreal', 'Monreal', 0))):
    x = X0 + 95 + i * 190.5
    s.cara(k, x - 52, 472, 104); s.t(x, 612, nom, 24, 'bold', ha='center'); s.t(x, 690, str(g), 68, 'heavy', VERDE if g else NARANJA, 'center')
s.caja_px(X0, 740, W, 330); s.t(X0 + 28, 786, 'Los laterales generan la mitad de lo normal', 31, 'heavy')
s.t(X0 + 28, 822, 'Pases para tiro por cada 90 minutos', 24, c=TXT)
for i, (nom, v, col) in enumerate((('Laterales de Tigres', .49, NARANJA), ('Promedio de la Liga MX', 1.01, GRIS), ('Laterales de su LDU', 1.44, AZUL))):
    y = 872 + 68 * i
    s.t(X0 + 28, y + 9, nom, 26, 'medium'); s.barra(410, y, 470, v / 1.55, col, 34); s.t(988, y + 12, f'{v:.2f}', 34, 'heavy', TXT if col == GRIS else col, 'right')
s.cierre('Si Lainez y Garza no llegan al área, esto no camina.', ['Son los que más jugaron en su puesto en el Apertura.'], 'naranja', 1096)
s.notas('Datos: FotMob, solo liga. Emi suma Puebla y Tigres. LDU 2025:', 'temporada completa, con y sin Nunes. Son ligas distintas.')
s.fin()

# 6. Sustos
s = V(6)
s.tit('También te va', 'a hacer sufrir', 172, 80)
s.sub('Jugar al frente deja campo a tu espalda.', 'Su LDU contra Palmeiras, semifinal de Libertadores 2025.')
for i, (a, m, b, l, col) in enumerate((('LDU Quito', '3 - 0', 'Palmeiras', 'Ida, en Quito', VERDE), ('Palmeiras', '4 - 0', 'LDU Quito', 'Vuelta, en São Paulo', NARANJA))):
    y = 408 + 252 * i
    s.caja_px(X0, y, W, 230, borde=col, lw=2.2); s.esc(a, 200, y + 122, 74); s.esc(b, 880, y + 122, 74)
    s.t(540, y + 142, m, 112, 'heavy', col, 'center'); s.t(540, y + 194, l, 28, 'medium', TXT, 'center')
s.t(540, 976, 'Global: 3-4. Fuera de la final por un gol.', 36, 'heavy', ha='center')
s.cierre('Un día te ilusiona y al otro te deja sin uñas.', ['Un solo partido no prueba que siempre pase. Pero si le ganan', 'la primera presión, los centrales de Tigres pueden quedar solos.'], 'naranja', 1024)
s.notas('Datos: Wikipedia. Lo del campo a la espalda es lectura nuestra', 'de su estilo, no una cifra.')
s.fin()

# 7. Todo o nada
s = V(7)
s.tit('Con él es', 'todo o nada', 172, 86)
s.sub('Puntos por partido de liga en cada club.', 'Abajo, cuántos partidos dirigió.')
E = [('Botafogo', .8, 5), ('Grêmio', .29, 7), ('Corinthians', 1.12, 8), ('Ceará', 1.3, 20), ('Sporting Cristal', 1.94, 35), ('U. Católica', 1.61, 36), ('LDU Quito', 1.7, 43), ('Athletico', 1.68, 56)]
for a, b, t, col in ((0, 3, 'Se fue pronto: 1.0', NARANJA), (4, 7, 'Se quedó: 1.7', VERDE)):
    s.t(X0 + 119 * (a + b + 1) / 2, 436, t, 33, 'heavy', col, 'center')
for i, (k, v, n) in enumerate(E):
    x = X0 + 119 * i + 59.5; h = 410 * v / 2; col = NARANJA if i < 4 else VERDE
    s.caja_px(x - 43, 920 - h, 86, h, borde='none', relleno=col, r=8); s.t(x, 906 - h, f'{v:.1f}', 32, 'heavy', ha='center')
    s.esc(k, x, 964, 34); s.t(x, 1026, str(n), 27, 'bold', TXT, 'center')
s.linea(921)
s.cierre('Nadie te puede prometer que dure ni que gane un título.', ['Un año en Tigres son unos 34 partidos de liga: justo donde', 'empiezan sus etapas buenas. ¿Le van a tener paciencia?'], 'azul', 1062)
s.notas('Datos: FotMob, solo liga. También pudo durar más', 'porque ganaba.')
s.fin()

# 8. Cierre
s = V(8)
s.tit('Empieza a verlo', 'el 9 de enero', 172, 82)
s.sub('Tigres contra Santos, en el Universitario.', 'Fíjate en estas tres cosas:')
P = [(['ozziel', 'aguirre', 'memote'], '¿Quién es el 9?', ['Ozziel lo fue en el amistoso. Aguirre', 'y Memote se recuperaban.']),
     (['garza', 'mauro'], '¿Los laterales llegan al área?', ['Garza por derecha y Mauro', 'por izquierda.']),
     (['nunes_c'], 'Si va ganando, ¿se mete atrás?', ['Mira a quién mete después', 'del minuto 70.'])]
for i, (c, a, b) in enumerate(P):
    y = 408 + 216 * i
    s.caja_px(X0, y, W, 196)
    lado = 88 if len(c) == 3 else 108; paso = lado - 14 if len(c) == 3 else lado + 10
    x0 = X0 + 146 - (paso * (len(c) - 1) + lado) / 2
    for k, q in enumerate(c):
        xx, yy = int(x0 + paso * k), int(y + 98 - lado / 2)
        s.img(Image.new('RGB', (8, 8), C.PANEL), xx - 5, yy - 5, lado + 10, lado + 10, (lado + 10) // 2)   # aro que separa
        s.cara(q, xx, yy, lado); s.imgs[-1] = s.imgs[-1][:5] + (lado // 2,)
    s.t(X0 + 286, y + 68, a, 36, 'heavy')
    for j, l in enumerate(b): s.t(X0 + 286, y + 112 + 36 * j, l, 27, c=TXT)
s.cierre('¿Cuántos torneos le das a Nunes?', ['Guárdalo y el 10 de enero vemos qué se cumplió.'], 'verde', 1078)
s.notas('Son expectativas nuestras, no promesas.', 'Amistoso: Récord.')
s.fin()

# 9. Cierre de la afición (ventana 64,400,952,600 para el video)
s = V(9)
s.tit('Los Tigres', 'siempre volvemos', 190, 98)
s.t(X0, 366, 'En las buenas y en las malas, ahí se está.', 34, 'bold')
s.img(Image.new('RGB', (9, 9), '#0d1b33'), X0, 410, 952, 600, 22)
s.t(X0, 1080, 'Después de 23 Liguillas seguidas, tocó quedarse fuera.', 32, 'medium', TXT)
s.t(X0, 1126, 'El 9 de enero se empieza de nuevo.', 32, 'medium', TXT)
s.t(X0, 1206, '¿Tú ahí vas a estar? 🐯'.replace(' 🐯', ''), 46, 'heavy')
s.esc('UANL', 956, 1170, 74)
s.notas('Video: @eduardoalvarez127 en TikTok', 'Dato: TUDN')
s.fin()
