"""Post navideño: informe de scouting de Santa. Correr desde catalisis_nunes/: python navidad/lamina.py"""
import sys
sys.argv = [sys.argv[0], '0']
exec(open('valiente/laminas.py').read().split('# 1 y 9: videos.py')[0])
import numpy as np
SOLO, OUT, N, ENC = [], 'navidad', 2, 'SCOUTING · EDICIÓN NAVIDAD'
nast = Image.open('navidad/nast.jpg').convert('RGB')

# 1. Portada: la ilustración se funde con el papel crema (multiplicar), sin recorte
s = V(1)
s.tit('Santa Claus,', 'el refuerzo ideal', 186, 104)
s.t(X0, 384, 'para cualquier equipo de futbol', 36, 'bold', TXT)
s.t(X0, 552, 'Encaje', 34, 'bold'); s.t(X0 - 8, 738, '10', 190, 'heavy', AZUL)
s.t(X0, 810, 'Llega por arriba', 29, 'bold'); s.t(X0, 848, 'y nadie lo ve', 29, 'bold'); s.t(X0, 886, 'desmarcarse.', 29, 'bold')
s.t(X0, 976, 'Desliza →', 30, 'medium', TXT)
s.t(X0, 1290, 'Ilustración:', 18, c='#7a756c', family=MONO); s.t(X0, 1316, 'Thomas Nast', 18, c='#7a756c', family=MONO)
s.fin()
b = Image.open('navidad/01.png').convert('RGB'); B = np.asarray(b, np.float32)
w = 830; im = nast.resize((w, round(1600 * w / 1283)), Image.LANCZOS); A = np.asarray(im, np.float32)
papel = np.array([247, 243, 232], np.float32); A = np.clip(A / papel, 0, 1); A = np.where(A.min(-1, keepdims=True) > .93, 1, A)
x, y = 262, 352; h = min(A.shape[0], 1341 - y); w = min(w, 1072 - x); A = A[:h, :w]
v = np.ones((h, w), np.float32); v[:, :60] *= np.linspace(0, 1, 60); v[:50] *= np.linspace(0, 1, 50)[:, None]      # orillas de la hoja
B = B.copy(); B[y:y + h, x:x + w] *= 1 - (1 - A) * v[..., None]
Image.fromarray(B.astype(np.uint8)).save('navidad/01.png')

# 2. El informe
s = V(2)
s.tit('El informe', 'del Polo Norte', 172, 88)
s.sub('Santa Claus, delantero. Le sirve a cualquier equipo.', 'Nuestro informe de scouting más serio del año.')
s.img(nast.crop((612, 232, 1032, 652)), X0, 394, 190, 190, 20)
for i, (a, b) in enumerate((('Club', 'Polo Norte'), ('Posición', 'Llega por arriba'), ('Partidos', 'Uno al año'), ('Contrato', 'Vence hoy'))):
    x, y = 290 + (i % 2) * 250, 430 + (i // 2) * 96; s.t(x, y, a, 23, 'medium', TXT); s.t(x, y + 38, b, 30, 'heavy')
s.caja_px(808, 394, 208, 190, borde=AZUL, relleno='#e3ecfb', lw=2.6); s.t(912, 446, 'Encaje', 26, 'bold', ha='center'); s.t(912, 546, '10', 100, 'heavy', AZUL, 'center')
s.caja_px(X0, 606, W, 486)
E = [('Entrega', 100, 90), ('Desmarque', 99, 30), ('Dieta', 2, -30), ('Regularidad', 5, -90), ('Retorno', 60, 210), ('Velocidad', 98, 150)]
cx, cy, R = 540, 850, 158; P = lambda v, a: (cx + R * v / 100 * np.cos(np.radians(a)), cy - R * v / 100 * np.sin(np.radians(a)))
ax = s.fig.add_axes([0, 0, 1, 1], zorder=5); ax.set_xlim(0, 1080); ax.set_ylim(1350, 0); ax.axis('off'); ax.patch.set_alpha(0)
Z = lambda q: ([p[0] for p in q + q[:1]], [p[1] for p in q + q[:1]])
for r, e, c in ((100, '-', '#cfc8bb'), (50, (0, (3, 2)), '#5d584f')): ax.plot(*Z([P(r, a) for *_, a in E]), color=c, lw=1.8, ls=e)
for *_, a in E: ax.plot([cx, P(100, a)[0]], [cy, P(100, a)[1]], color='#e3ddd1', lw=1.2)
q = [P(v, a) for _, v, a in E]; ax.fill(*Z(q), color=AZUL, alpha=.2, lw=0); ax.plot(*Z(q), color=AZUL, lw=3, solid_joinstyle='round'); ax.scatter(*zip(*q), s=62, color=AZUL, edgecolor='white', lw=1.6, zorder=6)
NO = {'Entrega': 'nunca falla', 'Desmarque': 'nadie lo ve llegar', 'Dieta': 'puras galletas', 'Regularidad': 'juega una noche', 'Retorno': 'se va por la chimenea', 'Velocidad': 'con nueve renos'}
for n, v, a in E:
    x, y = P(100, a); c = AZUL if v > 50 else NARANJA
    if a == 90: s.t(560, y - 14, n, 26, 'bold'); s.t(546, y - 14, str(v), 38, 'heavy', c, 'right'); s.t(672, y - 14, NO[n], 22, c=TXT)
    elif a == -90: s.t(546, y + 42, str(v), 38, 'heavy', c, 'right'); s.t(560, y + 42, n, 26, 'bold'); s.t(724, y + 42, NO[n], 22, c=TXT)
    else:
        d = np.cos(np.radians(a)) > 0; h = 'left' if d else 'right'; x += 24 if d else -24
        s.t(x, y - 14, n, 26, 'bold', ha=h); s.t(x, y + 26, str(v), 40, 'heavy', c, h); s.t(x, y + 58, NO[n], 22, c=TXT, ha=h)
s.cierre('Lo único malo: ocupa plaza de extranjero.', ['Pero esta noche no falla. ¡Feliz Navidad! 🎄'.replace(' 🎄', '')], 'azul', 1116)
s.notas('Datos: Polo Norte. Muestra: una noche al año.', 'Metodología: portarse bien.')
s.fin()
