# Handover — Carrusel "¿Cómo encaja Tiago Nunes en Tigres?" (catálisis)

Fecha: 19 dic 2026 · Rama: `claude/loving-brown-rni1mq` · Carpeta: `catalisis_nunes/`

Este documento es para que otra persona o IA **revise el análisis y el carrusel** (versión 3, centrada en Nunes: ver sección 5) sin la
conversación original. Explica qué se pidió, qué hay en los datos, qué se concluyó y con qué
números, qué está hecho, qué falta y qué conviene revisar con más cuidado.

---

## 1. Contexto y reglas del usuario

- **Para qué es:** un carrusel de Instagram para la cuenta **catálisis** (análisis de futbol) sobre
  la llegada de Tiago Nunes a Tigres (UANL, Liga MX).
- **Regla principal del usuario: todo tiene que salir de datos.** El punto de partida fue un hilo
  de X de un aficionado (@PavlinhoR, 18 dic 2026) con opiniones sobre Nunes. El hilo **solo sirve
  como hipótesis** que se comprueban o se descartan; nada del hilo se publica si no se puede medir.
- **Estilo (skill `analisis-futbol-catalisis`):**
  - Lenguaje de aficionado, nada técnico ("ocasiones", no "xG/90").
  - **Sin dobles sentidos** en español de México: revisar títulos, píldoras y caption.
  - Grupos con reglas explicables, sin vender suerte como habilidad.
  - Diseño estilo ballity: fondo crema, píldoras, título grande, escudos reales de Wikipedia.
  - Formato Instagram: 1080×1350; se sube la copia `_1080.png`.
- Los scripts de estilo de la skill están en
  `~/.claude/plugins/.../analisis-futbol-catalisis/scripts/` (`comun.py`, `grafico.py`, `portada.py`).

## 2. Estado del anuncio (para la portada)

**No es oficial.** Hay reportes de periodistas:
- Edu Torres y Willy González (según el usuario).
- César Luis Merlo (X, captura del usuario): "acuerdo de palabra para que firme por un año".

Redacción sugerida mientras no haya comunicado del club: *"Según reportan…"*. No se pudo
verificar en Wikipedia, que todavía registra su último cargo en LDU (salida: 16 jul 2026).

---

## 3. Archivos

```
catalisis_nunes/
├── HANDOVER.md                      ← este documento
├── lamina_quien_es.py               ← genera la lámina 2/8
├── lamina2_quien_es_nunes.png       ← versión grande
├── lamina2_quien_es_nunes_1080.png  ← la que se sube a Instagram
├── analisis/
│   ├── nunes_etapas.py              ← Nunes por club vs. sin él vs. su liga
│   └── perfil_tigres.py             ← percentiles de jugadores de Tigres vs. su posición en la liga
├── escudos/                         ← escudos de Wikipedia (9 clubes)
└── datos/                           ← todos los datos del usuario + notas de procedencia
```

Cómo correr (desde `catalisis_nunes/`; requiere pandas, numpy, matplotlib, pillow, scipy):
```bash
python lamina_quien_es.py datos
python analisis/nunes_etapas.py
python analisis/perfil_tigres.py        # corte de 600 min
python analisis/perfil_tigres.py 450    # para Ozziel, Loroña y G. Martínez
```

### Datos (todos los consiguió el usuario; la fuente principal es FotMob)

| Archivo | Qué es | Ojo |
|---|---|---|
| `jugadores_apertura2026.csv` | 400 jugadores de la Liga MX, Apertura 2026, J1–J17, 90+ min | Sin presiones, conducciones ni pases progresivos (vacíos). `recuperaciones_campo_rival` = **tercio final**, vacía en 183/400. `centros_precisos` vacía en 170/400 |
| `equipos_apertura2026.csv` | 18 equipos Liga MX: goles, xG, posesión, recuperaciones en tercio final | Recuperaciones = promedio del torneo completo; **incluye liguilla** para los 8 clasificados (Tigres no clasificó) |
| `xg_tigres_apertura2026.csv` | Tigres partido a partido, Apertura 2026, con xG | Coincide exacto con `equipos_apertura2026.csv` |
| `plantilla_tigres_clausura2026.csv` | Jugadores de Tigres, **Clausura 2026** (ene–abr) | Torneo distinto al Apertura |
| `resultados_tigres_clausura2026_j1-j14.csv` | Resultados del Clausura 2026 | Solo J1–J14; la plantilla tiene 17 partidos |
| `refuerzos_tigres_apertura2026.csv` | Martínez, Gómez y Monreal: solo sus minutos con Tigres | En `jugadores_apertura2026.csv` sus minutos **suman el club anterior** |
| `nunes_<club>_partidos.csv` (8) | Partidos de liga de cada temporada en la que estuvo, con `dirigido_por_nunes` si/no | Solo liga. xG casi inexistente (solo 5 partidos de Botafogo y 1 de Ceará) |
| `liga_<pais>_<año>_equipos.csv` (11) | Tabla por equipo de cada liga/temporada (promedios) | Temporada completa: **mezcla técnicos**. LigaPro 2026 y Chile 2025 traen columnas extra de Sofascore |
| `nota_*.md` | Procedencia, cortes y verificaciones de cada etapa | Leer `nota_nunes_datos.md` primero |

Partidos excluidos del cálculo de Nunes: `2023-02-05` (Cristal, walkover no jugado) y
`2025-08-24`, `2025-08-30` (LDU, dirigió el asistente).

---

## 4. Hallazgos (con su número y de dónde sale)

### A. Nunes por club (solo liga, solo partidos que dirigió) — `analisis/nunes_etapas.py`

| Club | Meses | Partidos | Pts/partido | Posesión | Pts/partido del mismo club sin él |
|---|---|---|---|---|---|
| Athletico 2018–19 | 16 | 56 | **1.68** | 55% | 1.35 |
| Corinthians 2020 | 8 | 8 | 1.12 | 54% | 1.40 |
| Grêmio 2021 | 2 | 7 | 0.29 | 62% | 1.32 |
| Ceará 2021 | 7 | 20 | 1.30 | 47% | 1.33 |
| Sporting Cristal 2023 | 11 | 35 | **1.94** | 58% | — (dirigió toda la temporada) |
| Botafogo 2023 | 3 | 5 | 0.80 | 55% | 1.82 |
| U. Católica 2024–25 | 14 | 36 | **1.61** | 53% | 1.92 |
| LDU Quito 2025–26 | 13 | 43 | **1.70** | 54% | 1.66 |

Conclusiones:
1. **Con tiempo funciona:** en las 4 etapas de más de 10 meses sacó 1.6 o más puntos por
   partido. En las 4 cortas, entre 0.29 y 1.30. Las cortas son muestras chicas (5–20 partidos).
2. **Sus equipos tienen el balón, pero él no lo aumenta.** En 7 de 8 etapas tuvo más posesión que
   el promedio de su liga (Ceará es la excepción, con 47%). En las etapas largas, el mismo club
   tenía un poco más de balón sin él. Esto contradice el "no busca la posesión" del hilo solo a
   medias.
3. **Presión alta, no siempre.** Recuperaciones en tercio final, lugar en la liga (temporada
   completa, mezcla técnicos): LDU 2º/16 en 2025 y 2026, Athletico 2019 4º/20, U. Católica 13º y
   9º/16, Ceará 8º/20.
4. **"Deja espacios atrás"** solo se ve en las etapas cortas. LDU 2026 fue la mejor defensa de la
   LigaPro (0.88 goles en contra por partido); con Nunes, 0.79.
5. Rendimientos que cita el hilo (Cristal 60%, Botafogo 42%, UC 49%, LDU 57%) **no cuadran solo con
   la liga** (65%, 27%, 54%, 57%). Lo más probable es que el hilo incluya copas.

### B. LDU 2026 con datos de Sofascore (`liga_ligapro_2026_equipos.csv`)
Temporada completa; Nunes dirigió 19 de 40. 3º en tiros, 5º en xG (1.26, igual al promedio),
**14º/16 en ocasiones claras falladas (65%)** y anotó por debajo de su xG. Se parece a Tigres:
genera, pero no define. **No comparar el xG de Sofascore con el de FotMob (Liga MX).**

### C. Tigres Apertura 2026 vs. la liga
- xG a favor 25.3, goles 18. Probabilidad de quedarse tan abajo por pura mala suerte: ≈0.08
  (Poisson). xG en contra 27.0, goles en contra 25 (normal).
- Puntos: 18. Puntos esperados por xG (simulación Poisson partido a partido): ≈22.6.
- Lugar en la liga: xG a favor 9º, xG en contra 12º (1.59 vs. promedio 1.51), goles 16º,
  posesión 9º (51%), **recuperaciones en tercio final 2º (4.2; promedio 3.5)**.
- De visita: 0.67 goles a favor por partido (1.28 de xG) contra 1.70 de xG en contra.

### D. Jugadores de Tigres vs. su posición en toda la liga — `analisis/perfil_tigres.py`
Percentil por 90 minutos, mínimo 600 minutos (450 para Ozziel, Loroña y G. Martínez).
- **Brunetta (AM):** 100 en xA, 95 en xG, 93 en pases clave, 98 en toques en el área, 84 en
  recuperaciones en tercio final. 10 goles y 4 asistencias = 14 participaciones (confirma el hilo).
- **Delantero:** Aguirre (32 años): 4 en toques en el área, 16 en tiros, 26 en recuperaciones
  arriba. G. Martínez: 72 en tiros, 7 en recuperaciones arriba. Respalda pedir un 9 que presione.
- **Laterales:** Garza, M. Laínez y Loroña defienden bien (62–93 en entradas+intercepciones), pero
  están en 2–6 en centros y en xA. **Es el hueco más claro para el sistema de Nunes.**
- **Contradicen al hilo:** Alan Franco (77 en duelos, 83 en recuperaciones; el hilo lo vendería);
  Emiliano Gómez (el hilo lo ve beneficiado, pero está en 12 en recuperaciones arriba y en 21 en xG).
- **No concluyentes:** Ozziel (ataca bien, recupera poco, 557 min); Araujo (defiende en la media,
  crea poco); Lainez (recupera mucho, xG en 14, 0 goles); Joaquim (94 en duelos; no hay datos de
  velocidad ni de salida).
- Clausura 2026 (otro torneo): Correa tuvo 14 participaciones (6+8) y Brunetta 11. Correa no está
  en Tigres en el Apertura.

### E. Datos verificados fuera del paquete (Wikipedia, en.wikipedia.org)
- Nació el 15 feb 1980 en Santa Maria, RS (46 años). Fue preparador físico desde 2003. Interino de
  Athletico desde el 27 jun 2018, en lugar de Fernando Diniz.
- Títulos: Sudamericana 2018 y Copa do Brasil 2019 (Athletico); también Paranaense 2018 y
  Gaúcho 2021 (estatales) y la J.League Cup/Sudamericana Championship 2019.
- Libertadores 2025 con LDU: octavos vs. Botafogo 0-1 / 2-0; cuartos vs. São Paulo 2-0 / 1-0;
  semifinal vs. Palmeiras **3-0 / 0-4** (global 3-4).
- Ceará: 30 ago 2021 – 25 mar 2022. Fechas de las demás etapas en `lamina_quien_es.py` (`ETAPAS`).

---

## 5. Carrusel actual (versión 3, centrada en Nunes)

**Objetivo del usuario:** presentar al nuevo técnico. Que la gente lo conozca, vea cómo juegan sus
equipos y qué se puede esperar de Tigres con él. **No** es un análisis del plantel de Tigres: Tigres
solo aparece como contexto (lámina 7, como referencia, y lámina 8).

| # | Archivo (`carrusel/`) | Título | Mensaje | Cómo se genera |
|---|---|---|---|---|
| 1 | `l1_portada_1080.png` | Tiago Nunes llega a Tigres | ¿Quién es, cómo juega, qué esperar? | `portada.py` de la skill + `l1_portada.json` |
| 2 | `l2_quien_es_1080.png` | ¿Quién es Tiago Nunes? | Títulos, Libertadores 2025, 8 clubes con partidos dirigidos | `lamina_quien_es.py` |
| 3 | `l3_etapas_1080.png` | Partidos vs Puntos | 35+ partidos → 1.6+ pts/partido; 20 o menos → peor | `grafico.py` de la skill + `l3_etapas.json` |
| 4 | `l4_mejora_1080.png` | ¿Mejora a sus equipos? | Mismo club con él vs otros técnicos: solo Athletico claramente mejor | `laminas_nunes.py` |
| 5 | `l5_balon_1080.png` | Sus equipos tienen el balón | 7/8 por encima del 50% de su liga, pero no sube la posesión del club | `laminas_nunes.py` |
| 6 | `l6_ataque_defensa_1080.png` | ¿Ataca o defiende? | Etapas largas: anota más y recibe menos que su liga | `laminas_nunes.py` |
| 7 | `l7_presion_1080.png` | ¿Presiona arriba? | Depende: LDU 2.º, Athletico 2019 4.º, UC 2024 13.º; Tigres hoy 2.º | `laminas_nunes.py` |
| 8 | `l8_que_esperar_1080.png` | ¿Qué esperar en Tigres? | 2.º recuperando · Brunetta 14/18 · 18 goles de 25 esperados · un año = 34 partidos | `laminas_nunes.py` |

Para regenerar (desde `catalisis_nunes/`):
```bash
python lamina_quien_es.py datos && cp lamina2_quien_es_nunes*.png carrusel/   # renombrar a l2_quien_es*
python carrusel/laminas_nunes.py
python <skill>/scripts/grafico.py carrusel/l3_etapas.json
python <skill>/scripts/portada.py carrusel/l1_portada.json
```
`carrusel/estilo.py` replica el sistema visual de la skill para las láminas de barras.
`carrusel/grafico_local.py` es una copia de `grafico.py` con líneas de referencia fijas (`ref_x`/`ref_y`).
`carrusel/extra_tigres/` y `carrusel/alternativas/` son versiones descartadas; no forman parte del carrusel.

**Reacción del usuario:** le gustó la 4. Pidió rehacer la 6 (antes era dispersión) y la 8 (antes eran
cajas de texto); ya están rehechas, sin su visto bueno final.

**Pendiente:** foto de Nunes en la lámina 2 (candidata `Tiago Nunes 2021.png` de Wikimedia Commons;
revisar licencia y crédito), caption (ver `references/caption.md` de la skill).

## 6. Qué revisar (pedido: oportunidades de mejora)

**Contenido / datos**
1. Lámina 4: "con otros técnicos" mezcla periodos distintos (antes y después de él) y muestras chicas
   (Corinthians 8, Grêmio 7, Botafogo 5). ¿Se entiende sin malinterpretar?
2. Lámina 5: la posesión del club "sin él" incluye otros técnicos de las mismas temporadas. Ceará es
   la única etapa bajo 50%.
3. Lámina 6: el promedio de liga está ponderado por los partidos que dirigió en cada temporada.
4. Lámina 7: recuperaciones = **último tercio**, promedio de temporada completa (mezcla técnicos).
   Solo se muestran temporadas donde dirigió al menos la mitad. Perú 2023 no tiene el dato.
5. Lámina 8: "LDU 2026 también falló de más" usa Sofascore (temporada completa, 19/40 con él).
   "Un año = 34 partidos" depende del reporte de Merlo (acuerdo de palabra, no oficial).
6. Lo que **no** se puede medir con estos datos: sistema táctico, presión real (PPDA), uso de
   laterales. No afirmar nada de eso.
7. Exclusiones: por club, no por fecha (bug corregido: el 30-08-2025 hubo partido de LDU y de la UC).

**Diseño / lenguaje**
8. Lenguaje de aficionado y **sin dobles sentidos** (español de México). Revisar cada título y nota.
9. Consistencia entre láminas: 2, 4, 5, 6 y 7 usan filas con escudo; 3 es dispersión; 8 números grandes.
10. Legibilidad en celular (1080×1350): tamaños de letra de pies y etiquetas mono.
11. ¿Sobra o falta alguna lámina para el objetivo "conocer al técnico"?
