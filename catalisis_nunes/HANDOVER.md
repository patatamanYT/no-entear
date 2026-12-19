# Handover — Carrusel "¿Cómo encaja Tiago Nunes en Tigres?" (catálisis)

Fecha: 19 dic 2026 · Rama: `claude/loving-brown-rni1mq` · Carpeta: `catalisis_nunes/`

Este documento es para que otra persona o IA **revise el análisis y el carrusel** sin la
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

## 5. Carrusel: plan y estado

| # | Lámina | Estado |
|---|---|---|
| 1 | Portada: ¿Cómo encaja Nunes en Tigres? (citar "según reportan…") | Pendiente |
| 2 | ¿Quién es Tiago Nunes? (logros + línea de tiempo de 8 clubes) | **Hecha** (`lamina2_quien_es_nunes_1080.png`) |
| 3 | Con tiempo funciona, y defiende bien | Pendiente |
| 4 | Tigres ya presiona arriba (recuperaciones en tercio final, Tigres vs. liga) | Pendiente |
| 5 | Brunetta vs. la liga (xA vs. xG, con escudos) | Pendiente |
| 6 | El hueco son los laterales (xA/centros vs. defensa) | Pendiente |
| 7 | El delantero (tiros vs. recuperaciones arriba) | Pendiente |
| 8 | El mismo problema: genera pero no define (LDU 2026 y Tigres, cada uno vs. su liga) | Pendiente |

Además: caption pendiente (ver `references/caption.md` de la skill). Foto de Nunes pendiente:
se propuso ponerla arriba a la derecha de la lámina 2. Candidata: `Tiago Nunes 2021.png`
(Wikimedia Commons); **falta revisar la licencia y poner el crédito**. No usar la imagen de
Superdeportivo de la captura.

---

## 6. Qué revisar con más cuidado (posibles puntos débiles)

1. **El corte de 10 meses en la lámina 2.** Sporting Cristal queda en 11.3 meses porque se tomó
   como inicio el **1 dic 2022** (la nota dice "dic 2022"; Wikipedia: nombrado el 17 nov 2022; su
   primer partido de liga fue el 5 feb 2023). Si se mide desde el primer partido, Cristal queda en
   ~9 meses y el remate "donde se quedó más de 10…" cambia. Lo mismo con Corinthians: se tomó
   **1 ene 2020** como inicio aproximado. ¿Conviene medir en partidos dirigidos en lugar de meses?
2. **"Ocho clubes en ocho años"** (2018–2026) y **"46 años"**: verificar.
3. **Ceará** se agregó al final. El usuario pasó el archivo (38 partidos; los goles cuadran con la
   tabla 2021), pero no tiene `nota_ceara.md` de procedencia como las demás etapas.
4. **"Recuperaciones en campo rival"** en realidad es **tercio final**. Revisar que el texto
   publicado diga "cerca del área rival" o "en el último tercio", no "en campo rival".
5. **Percentiles de jugadores:** los vacíos se excluyen. Si un vacío en realidad es 0 (p. ej.
   recuperaciones en tercio final de un central), el percentil de los demás queda inflado.
6. **Minutos mezclados** de Monreal y E. Gómez (incluyen Necaxa y Puebla).
7. **Comparar entre ligas:** las posesiones y los goles se comparan **contra su propia liga**, nunca
   entre ligas. El xG de Sofascore no es comparable con el de FotMob.
8. **"PJ"** en la lámina 2: ¿es lo bastante claro para un aficionado o mejor "partidos"?
9. **Datos sin verificar que no deben publicarse todavía:** que Botafogo era el campeón vigente de
   la Libertadores 2024; el anuncio oficial de Tigres; las comparaciones de estilo del hilo
   (Sampaoli, Diniz…).
10. Lo que **no se puede medir** con estos datos: presión real (PPDA, presiones), conducciones,
    pases progresivos, velocidad de los centrales, xG de los equipos de Nunes (salvo Botafogo).
    Cualquier afirmación sobre "intensidad" o jugadores "fríos" no tiene respaldo.
