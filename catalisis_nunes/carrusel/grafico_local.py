"""
COPIA LOCAL de grafico.py (skill catálisis) con ref_x/ref_y opcionales.
Gráfico editorial de dispersión (estilo ballity.com) con escudos y grupos con reglas explícitas.

Uso:
    python grafico.py config.json                 # usa la configuración tal cual
    python grafico.py config.json formato=ig lamina=2/4 min_minutos=400
Los pares clave=valor al final sobreescriben la configuración (útil para sacar varias láminas).

Ver ejemplos/delanteros_xg_vs_goles.json para una configuración completa y comentada en SKILL.md.
"""
import os
import sys
import json

import numpy as np
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib.offsetbox import OffsetImage, AnnotationBbox
from matplotlib.ticker import MaxNLocator
from matplotlib.transforms import IdentityTransform

sys.path.insert(0, '/root/.claude/plugins/synced/ed68dfc5-add7-46bf-892f-7a384fc3e860_b9804ac4-4200-42a7-bc55-d87f080eb8b0/analisis-futbol-catalisis/skills/analisis-futbol-catalisis/scripts')  # comun.py de la skill
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comun as C  # noqa: E402

if 'ipykernel' not in sys.modules and not os.environ.get('DISPLAY'):
    matplotlib.use('Agg')

# ──────────────────────────────────────────────────────────────────────────────
# 0. Configuración
# ──────────────────────────────────────────────────────────────────────────────
def leer_config(argv):
    with open(argv[1], encoding='utf-8') as f:
        cfg = json.load(f)
    for par in argv[2:]:  # sobreescrituras clave=valor
        k, v = par.split('=', 1)
        try:
            v = json.loads(v)
        except json.JSONDecodeError:
            pass
        cfg[k] = v
    return cfg


cfg = leer_config(sys.argv)
T = cfg.get('texto', {})
IG = cfg.get('formato', 'post') == 'ig'
MIN = int(cfg.get('min_minutos', 400))
MIN_SOLIDO = int(cfg.get('min_solido', 600))
CARPETA_ESCUDOS = cfg.get('carpeta_escudos', 'escudos')

# ──────────────────────────────────────────────────────────────────────────────
# 1. Datos y métricas
# ──────────────────────────────────────────────────────────────────────────────
df = pd.read_csv(cfg['csv'])
filtro = df['minutes'] >= MIN
if cfg.get('posiciones'):
    filtro &= df['position'].isin(cfg['posiciones'])
base = df[filtro].copy()


def columna(spec):
    """Valor total de una métrica: col (+ suma de 'sumar') (− resta de 'restar'). Vacíos de sumar/restar = 0."""
    v = base[spec['col']].astype(float)
    for c in spec.get('sumar', []):
        v = v + base[c].fillna(0).astype(float)
    for c in spec.get('restar', []):
        v = v - base[c].fillna(0).astype(float)
    return v


base['_xtot'], base['_ytot'] = columna(cfg['x']), columna(cfg['y'])
excluidos = base.loc[base['_xtot'].isna() | base['_ytot'].isna(), 'player'].tolist()
st = base.dropna(subset=['_xtot', '_ytot']).copy()
for eje, tot in (('x', '_xtot'), ('y', '_ytot')):
    st[eje] = st[tot] / (st['minutes'] / 90.0) if cfg[eje].get('por90', True) else st[tot]
    st[eje + 'r'] = st[eje].round(cfg[eje].get('decimales', 2))

# ──────────────────────────────────────────────────────────────────────────────
# 2. Grupos: cada uno es una regla explícita sobre la muestra completa.
#    Variables disponibles en "regla": x, y, d (= y − x), minutos, solido,
#    qx1 qx2 qx3 / qy1 qy2 qy3 (cuartiles), prom_x / prom_y (promedio ponderado por minutos),
#    p_suerte (solo si "poisson": probabilidad de que la diferencia sea pura suerte).
# ──────────────────────────────────────────────────────────────────────────────
x, y = st['x'], st['y']
ns = dict(x=x, y=y, d=y - x, minutos=st['minutes'], solido=st['minutes'] >= MIN_SOLIDO,
          qx1=x.quantile(.25), qx2=x.quantile(.5), qx3=x.quantile(.75),
          qy1=y.quantile(.25), qy2=y.quantile(.5), qy3=y.quantile(.75),
          prom_x=st['_xtot'].sum() / st['minutes'].sum() * 90 if cfg['x'].get('por90', True) else x.mean(),
          prom_y=st['_ytot'].sum() / st['minutes'].sum() * 90 if cfg['y'].get('por90', True) else y.mean())
if cfg.get('poisson'):  # y = conteo real (p. ej. goles), x = su valor esperado (p. ej. xG)
    from scipy.stats import poisson
    real, esp = st['_ytot'], st['_xtot']
    ns['p_suerte'] = pd.Series(np.where(real >= esp, poisson.sf(real - 1, esp), poisson.cdf(real, esp)),
                               index=st.index)
    st['p_suerte'] = ns['p_suerte']

GRUPOS = []
st['grupo'] = None
for g in cfg.get('grupos', []):  # el orden importa: cada jugador entra al primer grupo que cumple
    regla = eval(g['regla'], {'__builtins__': {}}, ns)  # noqa: S307 (configuración propia del usuario)
    st.loc[st['grupo'].isna() & regla, 'grupo'] = g['clave']
    borde, relleno = C.COLORES[g.get('color', 'gris')]
    GRUPOS.append({**g, 'borde': borde, 'relleno': relleno})
    print(f"{g['label']}: {st.loc[st['grupo'] == g['clave'], 'player'].tolist()}")

st['equipo_escudo'] = st['team'].map(lambda t: C.equipo_actual(t, cfg.get('equipo_manual')))
for _, r in st[st['team'].str.contains(' / ', na=False)].iterrows():
    print(f"AVISO: {r['player']} aparece como '{r['team']}'; uso el escudo de {r['equipo_escudo']}.")

# Filtro de equipos (p. ej. Liguilla): los grupos YA se calcularon contra toda la liga.
REF = dict(med_x=cfg.get('ref_x', x.median()), med_y=cfg.get('ref_y', y.median()))  # copia local: referencia fija opcional
if cfg.get('filtro_equipos'):
    st = st[st['equipo_escudo'].isin(cfg['filtro_equipos'])].copy()
    print(f"Filtro de equipos: {len(st)} jugadores")
GRUPOS = [g for g in GRUPOS if (st['grupo'] == g['clave']).any()]
color_grupo = {g['clave']: g for g in GRUPOS}

try:
    C.descargar_escudos(sorted(st['equipo_escudo'].unique()), CARPETA_ESCUDOS, cfg.get('wiki_articulos'))
except Exception as exc:  # sin internet: círculos de color
    print(f'No se pudieron descargar escudos ({exc}). Se usarán círculos.')
escudos = {e: C.cargar_escudo(e, CARPETA_ESCUDOS) for e in st['equipo_escudo'].unique()}

# ──────────────────────────────────────────────────────────────────────────────
# 3. Lienzo
# ──────────────────────────────────────────────────────────────────────────────
SANS, MONO = C.preparar_fuentes()
plt.rcParams['font.family'] = SANS
fig = plt.figure(figsize=(10.8, 13.5) if IG else (13, 12.2), dpi=200)
fig.patch.set_facecolor(C.BG)
fig.add_artist(FancyBboxPatch((0.006, 0.006), 0.988, 0.988, transform=fig.transFigure,
                              boxstyle='round,pad=0,rounding_size=0.012',
                              facecolor=C.BG, edgecolor=C.CARD_EDGE, linewidth=1.2, zorder=-10))
ax = fig.add_axes([0.09, 0.105, 0.88, 0.71] if IG else [0.075, 0.13, 0.895, 0.69])
ax.set_facecolor('none')

xr, yr = st['xr'], st['yr']
px_, py_ = (xr.max() - xr.min()) * 0.08 or 0.1, (yr.max() - yr.min()) * 0.08 or 0.1
x_min, x_max = xr.min() - px_, xr.max() + px_ * 1.4
y_min, y_max = yr.min() - py_, yr.max() + py_ * 1.4
if cfg.get('desde_cero', True):  # si los datos están cerca de 0, se muestra el 0
    if xr.min() < px_ * 3:
        x_min = min(x_min, -px_ * 0.5)
    if yr.min() < py_ * 3:
        y_min = min(y_min, -py_ * 0.6)
ax.set_xlim(x_min, x_max)
ax.set_ylim(y_min, y_max)
ax.add_patch(FancyBboxPatch((0, 0), 1, 1, transform=ax.transAxes, clip_on=False,
                            boxstyle='round,pad=0.006,rounding_size=0.012',
                            facecolor=C.PANEL, edgecolor=C.PANEL_EDGE, linewidth=1.1, zorder=0))
for s_ in ax.spines.values():
    s_.set_visible(False)
ax.xaxis.set_major_locator(MaxNLocator(6))
ax.yaxis.set_major_locator(MaxNLocator(7))
ax.tick_params(length=0, colors=C.INK_MUTED, labelsize=11, pad=10)
fig.canvas.draw()
for t in ax.get_xticks():
    if x_min < t < x_max:
        ax.axvline(t, color=C.GRID, lw=1.0, zorder=0.5)
for t in ax.get_yticks():
    if y_min < t < y_max:
        ax.axhline(t, color=C.GRID, lw=1.0, zorder=0.5)
ax.set_xlim(x_min, x_max)
ax.set_ylim(y_min, y_max)

# Líneas de referencia: mediana de la muestra completa ("jugador típico")
ref_lbl = T.get('referencia', 'típico')
ax.axvline(REF['med_x'], color='#c9c3b8', ls=(0, (3, 3)), lw=1.0, zorder=0.8)
ax.axhline(REF['med_y'], color='#c9c3b8', ls=(0, (3, 3)), lw=1.0, zorder=0.8)
textos_fijos = [
    ax.text(REF['med_x'] + (x_max - x_min) * 0.006, y_max - (y_max - y_min) * 0.012,
            (ref_lbl if "ref_x" in cfg else f"{ref_lbl}: {REF['med_x']:.2f}"), color=C.INK_MUTED, fontsize=8.5, family=MONO, ha='left', va='top'),
    ax.text(x_max - (x_max - x_min) * 0.006, REF['med_y'] + (y_max - y_min) * 0.006,
            (ref_lbl if "ref_y" in cfg else f"{ref_lbl}: {REF['med_y']:.2f}"), color=C.INK_MUTED, fontsize=8.5, family=MONO, ha='right', va='bottom'),
]
if cfg.get('diagonal'):  # solo tiene sentido si x e y están en las mismas unidades (p. ej. xG y goles)
    lo, hi = max(x_min, y_min), min(x_max, y_max)
    ax.plot([lo, hi], [lo, hi], color='#b3ada2', ls=(0, (5, 4)), lw=1.1, zorder=0.9)
    p0, p1 = ax.transData.transform([(0, 0), (1, 1)])
    ang = np.degrees(np.arctan2(p1[1] - p0[1], p1[0] - p0[0]))
    d_lbl = hi - (hi - lo) * 0.08
    textos_fijos.append(ax.text(d_lbl, d_lbl + (y_max - y_min) * 0.008, cfg['diagonal'], color=C.INK_MUTED,
                                fontsize=9, family=MONO, rotation=ang, rotation_mode='anchor', ha='center',
                                va='bottom', zorder=2))

# ──────────────────────────────────────────────────────────────────────────────
# 4. Escudos
# ──────────────────────────────────────────────────────────────────────────────
ESC_PT = {True: 21, False: 16} if IG else {True: 24, False: 19}
for _, r in st.iterrows():
    dest = r['grupo'] is not None
    img = escudos.get(r['equipo_escudo'])
    if img is None:
        ax.scatter(r['xr'], r['yr'], s=150, color=color_grupo[r['grupo']]['borde'] if dest else '#a8a39a',
                   edgecolors='white', linewidths=1.2, zorder=6)
        continue
    oi = OffsetImage(img, zoom=ESC_PT[dest] / img.shape[0], alpha=1.0 if dest else 0.85)
    oi.image.axes = ax
    ax.add_artist(AnnotationBbox(oi, (r['xr'], r['yr']), frameon=False, pad=0, zorder=6 if dest else 5))

# ──────────────────────────────────────────────────────────────────────────────
# 5. Cajas de grupo → etiquetas (colocación automática) → píldoras
# ──────────────────────────────────────────────────────────────────────────────
LABEL_MANUAL = {k: tuple(v) for k, v in cfg.get('label_manual', {}).items()}
fig.canvas.draw()
ren = fig.canvas.get_renderer()
PX = fig.dpi / 72.0
panel = ax.get_window_extent(ren)


def bb_de(artista, patch=False):
    b = artista.get_window_extent(ren)
    pad = 0.42 * artista.get_fontsize() * PX if patch else 0
    return np.array([b.x0 - pad, b.y0 - pad, b.x1 + pad, b.y1 + pad])


def bb_escudo(r):
    cx, cy = ax.transData.transform((r['xr'], r['yr']))
    rad = ESC_PT[r['grupo'] is not None] / 2 * PX
    return np.array([cx - rad, cy - rad, cx + rad, cy + rad])


def choca(bb, obst, margen=2.0):
    m = margen * PX
    if bb[0] < panel.x0 + 4 or bb[2] > panel.x1 - 4 or bb[1] < panel.y0 + 4 or bb[3] > panel.y1 - 4:
        return True
    return any(bb[0] < o[2] + m and bb[2] > o[0] - m and bb[1] < o[3] + m and bb[3] > o[1] - m for o in obst)


def candidatos(rad):
    c = []
    for dist, linea in ((rad + 5, False), (rad + 20, True), (rad + 38, True), (rad + 60, True),
                        (rad + 85, True), (rad + 115, True), (rad + 150, True)):
        for a in (0, 180, 30, 150, -30, -150, 90, -90, 60, 120, -60, -120,
                  15, 165, -15, -165, 45, 135, -45, -135):
            t = np.radians(a)
            ha = 'left' if np.cos(t) > 0.3 else 'right' if np.cos(t) < -0.3 else 'center'
            c.append((dist * np.cos(t), dist * np.sin(t) * 0.8, ha, linea))
    return c


obst = [bb_escudo(r) for _, r in st.iterrows()] + [bb_de(t) for t in textos_fijos]
etiquetas = {}


def poner_etiqueta(r, extra=()):
    dest = r['grupo'] is not None
    estilo = dict(fontsize=(11 if IG else 11.5) if dest else (8.5 if IG else 9),
                  fontweight='bold' if dest else 'medium', color=C.INK if dest else C.NEUTRO_TXT,
                  va='center', zorder=8)
    manual = r['player'] in LABEL_MANUAL
    opciones = [LABEL_MANUAL[r['player']]] if manual else candidatos(ESC_PT[dest] / 2)
    xy = (r['xr'], r['yr'])
    for i, (dx, dy, ha, linea) in enumerate(opciones):
        t = ax.annotate(r['player'], xy=xy, xytext=(dx, dy), textcoords='offset points', ha=ha, **estilo)
        bb = bb_de(t)
        if manual or not choca(bb, obst + list(extra)):
            break
        t.remove()
        if i == len(opciones) - 1:  # sin hueco: primera opción, sin línea
            print(f"AVISO: no encontré hueco para {r['player']} (fíjalo en label_manual)")
            dx, dy, ha, linea = opciones[0][0], opciones[0][1], opciones[0][2], False
            t = ax.annotate(r['player'], xy=xy, xytext=(dx, dy), textcoords='offset points', ha=ha, **estilo)
            bb = bb_de(t)
    if linea:
        t.remove()
        t = ax.annotate(r['player'], xy=xy, xytext=(dx, dy), textcoords='offset points', ha=ha,
                        arrowprops=dict(arrowstyle='-', color='#aaa59b', lw=0.8, shrinkA=1,
                                        shrinkB=ESC_PT[dest] / 2 + 1), **estilo)
    obst.append(bb)
    etiquetas[r['player']] = bb


# a) Cajas ajustadas a los escudos de cada grupo
PAD = (10 if IG else 12) * PX
cajas = {}
for g in GRUPOS:
    bbs = np.array([bb_escudo(r) for _, r in st[st['grupo'] == g['clave']].iterrows()])
    x0, y0, x1, y1 = bbs[:, 0].min() - PAD, bbs[:, 1].min() - PAD, bbs[:, 2].max() + PAD, bbs[:, 3].max() + PAD
    cajas[g['clave']] = np.array([x0, y0, x1, y1])
    ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0, transform=IdentityTransform(),
                                boxstyle=f'round,pad=0,rounding_size={14 * PX}', facecolor=g['relleno'],
                                edgecolor=g['borde'], linewidth=1.8, alpha=0.95, zorder=1.5, clip_on=False))
    dentro = [r['player'] for _, r in st[st['grupo'] != g['clave']].iterrows()
              if x0 <= ax.transData.transform((r['xr'], r['yr']))[0] <= x1
              and y0 <= ax.transData.transform((r['xr'], r['yr']))[1] <= y1]
    if dentro:
        print(f"AVISO: la caja '{g['clave']}' cubre a jugadores que no son del grupo: {dentro} "
              f"(revisa la regla: probablemente el corte es arbitrario)")

# b) Etiquetas de los miembros (pueden salir de su caja, no entrar a otras)
for g in GRUPOS:
    ajenas = [c for k, c in cajas.items() if k != g['clave']]
    for _, r in st[st['grupo'] == g['clave']].iterrows():
        poner_etiqueta(r, extra=ajenas)

# c) Etiquetas del resto, en gris: nunca dentro de una caja. Puntos casi iguales comparten etiqueta.
obst.extend(cajas.values())
neutros = st[st['grupo'].isna()].copy()
tol_x, tol_y = (x_max - x_min) * 0.013, (y_max - y_min) * 0.011


def cerca_de(r, excluir=()):
    return neutros[(abs(neutros['xr'] - r['xr']) <= tol_x) & (abs(neutros['yr'] - r['yr']) <= tol_y)
                   & ~neutros.index.isin(list(excluir))]


# etiquetas_grises: true (todas), false (ninguna) o lista de nombres a mostrar
EG = cfg.get('etiquetas_grises', True)
if EG is not True:
    neutros = neutros[neutros['player'].isin(EG if isinstance(EG, list) else [])]
es_manual = neutros.apply(lambda r: ' · '.join(cerca_de(r)['player']) in LABEL_MANUAL, axis=1)
usados = set()
for i, r in pd.concat([neutros[es_manual], neutros[~es_manual]]).iterrows():
    if i in usados:
        continue
    cerca = cerca_de(r, usados)
    usados.update(cerca.index)
    r = r.copy()
    r['player'] = ' · '.join(cerca['player'])
    r['xr'], r['yr'] = cerca['xr'].mean(), cerca['yr'].mean()
    poner_etiqueta(r)

# d) Píldoras en el borde de cada caja (la posición que menos tape)
inv = ax.transData.inverted()
obst_pill = [bb_escudo(r) for _, r in st.iterrows()] + list(etiquetas.values()) + [bb_de(t) for t in textos_fijos]


def solape(bb):
    return sum(max(0, min(bb[2], o[2]) - max(bb[0], o[0])) * max(0, min(bb[3], o[3]) - max(bb[1], o[1]))
               for o in obst_pill)


def pildora(xd, yd, texto, ha, color):
    return ax.text(xd, yd, texto, ha=ha, va='center', fontsize=8.6, fontweight='bold', color='white', zorder=9,
                   bbox=dict(boxstyle='round,pad=0.42,rounding_size=0.75', facecolor=color, edgecolor='none'))


for g in GRUPOS:
    x0, y0, x1, y1 = cajas[g['clave']]
    xc = (x0 + x1) / 2
    mejor = None
    for px2, py2, ha in ((x0 + 14 * PX, y0, 'left'), (x0 + 14 * PX, y1, 'left'), (x1 - 14 * PX, y0, 'right'),
                         (x1 - 14 * PX, y1, 'right'), (xc, y1, 'center'), (xc, y0, 'center')):
        xd, yd = inv.transform((px2, py2))
        p = pildora(xd, yd, g['label'], ha, g['borde'])
        bb = bb_de(p, patch=True)
        costo = solape(bb) + (1e9 if bb[0] < panel.x0 or bb[2] > panel.x1 or bb[3] > panel.y1 else 0)
        p.remove()
        if mejor is None or costo < mejor[0]:
            mejor = (costo, xd, yd, ha)
        if costo == 0:
            break
    p = pildora(mejor[1], mejor[2], g['label'], mejor[3], g['borde'])
    obst_pill.append(bb_de(p, patch=True))

def texto_eje(e):
    """'OCASIONES | goles que deberían caer por partido' -> 'O C A S I O N E S  ·  goles…  →'"""
    if '|' in e:
        corto, largo = (s.strip() for s in e.split('|', 1))
        return f'{C.espaciado(corto)}  ·  {largo}  →'
    return f'{e}  →'


ax.set_xlabel(texto_eje(cfg['x'].get('eje', cfg['x']['col'])), color=C.INK, fontsize=12, fontweight='bold', labelpad=14)
ax.set_ylabel(texto_eje(cfg['y'].get('eje', cfg['y']['col'])), color=C.INK, fontsize=12, fontweight='bold', labelpad=14)

# ──────────────────────────────────────────────────────────────────────────────
# 6. Encabezado y pie. En los textos se puede usar {n}, {min}, {n_equipos}.
# ──────────────────────────────────────────────────────────────────────────────
fmt = dict(n=len(st), min=MIN, n_equipos=len(cfg.get('filtro_equipos') or []))
MARCA = cfg.get('marca', 'catálisis')
L = 0.04 if IG else 0.03
Y = (dict(marca=0.962, titulo=0.905, sub1=0.868, sub2=0.846) if IG
     else dict(marca=0.955, titulo=0.895, sub1=0.858, sub2=0.836))
fig.canvas.draw()
inv_f = fig.transFigure.inverted()
t_m = fig.text(L, Y['marca'], MARCA, fontsize=17, fontweight='heavy', color=C.INK, ha='left', va='baseline')
fig.canvas.draw()
xm = inv_f.transform(t_m.get_window_extent())[1][0]
fig.text(xm + 0.008, Y['marca'], '|', fontsize=15, color='#c8c2b7', ha='left', va='baseline')
fig.text(xm + 0.024, Y['marca'] + 0.001, C.espaciado(T.get('encabezado', '').format(**fmt)), family=MONO,
         fontsize=10.5, color=C.INK_SUB, ha='left', va='baseline')
if cfg.get('lamina'):
    fig.text(1 - L, Y['marca'], cfg['lamina'], family=MONO, fontsize=11, color=C.INK_SUB, ha='right', va='baseline')

xx = L
titulo = T.get('titulo', ['Eje X', 'vs', 'Eje Y'])
for i, palabra in enumerate(titulo):
    t = fig.text(xx, Y['titulo'], palabra + (' ' if i < len(titulo) - 1 else ''), fontsize=40 if IG else 44,
                 fontweight='heavy', color=C.VS_GRIS if palabra.lower() == 'vs' else C.INK, ha='left',
                 va='baseline')
    fig.canvas.draw()
    xx = inv_f.transform(t.get_window_extent())[1][0]
if T.get('pildora'):
    fig.text(xx + 0.02, Y['titulo'] + 0.004, T['pildora'].format(**fmt), fontsize=15, fontweight='bold',
             color='white', ha='left', va='baseline',
             bbox=dict(boxstyle='round,pad=0.45,rounding_size=0.8', facecolor=C.INK, edgecolor='none'))
if T.get('sub1'):
    fig.text(L, Y['sub1'], T['sub1'].format(**fmt), fontsize=13 if IG else 14, color=C.INK,
             fontweight='medium', ha='left', va='baseline')
if T.get('sub2'):
    fig.text(L, Y['sub2'], T['sub2'].format(**fmt), fontsize=12.5 if IG else 13, color=C.INK_SUB,
             ha='left', va='baseline')
pie = [p.format(**fmt) for p in T.get('pie', [])]
if excluidos and not IG:
    pie.append(f"Sin {', '.join(excluidos)}: faltan datos")
for i, linea in enumerate(pie[:2]):
    fig.text(L, 0.030 - 0.016 * i, linea, family=MONO, fontsize=9.5 if IG else 9, color=C.INK_MUTED,
             ha='left', va='baseline')
fig.text(1 - L, 0.014, MARCA, family=MONO, fontsize=9.5 if IG else 9, color=C.INK_MUTED, ha='right', va='baseline')
if excluidos:
    print(f'Excluidos por falta de datos: {excluidos}')

salida = cfg.get('salida', 'grafico.png').format(min=MIN, formato='ig' if IG else 'post')
plt.savefig(salida, dpi=fig.dpi, facecolor=C.BG)
print(f'Guardado: {salida}')
if IG:
    print(f'Para Instagram: {C.guardar_1080(salida)}')
plt.close(fig)
