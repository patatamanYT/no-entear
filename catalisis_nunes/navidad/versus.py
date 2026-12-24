"""Santa contra el Conejo de Pascua. Correr desde catalisis_nunes/: python navidad/versus.py"""
import sys
sys.argv = [sys.argv[0], '0']
exec(open('valiente/laminas.py').read().split('# 1 y 9: videos.py')[0])
import numpy as np
SOLO, OUT, N, ENC = [], 'navidad', 2, 'SCOUTING · EL CLÁSICO'
santa, conejo = (Image.open(f'navidad/{f}.jpg').convert('RGB') for f in ('nast', 'liebre'))


def imprime(B, im, w, x, y, papel, blanco=.93, borde=60, tope=(8, 1072)):
    """Funde la ilustración con el papel crema (multiplicar), sin recorte."""
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS); A = np.asarray(im, np.float32)
    A = np.clip(A / np.array(papel, np.float32), 0, 1); m = A.min(-1, keepdims=True); k = np.clip((m - blanco + .08) / .08, 0, 1); A = A * (1 - k) + k
    izq = max(0, tope[0] - x); h = min(A.shape[0], 1341 - y); A = A[:h, izq:min(w, tope[1] - x)]; x += izq
    v = np.ones(A.shape[:2], np.float32); b = np.linspace(0, 1, borde)
    v[:, :borde] *= b; v[:, -borde:] *= b[::-1]; v[:borde] *= b[:, None]
    if y + im.height < 1341: v[-borde:] *= b[::-1][:, None]
    B[y:y + A.shape[0], x:x + A.shape[1]] *= 1 - (1 - A) * v[..., None]


# 1. Portada
s = V(1)
s.tit('Santa contra el', 'Conejo de Pascua', 186, 104)
s.t(X0, 384, 'El verdadero clásico. ¿A quién fichas?', 36, 'bold', TXT)
s.t(X0, 1316, 'Ilustraciones: Durero (1502) y Thomas Nast', 18, c='#7a756c', family=MONO); s.t(1016, 1316, 'Desliza →', 30, 'medium', TXT, 'right')
s.fin()
B = np.asarray(Image.open('navidad/01.png').convert('RGB'), np.float32).copy()
imprime(B, santa, 720, 372, 396, (247, 243, 232))
imprime(B, conejo.crop((45, 45, 1235, 1300)), 450, 14, 790, (218, 203, 172), .86)
Image.fromarray(B.astype(np.uint8)).save('navidad/vs_1.png')

# 2. Frente a frente
s = V(2)
s.tit('Frente a frente', 'están parejos', 172, 86)
s.sub('Seis duelos: tres los gana Santa y tres el conejo.', 'Nuestro segundo informe más serio del año.')
s.img(santa.crop((612, 232, 1032, 652)), X0, 394, 150, 150, 20); s.img(conejo.crop((560, 470, 1040, 950)), 866, 394, 150, 150, 20)
s.t(238, 462, 'Santa', 40, 'heavy', AZUL); s.t(238, 502, 'Polo Norte', 25, c=TXT); s.t(842, 462, 'Conejo', 40, 'heavy', NARANJA, 'right'); s.t(842, 502, 'Pascua', 25, c=TXT, ha='right')
s.t(540, 492, '3 - 3', 62, 'heavy', ha='center')
D = [('Juego aéreo', 100, 'vuela', 60, 'solo salta'), ('Entrega', 100, 'a domicilio', 70, 'te la esconde'), ('Fuerza', 95, 'carga un costal', 20, 'una canasta'),
     ('Arranque', 25, 'ocupa nueve renos', 99, 'sale solo'), ('Dieta', 2, 'galletas', 98, 'zanahorias'), ('Engaño', 60, 'deja ceniza', 97, 'nunca lo has visto')]
s.caja_px(X0, 566, W, 534)
for i, (n, a, ta, c, tc) in enumerate(D):
    y = 608 + i * 85; s.t(540, y + 8, n, 27, 'heavy', ha='center')
    for v, tx, col, d in ((a, ta, AZUL, -1), (c, tc, NARANJA, 1)):
        g = v == max(a, c); s.t(540 + d * 446, y + 14, str(v), 42 if g else 34, 'heavy' if g else 'medium', col if g else TXT, 'left' if d < 0 else 'right')
        s.t(540 + d * 446, y + 46, tx, 22, c=TXT, ha='left' if d < 0 else 'right')
        for w_, cc in ((210, '#e8e3d8'), (210 * v / 100, col if g else '#b9b1a4')):
            x = 540 + d * 110; s.fig.add_artist(plt.Rectangle((min(x, x + d * w_) / 1080, 1 - (y + 8) / 1350), w_ / 1080, 16 / 1350, fc=cc, ec='none', transform=s.fig.transFigure, zorder=4 if cc == '#e8e3d8' else 5))
s.cierre('El desempate es tuyo: ¿a quién fichas?', ['Los dos juegan un partido al año y ocupan plaza de extranjero.'], 'azul', 1122)
s.notas('Datos: Polo Norte y madriguera. Muestra: una noche y una mañana.', 'Metodología: portarse bien.')
s.fin(); os.replace('navidad/02.png', 'navidad/vs_2.png'); os.remove('navidad/01.png')
