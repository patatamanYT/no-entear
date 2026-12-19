# Tiago Nunes en LDU Quito — nota de método y cobertura

Consulta: **19 de diciembre de 2026**. Alcance: solo LigaPro / Serie A de Ecuador
(sin Copa Ecuador ni torneos CONMEBOL), temporadas completas 2025 y 2026.

## Archivos entregados

- `nunes_lduquito_partidos.csv` — 80 filas (40 partidos de liga de LDU en 2025
  y 40 en 2026), una por partido, ordenadas por fecha.
- `liga_ligapro_2025_equipos.csv` — 16 equipos.
- `liga_ligapro_2026_equipos.csv` — 16 equipos.
- Respuestas crudas en `raw/ldu/` (páginas de liga y de equipo de FotMob,
  las 80 páginas de partido `fotmob_match_<id>.html`, los JSON de estadísticas
  de equipo por temporada y la respuesta de error de SofaScore).

## Tenure verificado

- **Presentación / llegada: 6 de junio de 2025.** El Comercio y El Universo
  reportaron ese día el anuncio oficial del club en sus redes sociales, en
  reemplazo de Pablo Sánchez; Wikipedia y Transfermarkt registran la misma
  fecha de inicio (06/06/2025).
- **Salida anunciada: 16 de julio de 2026**, mediante comunicado oficial del
  club («el profesor Tiago Nunes no continuará al frente de la dirección
  técnica del plantel profesional»), reportado el mismo día por El Universo,
  Primicias y EFE (vía Swissinfo). Wikipedia y Transfermarkt registran
  16/07/2026 como fecha de fin.
- **Primer partido de liga del ciclo: 14 de junio de 2025**, Vinotinto 1-2 LDU
  (visita, fecha 16). El Comercio anticipó ese debut; Olé señaló que Nunes
  podía no estar en el banco ese día (lo dirigiría Patricio Hurtado) y
  debutar en el banco el 18 de junio vs Barcelona. FotMob registra a Nunes
  como coach en la alineación del 14 de junio. Se marca `si` desde el 14 de
  junio por ser el primer partido de liga posterior a su presentación y con
  el plantel ya a su cargo (dirigió su primer entrenamiento el 12 de junio).
- **Último partido de liga del ciclo: 15 de julio de 2026**, Universidad
  Católica 1-0 LDU (visita, fecha 19), la noche anterior al anuncio de salida.
- `dirigido_por_nunes = si` en **45 partidos**: 26 en 2025 (14 jun–21 dic) y
  19 en 2026 (20 feb–15 jul). Es la ventana de tenure completa, no solo los
  partidos con Nunes físicamente en el banco: en dos partidos de 2025
  (24 ago vs El Nacional y 30 ago vs Macará) FotMob registra como coach a
  Julián Bertazzo, asistente técnico de Nunes; la prensa de esos días sigue
  atribuyendo el equipo a Nunes. Si se quiere el subconjunto estricto de
  banco, hay que excluir esas dos fechas (y revisar el 14 jun 2025, ver
  arriba).
- Control cruzado: el subconjunto 2026 marcado `si` da 19 partidos, 8G-4E-7P,
  19 goles a favor y 15 en contra, exactamente el balance LigaPro 2026 que
  publicó EFE al anunciar su salida. El subconjunto 2025 da 13G-7E-6P,
  46-27. Sumas de temporada completa de LDU: 2025, 68-41 en 40 partidos;
  2026, 44-35 en 40; ambas coinciden con la tabla final de FotMob y con la
  suma de los 312 marcadores de cada temporada.

## Método

- Fuente principal: FotMob (liga 246 «Serie A», equipo 6721 «LDU de Quito»).
  Se extrajo el JSON `__NEXT_DATA__` embebido en las páginas públicas de liga
  (`fotmob.com/leagues/246/overview/serie?season=2025` y `?season=2026`,
  cada una con los 312 partidos de la temporada) y en cada página de partido
  (`fotmob.com/match/<id>`), con pedidos espaciados al menos 2 segundos y
  caché de cada respuesta en `raw/ldu/`. No se usó `fotmob.com/api/data/*`.
  No hubo HTTP 429 ni bloqueos de FotMob.
- `fecha` es la **fecha local ecuatoriana** (UTC-5): FotMob guarda la hora en
  UTC y los partidos nocturnos de las 19:00 locales figuran a las 00:00 UTC
  del día siguiente; se convirtió restando 5 horas. Así, el debut queda
  2025-06-14 y el último partido 2026-07-15, como los reporta la prensa local.
- `rival`, `local_visita`, `goles_favor` y `goles_contra` salen del marcador
  de la página de liga, verificado contra el marcador de cada página de
  partido (80/80 coinciden).
- `posesion_pct` es el «Ball possession» de FotMob en cada página de partido
  (entero, 80/80 partidos). El promedio de los enteros de LDU (57,1 en 2025;
  54,2 en 2026) difiere en 0,1 del promedio publicado por FotMob (57,0 y
  54,1) por redondeo partido a partido.
- Equipos por temporada: `partidos`, `goles_favor_prom` y
  `goles_contra_prom` se calculan de la tabla final de FotMob
  (goles totales / partidos, redondeo a 3 decimales). Los promedios de goles
  que FotMob publica a 1 decimal coinciden con ese cálculo.
  `posesion_pct_prom` y `recuperaciones_campo_rival_prom` son los promedios
  por partido publicados por FotMob en sus estadísticas de equipo de la
  temporada (`possession_percentage_team` y `poss_won_att_3rd_team`, este
  último «Possession won final 3rd per match», es decir posesiones ganadas
  en el tercio final), a 1 decimal, tal como los publica la fuente.
  Equipos ordenados alfabéticamente.
- Formato de la liga: 16 equipos, fase inicial de 30 fechas y fase final por
  grupos; por eso unos equipos juegan 40 partidos y otros 36 (en 2025 el
  cuadrangular de descenso; en 2026 el grupo por cupo a Sudamericana).

## Cobertura por columna y huecos

| Columna | Partidos (80) | Equipos 2025/2026 (16+16) |
|---|---|---|
| fecha / temporada / rival / local_visita / goles | completa | — |
| partidos / goles_favor_prom / goles_contra_prom | — | completa |
| posesion_pct / posesion_pct_prom | completa (80/80) | completa (16/16, ver salvedad) |
| xg_favor / xg_contra / xg_*_prom | **en blanco** | **en blanco** |
| ppda / ppda_prom | **en blanco** | **en blanco** |
| recuperaciones_campo_rival | **en blanco** | completa como promedio de temporada publicado |
| dirigido_por_nunes | completa (45 `si`, 35 `no`) | — |

Motivos de los blancos (no se estimó ni se sustituyó ninguna métrica):

- **xG**: FotMob no publica xG para la LigaPro. En las 80 páginas de partido
  no aparece ninguna estadística de goles esperados y el shotmap viene vacío;
  tampoco hay xG entre las 25 estadísticas de equipo por temporada. FBref
  cubre la Serie A ecuatoriana pero sin columnas de xG (su tabla estándar
  2025 trae posesión y goles, sin xG; el registro de tiros 2026 tampoco trae
  xG). SofaScore sí muestra xG en sus páginas, pero su API respondió
  **403 challenge** al primer pedido y se detuvo esa fuente sin reintentar
  (respuesta guardada en `raw/ldu/sofascore_team5257_events_last0.json`).
  Sitios espejo secundarios muestran xG con valores que difieren entre sí
  para el mismo partido, así que no se usaron como fuente verificable.
- **PPDA**: ninguna fuente consultada lo publica para esta liga, y no es
  computable de forma estándar con lo publicado por partido: FotMob da pases
  totales y acciones defensivas totales, pero sin el corte por zona del campo
  que define el PPDA. Un cociente de cancha completa sería otra métrica con
  el mismo nombre, así que la columna queda en blanco.
- **Recuperaciones en campo rival por partido**: FotMob no publica
  «possession won final 3rd» en la página de partido (solo como promedio de
  temporada por equipo, que sí va en los CSV de equipos). Las recuperaciones
  totales por jugador que trae la página no tienen zona, así que no se
  reconstruyó el dato por partido.

Salvedades:

- En 2025, las estadísticas de equipo de FotMob registran 39 partidos para
  Delfín y El Nacional (no 40), así que sus promedios publicados de posesión
  y recuperaciones son sobre 39 partidos, mientras `partidos` y los promedios
  de goles usan los 40 de la tabla oficial. El resto de equipos coincide.
- Los nombres de equipo son los de FotMob (p. ej. «LDU de Quito»,
  «CSD Macará», «Vinotinto del Ecuador»), consistentes entre `rival` y
  `equipo` para poder cruzar los archivos.
- Totales de partidos dirigidos en todas las competiciones que publicó la
  prensa al salir (61 a 65 según el medio) no se usaron: difieren entre sí y
  mezclan copa y Libertadores; aquí solo va liga, partido a partido.

## Fuentes (consultadas el 19 de diciembre de 2026)

Tenure:

- El Comercio, anuncio de llegada (6 jun 2025):
  https://www.elcomercio.com/deportes/futbol/tiago-nunes-es-el-nuevo-dt-de-liga-de-quito/
- El Universo, anuncio de llegada (6 jun 2025):
  https://www.eluniverso.com/deportes/campeonato-ecuatoriano/liga-de-quito-anuncia-a-tiago-nunes-como-su-nuevo-director-tecnico-nota/?outputType=amp
- Olé, asunción y posible debut en banco el 18 jun 2025; Bertazzo como asistente:
  https://www.ole.com.ar/ecuador/liga-de-quito/tiago-nunes-entrenador-brasil-asumio-liga-quito-presentacion-plantel-dirigir-partido-vs-vinotinto-ligapro_0_ZdxyXGhX9p.html
- El Universo, salida anunciada por el club (16 jul 2026):
  https://www.eluniverso.com/deportes/campeonato-ecuatoriano/liga-de-quito-confirma-la-salida-de-tiago-nunes-el-club-oficializa-el-fin-de-su-ciclo-como-entrenador-nota/
- Primicias, salida (16 jul 2026):
  https://www.primicias.ec/deportes/ligapro/liga-de-quito/tiago-nunes-deja-cargo-director-tecnico-128159/
- EFE vía Swissinfo, salida y balance LigaPro 2026 (16 jul 2026):
  https://www.swissinfo.ch/spa/liga-de-quito-anuncia-la-salida-del-técnico-brasileño-tiago-nunes/91759263
- Wikipedia, Tiago Nunes (6 jun 2025 – 16 jul 2026):
  https://en.wikipedia.org/wiki/Tiago_Nunes
- Transfermarkt, perfil de entrenador (06/06/2025 – 16/07/2026):
  https://www.transfermarkt.co.uk/tiago-nunes/profil/trainer/58610

Datos:

- FotMob, liga Serie A Ecuador (id 246), temporadas 2025 y 2026: tablas,
  312 partidos por temporada y estadísticas de equipo por temporada.
  https://www.fotmob.com/leagues/246/overview/serie?season=2025
  https://www.fotmob.com/leagues/246/overview/serie?season=2026
- FotMob, páginas de partido `https://www.fotmob.com/match/<id>` de los 80
  partidos de liga de LDU (posesión y coach registrado), cacheadas en
  `raw/ldu/`.
- FBref, Serie A Ecuador 2025 (verificación de ausencia de xG y de posesión
  por equipo): https://fbref.com/en/comps/58/2025/stats/2025-Serie-A-Stats
- SofaScore API: un pedido, respuesta 403 challenge; fuente detenida.
