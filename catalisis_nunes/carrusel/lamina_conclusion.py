"""Láminas 12 (conclusión) y 13 (cierre con pregunta) del carrusel de Tiago Nunes.
Correr desde catalisis_nunes/:  python carrusel/lamina_conclusion.py

Prácticas aplicadas (investigadas dic 2026):
- La penúltima lámina hace el resumen y la última es una llamada a la acción, nunca un callejón sin salida
  (ManyChat, Jeff Bullas, Sendible).
- Un titular que dice la conclusión, una sola gráfica, y solo se resalta lo que apoya el titular;
  todo lo demás en neutro (think-cell, Storytelling with Data, NewsWhip).
"""
import os
import sys

from matplotlib.lines import Line2D
from matplotlib.patches import FancyBboxPatch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estilo import Lamina, C, L, MONO  # noqa: E402

TOTAL = 13
W = 1 - 2 * L
VERDE = C.COLORES['verde'][0]
NEUTRO = '#cfc9be'

# (club, partidos de liga que dirigió, puntos por partido) — lámina 4
ETAPAS = [('Athletico', 56, 1.68), ('LDU Quito', 43, 1.70), ('U. Católica', 36, 1.61), ('Sporting Cristal', 35, 1.94),
          ('Ceará', 20, 1.30), ('Corinthians', 8, 1.12), ('Grêmio', 7, 0.29), ('Botafogo', 5, 0.80)]
UN_ANIO = 34
largas = [e for e in ETAPAS if e[1] >= 35]
cortas = [e for e in ETAPAS if e[1] < 35]
ppg_l = sum(n * p for _, n, p in largas) / sum(n for _, n, p in largas)
ppg_c = sum(n * p for _, n, p in cortas) / sum(n for _, n, p in cortas)

# ── Lámina 12: conclusión ──────────────────────────────────────────────────
s = Lamina('TIAGO NUNES · CONCLUSIÓN', f'12/{TOTAL}')
s.titulo(['Puede funcionar,', 'si le dan tiempo'])
s.subtitulo(f'Cuando dirigió 35 partidos o más, sacó {ppg_l:.1f} puntos por partido. Con menos, {ppg_c:.1f}.',
            'Barra: partidos que dirigió en cada club. Número: puntos por partido.')

x0, wmax, nmax = L + 0.235, 0.52, 60
xp = lambda n: x0 + wmax * n / nmax  # noqa: E731
top, paso, alto = 0.640, 0.055, 0.030
for i, (club, n, ppg) in enumerate(ETAPAS):
    y = top - i * paso
    larga = n >= 35
    s.escudo(club, L + 0.016, y, alto_pt=26)
    s.texto(L + 0.045, y, club, fontsize=14, fontweight='bold', va='center', color=C.INK if larga else C.INK_SUB)
    s.fig.add_artist(FancyBboxPatch((x0, y - alto / 2), xp(n) - x0, alto, transform=s.fig.transFigure,
                                    boxstyle='round,pad=0,rounding_size=0.005',
                                    facecolor=VERDE if larga else NEUTRO, edgecolor='none'))
    s.texto(xp(n) + 0.014, y, f'{ppg:.1f}', fontsize=17, fontweight='heavy', va='center',
            color=C.INK if larga else C.INK_SUB)
    s.texto(1 - L, y, f'{n} part.', fontsize=11, color=C.INK_MUTED, family=MONO, va='center', ha='right')
y_fin = top - (len(ETAPAS) - 1) * paso
s.fig.add_artist(Line2D([xp(UN_ANIO)] * 2, [y_fin - 0.030, top + 0.034], transform=s.fig.transFigure, color=C.INK,
                        lw=1.6, ls=(0, (4, 3))))
s.texto(xp(UN_ANIO), top + 0.044, f'un año en Tigres ≈ {UN_ANIO} partidos', fontsize=12, fontweight='bold',
        ha='center')

s.remate('Con un año de contrato, queda justo en el límite.',
         'Ojo: no sabemos si le fue bien porque se quedó, o si se quedó porque le iba bien.', color='verde')
s.pie(['Datos: FotMob · solo liga, solo partidos que dirigió él · escudos: Wikipedia',
       'Contrato de un año según César Luis Merlo (acuerdo de palabra, no oficial).'])
s.guardar('carrusel/l12_conclusion.png')

# ── Lámina 13: cierre (pregunta + comentar, compartir, guardar) ────────────
s = Lamina('TIAGO NUNES · TU TURNO', f'13/{TOTAL}')
s.titulo(['¿Le alcanzará', 'un año?'], y=0.815, size=76, paso=0.088)
s.escudo('UANL', 1 - L - 0.085, 0.775, alto_pt=150)
s.texto(L, 0.630, 'Tigres ya recupera el balón arriba como', fontsize=18, fontweight='medium')
s.texto(L, 0.600, 'sus mejores equipos, pero le falta gol', fontsize=18, fontweight='medium')
s.texto(L, 0.570, 'en los extremos y él necesita tiempo.', fontsize=18, fontweight='medium')
s.texto(L, 0.520, '¿Tú qué crees? Te leemos en los comentarios.', fontsize=16, color=C.INK_SUB)

acciones = [('Comenta', '¿funciona o no en Tigres?', VERDE), ('Comparte', 'con quien tenga dudas de Nunes', C.COLORES['azul'][0]),
            ('Guarda', 'y lo revisamos al final de su primer torneo', C.COLORES['naranja'][0])]
y = 0.420
for verbo, detalle, col in acciones:
    s.caja(L, y - 0.043, W, 0.086, color=None, lw=1.2)
    s.fig.add_artist(FancyBboxPatch((L, y - 0.043), 0.012, 0.086, transform=s.fig.transFigure,
                                    boxstyle='round,pad=0,rounding_size=0.004', facecolor=col, edgecolor='none'))
    s.texto(L + 0.040, y, verbo, fontsize=22, fontweight='heavy', va='center')
    s.texto(L + 0.270, y, detalle, fontsize=15, color=C.INK_SUB, va='center')
    y -= 0.108
t = s.texto(L, 0.075, 'catálisis', fontsize=32, fontweight='heavy')
s.texto(s.der(t) + 0.022, 0.075, 'futbol explicado con datos', fontsize=16, color=C.INK_SUB)
s.guardar('carrusel/l13_cierre.png')
