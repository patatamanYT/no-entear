"""Radar por candidato contra los laterales izquierdos de Tigres (Laínez, Loroña y Reyes, ponderados por minutos).
Escala: porcentaje de laterales y carrileros izquierdos de Liga MX (600+ min, con dato) a los que supera por 90 minutos.
   python parte3/carrusel_v3/radares.py <originales>"""
import os
import numpy as np
import pandas as pd
os.environ.setdefault('CAPAS', '/tmp')
exec(open('parte3/carrusel_v3/laminas.py').read().split('# 1 · Portada')[0])   # reutiliza la clase S y las fotos

EJES = [('pases_clave', 'Pases\npara tiro', 67.5), ('centros_precisos', 'Centros\nprecisos', 22.5), ('regates_exitosos', 'Regates\nexitosos', -22.5),
        ('toques_area_rival', 'Toques en el\nárea rival', -67.5), ('intercepciones', 'Intercepciones', -112.5), ('recuperaciones', 'Recuperaciones', -157.5),
        ('entradas', 'Entradas', 157.5), ('duelos_ganados', 'Duelos\nganados', 112.5)]
j = pd.read_csv('datos/jugadores_apertura2026.csv')
liga = j[j.posicion.isin(['LB', 'LWB']) & (j.minutos >= 600)]
tig = j[j.jugador.isin(['Mauro Laínez', 'Vladimir Loroña', 'Francisco Reyes']) & j.equipo.str.contains('UANL')]
assert len(tig) == 3


def tasa(d, c):
    d = d[d[c].notna()]
    return d[c].sum() / d.minutos.sum() * 90


def pct(v, c):
    x = (liga[c] / liga.minutos * 90).dropna()
    return 100 * ((x < v - 1e-9).sum() + .5 * (abs(x - v) <= 1e-9).sum()) / len(x), len(x)


TG = [pct(tasa(tig, c), c)[0] for c, _, _ in EJES]
print('n por eje', [pct(0, c)[1] for c, _, _ in EJES], 'Tigres', [round(v) for v in TG], [round(tasa(tig, c), 2) for c, _, _ in EJES])
CX, CY, R = 540, 762, 222


def punto(v, ang):
    a = np.radians(ang)
    return CX + R * v / 100 * np.cos(a), CY - R * v / 100 * np.sin(a)


def radar(k, csv, corto, nombre, club, eq, n, tit, caja, nota, sec='LATERALES · LIGA MX'):
    if isinstance(csv, dict):   # datos por 90 de otra liga
        V = [pct(csv[c], c)[0] for c, _, _ in EJES]
    else:
        d = j[j.jugador == csv]
        V = [pct(tasa(d, c), c)[0] for c, _, _ in EJES]
    print(corto, [round(v) for v in V], 'supera a Tigres en', sum(a > b for a, b in zip(V, TG)))
    s = S(sec, n)
    s.jugador(k, nombre, club, eq)
    s.t(X0 - 3, 368, tit, 54, 'heavy')
    for x, c, tx in ((X0 + 8, AZUL, corto), (X0 + 60 + 17 * len(corto), NARANJA, 'Laterales izquierdos de Tigres')):
        s.fig.add_artist(plt.Line2D([x / 1080], [1 - 407 / 1350], marker='o', ms=10, color=c, ls=''))
        s.t(x + 20, 416, tx, 26, 'bold')
    s.caja_px(X0, 440, W, 632)
    s.t(94, 484, 'DEFENSA', 21, 'bold', '#7a756c', family=MONO)
    s.t(986, 484, 'ATAQUE', 21, 'bold', '#7a756c', 'right', family=MONO)
    ax = s.fig.add_axes([0, 0, 1, 1], zorder=5)
    ax.set_xlim(0, 1080); ax.set_ylim(1350, 0); ax.axis('off'); ax.patch.set_alpha(0)
    ang = [a for _, _, a in EJES]
    cierra = lambda q: ([p[0] for p in q] + [q[0][0]], [p[1] for p in q] + [q[0][1]])
    for r, est in ((100, '-'), (50, (0, (4, 3)))):
        ax.plot(*cierra([punto(r, a) for a in ang]), color='#cfc8bb', lw=1.5, ls=est)
    for a in ang:
        ax.plot([CX, punto(100, a)[0]], [CY, punto(100, a)[1]], color='#e3ddd1', lw=1.2)
    for vals, c, al, lw in ((TG, NARANJA, .14, 2.4), (V, AZUL, .22, 3)):
        q = [punto(v, a) for v, a in zip(vals, ang)]
        ax.fill(*cierra(q), color=c, alpha=al, lw=0); ax.plot(*cierra(q), color=c, lw=lw, solid_joinstyle='round')
        ax.scatter(*zip(*q), s=62, color=c, edgecolor='white', lw=1.6, zorder=6)
    for (c, et, a), v, g in zip(EJES, V, TG):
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
        s.t(x, yn, f'{v:.0f}', 42, 'heavy', AZUL, ha)
        dx = 27 * len(f'{v:.0f}') + 14
        s.t(x + (dx if der else -dx), yn, f'{g:.0f}', 27, 'bold', NARANJA, ha)
    s.cierre(*caja)
    s.notas(*(nota if isinstance(nota, tuple) else ('Número: % de los 17 laterales y carrileros izquierdos que supera', nota)))
    s.fin(f'radar_{k}', True)
    return V


F = 'por 90 min · 600 min o más · FotMob · Apertura 2026'
radar('duarte', 'Anderson Duarte', 'Duarte', 'Anderson Duarte', 'Atlético San Luis · 22 años', 'Atlético San Luis', 4, 'Ataca y también defiende',
      ('El más completo de los tres.', ['Su punto débil son las intercepciones. Y solo lo hemos', 'visto como carrilero, no en línea de cuatro.']), F)
radar('eche', 'Emmanuel Echeverría', 'Echeverría', 'Emmanuel Echeverría', 'Santos Laguna · 23 años', 'Santos Laguna', 5, 'Genera, pero defiende menos',
      ('Le daría a Tigres lo que le falta en ataque.', ['A cambio, gana menos duelos y hace menos entradas que', 'los laterales que ya tiene.']), F)
radar('eder', 'Eder López', 'Éder', 'Éder López', 'FC Juárez · 20 años', 'FC Juárez', 6, 'Promete, con pocos minutos',
      ('Ojo: solo jugó 349 minutos.', ['Son menos de cuatro partidos completos. Es una apuesta', 'a futuro, no una certeza.'], 'naranja'), F)

# Loor: totales de FotMob, Serie A de Ecuador 2026, 1,835 min (consultado el 22-dic-2026)
LOOR = dict(pases_clave=45, centros_precisos=43, regates_exitosos=12, toques_area_rival=28, intercepciones=23, recuperaciones=91, entradas=22, duelos_ganados=60)
radar('loor', {k: v / 1835 * 90 for k, v in LOOR.items()}, 'Loor', 'Layan Loor', 'Independiente del Valle · 25 años', None, 5, 'El que más genera de todos',
      ('Ojo: sus números son de la liga de Ecuador.', ['Gana pocos duelos porque disputa pocos: ganó el 57%.', 'Duarte ganó más, pero solo el 47% de los suyos.']),
      ('Número: % de los 17 laterales izquierdos de Liga MX que superaría', 'Por 90 min · FotMob · Loor: Serie A de Ecuador 2026, 1,835 minutos'), 'LATERALES · ECUADOR')
