"""
Lámina "¿Quién es Tiago Nunes?" (carrusel catálisis, 1080x1350).
Datos: trayectoria y títulos de Wikipedia; puntos por partido calculados de los
archivos nunes_*_partidos.csv (solo liga, solo partidos que dirigió él).

Uso:  python lamina_quien_es.py [carpeta_datos]
"""
import os
import sys
import glob
from datetime import date

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle
from matplotlib.offsetbox import OffsetImage, AnnotationBbox

SKILL = glob.glob('/root/.claude/plugins/synced/*/analisis-futbol-catalisis/skills/analisis-futbol-catalisis/scripts')
sys.path.insert(0, SKILL[0] if SKILL else os.path.dirname(os.path.abspath(__file__)))
import comun as C  # noqa: E402

DATOS = sys.argv[1] if len(sys.argv) > 1 else 'datos'
LAMINA = '2/8'
MARCA = 'catálisis'

# ── Etapas en primera división (fechas: Wikipedia + notas de datos) ──────────────
# (club, archivo de partidos, inicio, fin, país)
ETAPAS = [
    ('Athletico',        'athletico',       date(2018, 6, 27), date(2019, 11, 5),  'BRA'),
    ('Corinthians',      'corinthians',     date(2020, 1, 1),  date(2020, 9, 11),  'BRA'),
    ('Grêmio',           'gremio',          date(2021, 4, 21), date(2021, 7, 4),   'BRA'),
    ('Ceará',            'ceara',              date(2021, 8, 30), date(2022, 3, 25),  'BRA'),
    ('Sporting Cristal', 'sportingcristal', date(2022, 12, 1), date(2023, 11, 11), 'PER'),
    ('Botafogo',         'botafogo',        date(2023, 11, 16), date(2024, 2, 22), 'BRA'),
    ('U. Católica',      'ucatolica',       date(2024, 3, 22), date(2025, 5, 25),  'CHI'),
    ('LDU Quito',        'lduquito',        date(2025, 6, 6),  date(2026, 7, 16),  'ECU'),
]
# Partidos que no cuentan: walkover no jugado (Cristal) y 2 de LDU con el asistente en la banca
EXCLUIR = {'2023-02-05', '2025-08-24', '2025-08-30'}


def puntos_por_partido(clave):
    if clave is None:
        return None, 0
    m = pd.read_csv(os.path.join(DATOS, f'nunes_{clave}_partidos.csv'))
    m = m[(m.dirigido_por_nunes == 'si') & ~m.fecha.isin(EXCLUIR)]
    pts = np.where(m.goles_favor > m.goles_contra, 3, np.where(m.goles_favor == m.goles_contra, 1, 0))
    return pts.mean(), len(m)


filas = []
for club, clave, ini, fin, pais in ETAPAS:
    ppg, n = puntos_por_partido(clave)
    meses = (fin - ini).days / 30.44
    filas.append(dict(club=club, ini=ini, fin=fin, pais=pais, ppg=ppg, n=n, meses=meses))
E = pd.DataFrame(filas)
for _, r in E.iterrows():
    print(f"{r.club:17s} {r.meses:5.1f} meses  {r.n:3d} PJ  {'—' if r.ppg is None else round(r.ppg, 2)}")

largas = E[(E.meses > 10) & E.ppg.notna()]
cortas = E[(E.meses <= 10) & E.ppg.notna()]
assert (largas.ppg >= 1.6).all() and (cortas.ppg < 1.6).all(), 'El texto del remate ya no cuadra con los datos'
mas_larga = E.loc[E.meses.idxmax()]

# ── Figura ────────────────────────────────────────────────────────────────────
SANS, MONO = C.preparar_fuentes()
plt.rcParams['font.family'] = SANS
fig = plt.figure(figsize=(10.8, 13.5), dpi=200)
fig.patch.set_facecolor(C.BG)
fig.add_artist(FancyBboxPatch((0.006, 0.006), 0.988, 0.988, transform=fig.transFigure,
                              boxstyle='round,pad=0,rounding_size=0.012',
                              facecolor=C.BG, edgecolor=C.CARD_EDGE, linewidth=1.2, zorder=-10))
L = 0.06
inv = fig.transFigure.inverted()


def borde_der(t):
    fig.canvas.draw()
    return inv.transform(t.get_window_extent())[1][0]


# Encabezado
t = fig.text(L, 0.955, MARCA, fontsize=17, fontweight='heavy', color=C.INK, va='baseline')
xm = borde_der(t)
fig.text(xm + 0.008, 0.955, '|', fontsize=15, color='#c8c2b7', va='baseline')
fig.text(xm + 0.024, 0.956, C.espaciado('TIGRES · EL NUEVO TÉCNICO'), family=MONO, fontsize=10.5,
         color=C.INK_SUB, va='baseline')
fig.text(1 - L, 0.955, LAMINA, family=MONO, fontsize=11, color=C.INK_SUB, ha='right', va='baseline')

# Título
fig.text(L - 0.004, 0.872, '¿Quién es', fontsize=66, fontweight='heavy', color=C.VS_GRIS, va='baseline')
fig.text(L - 0.004, 0.800, 'Tiago Nunes?', fontsize=66, fontweight='heavy', color=C.INK, va='baseline')
fig.text(L, 0.758, 'Brasileño, 46 años. Empezó como preparador físico y llegó a primera',
         fontsize=17, color=C.INK, fontweight='medium', va='baseline')
fig.text(L, 0.733, 'como interino en Athletico, en 2018.',
         fontsize=17, color=C.INK, fontweight='medium', va='baseline')

# ── Tres tarjetas de logros ──
logros = [
    ('verde',  'CAMPEÓN', 'Copa Sudamericana', '2018 · Athletico'),
    ('verde',  'CAMPEÓN', 'Copa de Brasil', '2019 · Athletico'),
    ('azul',   'SEMIFINAL', 'Libertadores', '2025 · LDU Quito'),
]
w, h, gap, y0 = (1 - 2 * L - 2 * 0.02) / 3, 0.115, 0.02, 0.585
for i, (col, pill, titulo, sub) in enumerate(logros):
    x0 = L + i * (w + gap)
    borde, relleno = C.COLORES[col]
    fig.add_artist(FancyBboxPatch((x0, y0), w, h, transform=fig.transFigure,
                                  boxstyle='round,pad=0,rounding_size=0.012',
                                  facecolor=relleno, edgecolor=borde, linewidth=1.6))
    fig.text(x0 + 0.018, y0 + h - 0.030, pill, fontsize=10.5, fontweight='bold', color='white', va='baseline',
             bbox=dict(boxstyle='round,pad=0.4,rounding_size=0.8', facecolor=borde, edgecolor='none'))
    fig.text(x0 + 0.018, y0 + 0.042, titulo, fontsize=17, fontweight='heavy', color=C.INK, va='baseline')
    fig.text(x0 + 0.018, y0 + 0.016, sub, family=MONO, fontsize=10, color=C.INK_SUB, va='baseline')
fig.text(L, y0 - 0.024, 'En la Libertadores 2025 eliminó a Botafogo y São Paulo, y le ganó 3-0 a Palmeiras en la ida.',
         fontsize=12, color=C.INK_SUB, va='baseline')

# ── Línea de tiempo ──
fig.text(L, 0.515, 'Ocho clubes en ocho años', fontsize=24, fontweight='heavy', color=C.INK, va='baseline')
fig.text(L, 0.490, 'Cuánto duró en cada uno y cuántos puntos sacó por partido en la liga',
         fontsize=13, color=C.INK_SUB, va='baseline')

ax = fig.add_axes([0.255, 0.125, 0.685, 0.345])
ax.set_facecolor(C.PANEL)
for s in ax.spines.values():
    s.set_visible(False)
n = len(E)
x_ini, x_fin = 2018.3, 2027.2
ax.set_xlim(x_ini, x_fin)
ax.set_ylim(n - 0.4, -0.6)
for yr in range(2019, 2027):
    ax.axvline(yr, color=C.GRID, lw=1, zorder=0)
ax.set_xticks(range(2019, 2027))
ax.set_xticklabels([str(y) for y in range(2019, 2027)], family=MONO, fontsize=10, color=C.INK_MUTED)
ax.tick_params(length=0, pad=6)
ax.set_yticks([])


def anio(d):
    return d.year + (d.timetuple().tm_yday - 1) / 365.25


VERDE, NARANJA, GRIS = C.COLORES['verde'][0], C.COLORES['naranja'][0], C.COLORES['gris'][0]
for i, r in E.iterrows():
    a, b = anio(r.ini), anio(r.fin)
    if r.ppg is None or pd.isna(r.ppg):
        col, txt = GRIS, 'sin datos de liga'
        ax.add_patch(Rectangle((a, i - 0.28), b - a, 0.56, facecolor=C.COLORES['gris'][1], edgecolor=GRIS,
                               hatch='////', linewidth=1.0, zorder=2))
    else:
        col = VERDE if r.meses > 10 else NARANJA
        txt = f'{r.ppg:.2f} pts · {r.n} PJ'
        ax.add_patch(Rectangle((a, i - 0.28), b - a, 0.56, facecolor=col, edgecolor='none', zorder=2))
    # texto a la derecha de la barra (o a la izquierda si no cabe)
    if b + 0.08 + 1.25 < x_fin:
        ax.text(b + 0.08, i, txt, fontsize=11.5, fontweight='bold' if r.ppg is not None and not pd.isna(r.ppg) else 'normal',
                color=col if col != GRIS else C.INK_SUB, va='center', ha='left')
    else:
        ax.text(a - 0.08, i, txt, fontsize=11.5, fontweight='bold', color=col, va='center', ha='right')

# Nombres y escudos a la izquierda del panel
y_axes = ax.get_position()
for i, r in E.iterrows():
    yf = inv.transform(ax.transData.transform((x_ini, i)))[1]
    fig.text(0.245, yf, f'{r.club}', fontsize=12.5, fontweight='bold', color=C.INK, ha='right', va='center')
    fig.text(0.245, yf - 0.0145, f"{r.meses:.0f} meses", family=MONO, fontsize=9, color=C.INK_MUTED,
             ha='right', va='center')
    esc = C.cargar_escudo(r.club, 'escudos', alto_px=120)
    if esc is not None:
        fig.add_artist(AnnotationBbox(OffsetImage(esc, zoom=30 / max(esc.shape[:2])), (L + 0.012, yf),
                                      xycoords='figure fraction', frameon=False, pad=0))
    else:
        fig.add_artist(Circle((L + 0.012, yf), 0.0115, transform=fig.transFigure,
                              facecolor=C.PANEL_EDGE, edgecolor='none'))
        fig.text(L + 0.012, yf, r.club[:2].upper(), fontsize=8, fontweight='bold', color=C.INK_SUB,
                 ha='center', va='center')

# Leyenda en píldoras
xp = 0.255
for col, lab in [(VERDE, 'más de 10 meses'), (NARANJA, '10 meses o menos')]:
    p = fig.text(xp, 0.081, lab, fontsize=10.5, fontweight='bold', color='white', va='baseline',
                 bbox=dict(boxstyle='round,pad=0.4,rounding_size=0.8', facecolor=col, edgecolor='none'))
    xp = borde_der(p) + 0.025

# Remate
fig.text(L, 0.052, f'Su etapa más larga duró {mas_larga.meses:.0f} meses. Donde se quedó más de 10, '
         f'sacó 1.6 o más puntos por partido.', fontsize=12.5, fontweight='bold', color=C.INK, va='baseline')

fig.text(L, 0.022, 'Datos: FotMob (solo liga, solo partidos que dirigió) · trayectoria y títulos: Wikipedia · '
         'escudos: Wikipedia', family=MONO, fontsize=8, color=C.INK_MUTED, va='baseline')
fig.text(1 - L, 0.022, MARCA, family=MONO, fontsize=8, color=C.INK_MUTED, ha='right', va='baseline')

salida = 'lamina2_quien_es_nunes.png'
plt.savefig(salida, dpi=fig.dpi, facecolor=C.BG)
print('Guardado:', salida, '\nPara Instagram:', C.guardar_1080(salida))
