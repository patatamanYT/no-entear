"""Láminas 4, 5, 7 y 8 del carrusel centrado en Tiago Nunes, más el CSV de la lámina 6 (grafico.py).
Correr desde catalisis_nunes/:  python carrusel/laminas_nunes.py
"""
import os
import sys

import numpy as np
import pandas as pd
from matplotlib.patches import Rectangle
from matplotlib.lines import Line2D

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estilo import Lamina, C, L, MONO  # noqa: E402

VERDE, NARANJA, AMBAR, AZUL = (C.COLORES[c][0] for c in ('verde', 'naranja', 'ambar', 'azul'))
GRIS = '#cfc9be'

# (club, archivo, archivos de liga, nombre en la tabla de liga, años)
ETAPAS = [
    ('Athletico', 'athletico', ['liga_brasil_2018_equipos.csv', 'liga_brasil_2019_equipos.csv'], 'Athletico Paranaense', '2018–19'),
    ('Corinthians', 'corinthians', ['liga_brasil_2020_equipos.csv'], 'Corinthians', '2020'),
    ('Grêmio', 'gremio', ['liga_brasil_2021_equipos.csv'], 'Grêmio', '2021'),
    ('Ceará', 'ceara', ['liga_brasil_2021_equipos.csv'], 'Ceará', '2021'),
    ('Sporting Cristal', 'sportingcristal', ['liga_peru_2023_equipos.csv'], 'Sporting Cristal', '2023'),
    ('Botafogo', 'botafogo', ['liga_brasil_2023_equipos.csv'], 'Botafogo', '2023'),
    ('U. Católica', 'ucatolica', ['liga_chile_2024_equipos.csv', 'liga_chile_2025_equipos.csv'], 'Universidad Católica', '2024–25'),
    ('LDU Quito', 'lduquito', ['liga_ligapro_2025_equipos.csv', 'liga_ligapro_2026_equipos.csv'], 'LDU de Quito', '2025–26'),
]
# Partidos que no cuentan, POR CLUB: walkover no jugado y 2 de LDU con el asistente en la banca
EXCLUIR = {'sportingcristal': {'2023-02-05'}, 'lduquito': {'2025-08-24', '2025-08-30'}}

filas = []
for club, k, ligas, nombre, anios in ETAPAS:
    m = pd.read_csv(f'datos/nunes_{k}_partidos.csv')
    m = m[~m.fecha.isin(EXCLUIR.get(k, set()))]
    m['pts'] = np.where(m.goles_favor > m.goles_contra, 3, np.where(m.goles_favor == m.goles_contra, 1, 0))
    si, no = m[m.dirigido_por_nunes == 'si'], m[m.dirigido_por_nunes == 'no']
    peso = si.temporada.value_counts()
    tablas = {int(f.split('_')[2]): pd.read_csv('datos/' + f) for f in ligas}
    prom = lambda col: sum(tablas[t][col].mean() * n for t, n in peso.items()) / peso.sum()  # noqa: E731
    liga_g = prom('goles_favor_prom')
    filas.append(dict(club=club, anios=anios, n=len(si), ppg=si.pts.mean(),
                      ppg_sin=no.pts.mean() if len(no) else np.nan, n_sin=len(no),
                      pos=si.posesion_pct.mean(), pos_sin=no.posesion_pct.mean() if len(no) else np.nan,
                      pos_liga=prom('posesion_pct_prom'), gf=si.goles_favor.mean(), gc=si.goles_contra.mean(),
                      liga_g=liga_g))
R = pd.DataFrame(filas)
R['ataque'] = (R.gf / R.liga_g - 1) * 100
R['defensa'] = (1 - R.gc / R.liga_g) * 100
print(R.round(2).to_string())

# CSV para grafico.py (lámina 6)
pd.DataFrame(dict(player=R.club + ' ' + R.anios, team=R.club, position='ETAPA', minutes=R.n * 90,
                  ataque=R.ataque.round(1), defensa=R.defensa.round(1))).to_csv('carrusel/etapas_estilo.csv',
                                                                                 index=False)


def barra(s, x, y, w, h, color):
    s.fig.add_artist(Rectangle((x, y - h / 2), w, h, transform=s.fig.transFigure, facecolor=color,
                               edgecolor='none'))


def fila_club(s, r, y):
    s.escudo(r.club, L + 0.02, y, alto_pt=24)
    s.texto(L + 0.05, y + 0.006, r.club, fontsize=13.5, fontweight='bold', va='center')
    s.texto(L + 0.05, y - 0.013, f'{r.anios} · {r.n} partidos', fontsize=10.5, color=C.INK_MUTED, family=MONO,
            va='center')


# ── Lámina 4: ¿mejora a sus equipos? (mismo club, con él vs sin él) ─────────
D = R[R.n_sin > 0].sort_values('n', ascending=False).reset_index(drop=True)
mejor = D[D.ppg - D.ppg_sin >= 0.25].club.tolist()
igual = D[(D.ppg - D.ppg_sin).abs() < 0.10].club.tolist()
assert mejor == ['Athletico'] and set(igual) == {'Ceará', 'LDU Quito'}, (mejor, igual)

s = Lamina('TIAGO NUNES · RESULTADOS', '5/11')
s.titulo(['¿Mejora a', 'sus equipos?'], size=58, paso=0.064)
s.texto(L, 0.752, 'Puntos por partido del mismo club, con él y con los otros técnicos de esas temporadas.',
        fontsize=14.5, fontweight='medium')
x0, x1, vmax = 0.36, 0.90, 2.0
top, paso = 0.665, 0.072
for c, lab in [(AZUL, 'con Nunes'), (GRIS, 'con otros técnicos')]:
    pass
xx = L
for c, lab in [(AZUL, 'CON NUNES'), ('#a8a39a', 'CON OTROS TÉCNICOS')]:
    p = s.pildora(xx, 0.712, lab, c, size=10.5)
    xx = s.der(p) + 0.03
for i, r in D.iterrows():
    y = top - i * paso - 0.03
    fila_club(s, r, y)
    a, b = x0 + (x1 - x0) * r.ppg / vmax, x0 + (x1 - x0) * r.ppg_sin / vmax
    s.fig.add_artist(Line2D([min(a, b), max(a, b)], [y, y], transform=s.fig.transFigure, color='#d8d2c7', lw=6,
                            solid_capstyle='round'))
    for xv, col, val in [(b, '#a8a39a', r.ppg_sin), (a, AZUL, r.ppg)]:
        s.fig.add_artist(Line2D([xv], [y], transform=s.fig.transFigure, marker='o', ms=15, color=col,
                                markeredgecolor='white', markeredgewidth=1.5))
    izq, der = (a, b) if a < b else (b, a)
    vi, vd = (r.ppg, r.ppg_sin) if a < b else (r.ppg_sin, r.ppg)
    ci, cd = (AZUL, '#8a857b') if a < b else ('#8a857b', AZUL)
    s.texto(izq - 0.022, y, f'{vi:.2f}', fontsize=12, fontweight='bold', color=ci, ha='right', va='center')
    s.texto(der + 0.022, y, f'{vd:.2f}', fontsize=12, fontweight='bold', color=cd, ha='left', va='center')
s.caja(L, 0.075, 1 - 2 * L, 0.075, color='azul')
s.texto(L + 0.025, 0.122, 'Solo en Athletico sumó claramente más que los otros técnicos del club.', fontsize=13.5,
        fontweight='bold')
s.texto(L + 0.025, 0.093, 'En LDU y Ceará, lo mismo. Sporting Cristal no entra: dirigió toda la temporada.',
        fontsize=12, color=C.INK_SUB)
s.pie(['Datos: FotMob · solo liga · "otros técnicos" = partidos de esas mismas temporadas sin Nunes',
       'Ojo: en Corinthians, Grêmio y Botafogo dirigió de 5 a 8 partidos. Es poca muestra.'])
s.guardar('carrusel/l5_mejora.png')

# ── Lámina 5: el balón ───────────────────────────────────────────────────────
arriba = (R.pos > R.pos_liga).sum()
largas = R[(R.n >= 35) & R.pos_sin.notna()]
assert arriba == 7 and (largas.pos < largas.pos_sin).all(), (arriba, largas)

s = Lamina('TIAGO NUNES · CÓMO JUEGA', '8/11')
s.titulo(['Sus equipos', 'tienen el balón'], size=58, paso=0.064)
s.texto(L, 0.752, f'En {arriba} de sus 8 clubes tuvo más posesión que el promedio de su liga.', fontsize=15,
        fontweight='medium')
s.texto(L, 0.727, 'Pero no la sube: en sus etapas largas, el club tenía más balón con otros técnicos.',
        fontsize=13.5, color=C.INK_SUB)
x0, x1, vmin, vmax = 0.36, 0.88, 40, 65
xp = lambda v: x0 + (x1 - x0) * (v - vmin) / (vmax - vmin)  # noqa: E731
top, paso = 0.665, 0.067
for i, r in R.sort_values('n', ascending=False).reset_index(drop=True).iterrows():
    y = top - i * paso
    fila_club(s, r, y)
    barra(s, x0, y, xp(r.pos) - x0, 0.026, AZUL if r.pos > r.pos_liga else NARANJA)
    s.texto(max(xp(r.pos), xp(r.pos_sin) if not np.isnan(r.pos_sin) else 0) + 0.012, y, f'{r.pos:.0f}%', fontsize=13, fontweight='bold',
            color=AZUL if r.pos > r.pos_liga else NARANJA, va='center')
    if not np.isnan(r.pos_sin):
        s.fig.add_artist(Line2D([xp(r.pos_sin)] * 2, [y - 0.019, y + 0.019], transform=s.fig.transFigure,
                                color=C.INK, lw=2.2))
yl0, yl1 = top - (len(R) - 1) * paso - 0.03, top + 0.03
s.fig.add_artist(Line2D([xp(50)] * 2, [yl0, yl1], transform=s.fig.transFigure, color=C.INK_MUTED,
                        ls=(0, (3, 3)), lw=1))
s.texto(xp(50), yl1 + 0.006, 'promedio de la liga: 50%', fontsize=9, color=C.INK_MUTED, family=MONO, ha='center')
s.fig.add_artist(Line2D([L + 0.005] * 2, [0.112, 0.138], transform=s.fig.transFigure, color=C.INK, lw=2.2))
s.texto(L + 0.02, 0.118, '= posesión del mismo club con otros técnicos (Cristal: dirigió toda la temporada)',
        fontsize=11.5, color=C.INK_SUB)
s.pie(['Datos: FotMob · solo liga · posesión promedio por partido · escudos: Wikipedia',
       'La posesión de cada equipo se compara solo contra su propia liga.'])
s.guardar('carrusel/l8_balon.png')

# ── Lámina 7: presión (recuperaciones en el último tercio, lugar en su liga) ──
PRES = [('Athletico', '2018', 'liga_brasil_2018_equipos.csv', 'Athletico Paranaense', 'athletico', 2018),
        ('Athletico', '2019', 'liga_brasil_2019_equipos.csv', 'Athletico Paranaense', 'athletico', 2019),
        ('Ceará', '2021', 'liga_brasil_2021_equipos.csv', 'Ceará', 'ceara', 2021),
        ('U. Católica', '2024', 'liga_chile_2024_equipos.csv', 'Universidad Católica', 'ucatolica', 2024),
        ('LDU Quito', '2025', 'liga_ligapro_2025_equipos.csv', 'LDU de Quito', 'lduquito', 2025)]
P = []
for club, anio, f, nombre, k, t in PRES:
    Lg = pd.read_csv('datos/' + f)
    r_ = Lg.recuperaciones_campo_rival_prom
    v = Lg.set_index('equipo').recuperaciones_campo_rival_prom[nombre]
    m = pd.read_csv(f'datos/nunes_{k}_partidos.csv')
    m = m[m.temporada == t]  # total de la temporada: todos los partidos
    con = ((m.dirigido_por_nunes == 'si') & ~m.fecha.isin(EXCLUIR.get(k, set()))).sum()
    assert con * 2 >= len(m), (club, anio)
    P.append(dict(club=club, anios=anio, lugar=int((r_ > v).sum()) + 1, total=len(Lg), con=con, de=len(m)))
E = pd.read_csv('datos/equipos_apertura2026.csv')
lug_t = int((E.recuperaciones_campo_rival_prom > E.set_index('equipo').recuperaciones_campo_rival_prom['UANL']).sum()) + 1
P = pd.DataFrame(P)
P['pct'] = 1 - (P.lugar - 1) / (P.total - 1)
print(P)

s = Lamina('TIAGO NUNES · CÓMO JUEGA', '10/11')
s.titulo(['¿Presiona', 'arriba?'], size=58, paso=0.064)
s.texto(L, 0.752, 'Depende del equipo. Lugar en su liga en balones recuperados cerca del área rival.',
        fontsize=14.5, fontweight='medium')
x0, x1 = 0.36, 0.86
top, paso = 0.660, 0.085
for i, r in P.iterrows():
    y = top - i * paso
    s.escudo(r.club, L + 0.02, y, alto_pt=24)
    s.texto(L + 0.05, y + 0.006, f'{r.club} {r.anios}', fontsize=13.5, fontweight='bold', va='center')
    s.texto(L + 0.05, y - 0.013, f'dirigió {r.con} de {r.de} partidos', fontsize=9.5, color=C.INK_MUTED,
            family=MONO, va='center')
    col = VERDE if r.pct >= 0.75 else (NARANJA if r.pct < 0.5 else '#a8a39a')
    barra(s, x0, y, (x1 - x0), 0.026, '#ebe6dd')
    barra(s, x0, y, (x1 - x0) * r.pct, 0.026, col)
    s.texto(x1 + 0.012, y, f'{r.lugar}.º de {r.total}', fontsize=13, fontweight='bold', color=col, va='center')
y = top - len(P) * paso - 0.01
s.fig.add_artist(Line2D([L, 1 - L], [y + 0.042] * 2, transform=s.fig.transFigure, color=C.PANEL_EDGE, lw=1.2))
s.escudo('UANL', L + 0.02, y, alto_pt=24)
s.texto(L + 0.05, y + 0.006, 'Tigres hoy', fontsize=13.5, fontweight='bold', va='center')
s.texto(L + 0.05, y - 0.013, 'Apertura 2026, sin Nunes', fontsize=10.5, color=C.INK_MUTED, family=MONO, va='center')
pct_t = 1 - (lug_t - 1) / (len(E) - 1)
barra(s, x0, y, (x1 - x0), 0.026, '#ebe6dd')
barra(s, x0, y, (x1 - x0) * pct_t, 0.026, AMBAR)
s.texto(x1 + 0.012, y, f'{lug_t}.º de {len(E)}', fontsize=13, fontweight='bold', color=AMBAR, va='center')
s.caja(L, 0.075, 1 - 2 * L, 0.075, color='verde')
s.texto(L + 0.025, 0.122, 'En LDU y en su segundo año en Athletico, de los que más recuperaron arriba.',
        fontsize=13, fontweight='bold')
s.texto(L + 0.025, 0.093, 'En la U. Católica, de los que menos. Tigres ya llega con esa costumbre.',
        fontsize=12, color=C.INK_SUB)
s.pie(['Datos: FotMob · recuperaciones por partido en el último tercio · temporadas donde dirigió al menos la mitad',
       'Promedio de toda la temporada (mezcla técnicos). En Liga MX incluye la liguilla de quien la jugó.'])
s.guardar('carrusel/l10_presion.png')

# ── Lámina 6: ataque y defensa contra su liga (mismo estilo que la 4) ────────
VERDE_P, NAR_P, GRIS_P = VERDE, NARANJA, '#a8a39a'
O = R.sort_values('n', ascending=False).reset_index(drop=True)
largas6 = O[O.n >= 35]
assert ((largas6.gf > largas6.liga_g) & (largas6.gc < largas6.liga_g)).all()

s = Lamina('TIAGO NUNES · CÓMO JUEGA', '9/11')
s.titulo(['¿Ataca o', 'defiende?'], size=58, paso=0.064)
s.texto(L, 0.752, 'Goles por partido de sus equipos contra el equipo promedio de su liga.', fontsize=14.5,
        fontweight='medium')
xx = L
for c, lab in [(GRIS_P, 'PROMEDIO DE SU LIGA'), (VERDE_P, 'MEJOR QUE SU LIGA'), (NAR_P, 'PEOR QUE SU LIGA')]:
    p = s.pildora(xx, 0.712, lab, c, size=10.5)
    xx = s.der(p) + 0.025
# dos columnas: goles a favor | goles en contra
cols = [('GOLES A FAVOR', 'gf', 0.375, 0.635, True), ('GOLES EN CONTRA', 'gc', 0.695, 0.955, False)]
vmin, vmax = 0.4, 2.0
start, paso, gap = 0.625, 0.055, 0.047
yrow = lambda i: start - i * paso - (gap if i >= 4 else 0)  # noqa: E731
for tit, _, a0, a1, _ in cols:
    s.texto((a0 + a1) / 2, start + 0.030, tit, fontsize=10.5, family=MONO, color=C.INK_SUB, ha='center')
for i, r in O.iterrows():
    y = yrow(i)
    fila_club(s, r, y)
    for _, campo, a0, a1, mas_es_mejor in cols:
        xp_ = lambda v: a0 + (a1 - a0) * (v - vmin) / (vmax - vmin)  # noqa: E731
        v, lg = r[campo], r.liga_g
        bien = v > lg if mas_es_mejor else v < lg
        col = VERDE_P if bien else NAR_P
        xa, xb = xp_(v), xp_(lg)
        s.fig.add_artist(Line2D([min(xa, xb), max(xa, xb)], [y, y], transform=s.fig.transFigure,
                                color='#d8d2c7', lw=5, solid_capstyle='round'))
        for xv, c in [(xb, GRIS_P), (xa, col)]:
            s.fig.add_artist(Line2D([xv], [y], transform=s.fig.transFigure, marker='o', ms=12, color=c,
                                    markeredgecolor='white', markeredgewidth=1.4))
        lado = 1 if xa >= xb else -1
        s.texto(xa + lado * 0.017, y, f'{v:.2f}', fontsize=11.5, fontweight='bold', color=col,
                ha='left' if lado > 0 else 'right', va='center')
ys = yrow(4) + 0.045
s.fig.add_artist(Line2D([L, 1 - L], [ys, ys], transform=s.fig.transFigure, color=C.PANEL_EDGE, lw=1.2))
s.texto(L, start + 0.030, '35 PARTIDOS O MÁS', fontsize=9.5, family=MONO, color=VERDE_P, fontweight='bold')
s.texto(L, yrow(4) + 0.030, '20 PARTIDOS O MENOS', fontsize=9.5, family=MONO, color=NAR_P,
        fontweight='bold')
s.caja(L, 0.075, 1 - 2 * L, 0.075, color='verde')
s.texto(L + 0.025, 0.122, 'Cuando se quedó, sus equipos anotaron más y recibieron menos que su liga.',
        fontsize=13, fontweight='bold')
s.texto(L + 0.025, 0.093, 'En sus etapas cortas, casi siempre recibió más goles que el promedio.', fontsize=12,
        color=C.INK_SUB)
s.pie(['Datos: FotMob · solo liga, solo partidos que dirigió · promedio de su liga en esas temporadas',
       'En goles en contra, menos es mejor.'])
s.guardar('carrusel/l9_ataque_defensa.png')

# ── Lámina 8: ¿qué esperar en Tigres? (números grandes) ──────────────────────
MORADO, AZUL_ = C.COLORES['morado'][0], C.COLORES['azul'][0]
s = Lamina('TIGRES · QUÉ ESPERAR', '11/11')
s.titulo(['¿Qué esperar', 'en Tigres?'], size=58, paso=0.064)
s.escudo('UANL', 1 - L - 0.05, 0.845, alto_pt=78)
s.texto(L, 0.752, 'Lo que dicen sus números y los del último torneo de Tigres.', fontsize=15, fontweight='medium')
filas8 = [
    (VERDE, f'{lug_t}.º', 'de 18', 'YA LO TIENE', 'Un equipo que recupera arriba',
     'Tigres fue de los que más balones recuperaron cerca', 'del área rival. Su LDU también: 2.º de 16.'),
    (MORADO, '14', 'de 18 goles', 'LA PIEZA CLAVE', 'Brunetta',
     'Participó en 14 de los 18 goles de Tigres: 10 goles', 'y 4 asistencias.'),
    (NARANJA, '18', 'de 25', 'EL RETO', 'Definir',
     'Tigres tuvo ocasiones para 25 goles y metió 18.', 'LDU 2026 (dirigió 19 de 40) también falló de más.'),
    (AZUL_, '34', 'partidos', 'EL TIEMPO', 'Un año de contrato',
     'Dos torneos son unos 34 partidos de liga. Sus etapas', 'buenas fueron de 35 o más.'),
]
y = 0.690
alto8 = 0.128
for col, num, sub, pill, tit, l1, l2 in filas8:
    s.fig.add_artist(Line2D([L, 1 - L], [y, y], transform=s.fig.transFigure, color=C.PANEL_EDGE, lw=1.2))
    yc = y - alto8 / 2
    s.texto(L, yc - 0.004, num, fontsize=62, fontweight='heavy', color=col, va='center')
    s.texto(L + 0.005, yc - 0.050, sub, fontsize=11, family=MONO, color=C.INK_SUB, va='center')
    xt = 0.33
    s.texto(xt, yc + 0.040, C.espaciado(pill), fontsize=9.5, family=MONO, color=col, fontweight='bold',
            va='center')
    s.texto(xt, yc + 0.010, tit, fontsize=21, fontweight='heavy', va='center')
    s.texto(xt, yc - 0.024, l1, fontsize=12.5, color=C.INK_SUB, va='center')
    s.texto(xt, yc - 0.046, l2, fontsize=12.5, color=C.INK_SUB, va='center')
    y -= alto8
s.fig.add_artist(Line2D([L, 1 - L], [y, y], transform=s.fig.transFigure, color=C.PANEL_EDGE, lw=1.2))
s.caja(L, 0.072, 1 - 2 * L, 0.062, color='ambar')
s.texto(L + 0.025, 0.110, '¿Le alcanzará un año para encajar en Tigres?', fontsize=16, fontweight='heavy')
s.texto(L + 0.025, 0.085, 'Te leemos en los comentarios.', fontsize=12.5, color=C.INK_SUB)
s.pie(['Datos: FotMob (Liga MX y ligas de sus clubes) · Sofascore (LigaPro 2026) · solo liga',
       'Contrato de un año según César Luis Merlo (acuerdo de palabra, 19 dic 2026).'])
s.guardar('carrusel/l11_que_esperar.png')


# ── Lámina 3: con tiempo, suma (versión sencilla: dos grupos y una barra por club) ─────────
largas, cortas = R[R.n >= 35], R[R.n <= 20]
assert len(largas) + len(cortas) == len(R) == 8
ppg_l = (largas.ppg * largas.n).sum() / largas.n.sum()   # promedio de todos sus partidos en ese grupo
ppg_c = (cortas.ppg * cortas.n).sum() / cortas.n.sum()
assert (largas.ppg >= 1.6).all() and (cortas.ppg < 1.6).all()
print(f'Lámina 3: largas {ppg_l:.2f} ({largas.n.sum()} partidos), cortas {ppg_c:.2f} ({cortas.n.sum()} partidos)')

s = Lamina('TIAGO NUNES · RESULTADOS', '4/11')
s.titulo(['Con tiempo,', 'le va bien'])
s.texto(L, 0.738, 'Puntos por partido de sus equipos en la liga, ordenados de la etapa más corta a la más larga.',
        fontsize=14.5)

# Barras verticales: de menos a más partidos dirigidos. Alto = puntos por partido.
D = R.sort_values('n').reset_index(drop=True)
ax = s.fig.add_axes([L, 0.235, 1 - 2 * L, 0.425])
ax.set_facecolor('none')
cols = [VERDE if n >= 35 else NARANJA for n in D.n]
ax.bar(range(len(D)), D.ppg, width=0.72, color=cols, zorder=3)
ax.set_ylim(0, 2.45)
ax.set_xlim(-0.6, len(D) - 0.4)
for y in (0.5, 1.0, 1.5, 2.0):
    ax.axhline(y, color='#e4dfd6', lw=1, zorder=1)
    ax.text(-0.62, y, f'{y:.1f}', ha='right', va='center', fontsize=10, color=C.INK_MUTED, family=MONO)
for sp in ax.spines.values():
    sp.set_visible(False)
ax.set_xticks([])
ax.set_yticks([])
inv = s.fig.transFigure.inverted()
for k, r in D.iterrows():
    ax.text(k, r.ppg + 0.06, f'{r.ppg:.2f}', ha='center', va='bottom', fontsize=17, fontweight='heavy', color=cols[k])
    xf = inv.transform(ax.transData.transform((k, 0)))[0]
    yt = inv.transform(ax.transData.transform((k, r.ppg + 0.36)))[1]
    s.escudo(r.club, xf, yt, alto_pt=30)
    s.texto(xf, 0.212, r.club.replace('Sporting ', 'S. '), fontsize=11.5, fontweight='bold', ha='center')
    s.texto(xf, 0.192, f'{r.n} partidos', fontsize=10, color=C.INK_SUB, family=MONO, ha='center')
s.texto(L, 0.163, 'menos tiempo', fontsize=11, color=NARANJA, family=MONO, fontweight='bold')
s.texto(1 - L, 0.163, 'más tiempo →', fontsize=11, color=VERDE, family=MONO, fontweight='bold', ha='right')
s.fig.add_artist(Line2D([L + 0.13, 1 - L - 0.15], [0.167, 0.167], transform=s.fig.transFigure, color='#cfc9be', lw=1.2))

# Resumen en dos números
y = 0.690
t = s.texto(L, y, f'{ppg_c:.1f}', fontsize=34, fontweight='heavy', color=NARANJA)
t2 = s.texto(s.der(t) + 0.012, y, 'en sus 4 etapas cortas', fontsize=13, color=C.INK_SUB)
t3 = s.texto(s.der(t2) + 0.04, y, f'{ppg_l:.1f}', fontsize=34, fontweight='heavy', color=VERDE)
s.texto(s.der(t3) + 0.012, y, 'en sus 4 etapas largas', fontsize=13, color=C.INK_SUB)

s.caja(L, 0.060, 1 - 2 * L, 0.078, color='verde')
s.texto(L + 0.025, 0.106, f'En 17 partidos, eso es unos {round(ppg_l * 17)} puntos contra unos {round(ppg_c * 17)}.',
        fontsize=15.5, fontweight='bold')
s.texto(L + 0.025, 0.077, 'Ojo: también puede ser al revés, que se quedó más tiempo porque ganaba.', fontsize=12.5,
        color=C.INK_SUB)
s.pie(['Datos: FotMob · solo liga, solo partidos que dirigió él · escudos: Wikipedia · victoria 3, empate 1', ''])
s.guardar('carrusel/l4_tiempo.png')
