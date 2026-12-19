# Tiago Nunes en Universidad Católica (Chile) — nota de datos

Consulta: **19 de diciembre de 2026**. Alcance: solo Primera División de Chile
(FotMob la nombra "Liga de Primera", liga 273), temporadas 2024 y 2025 completas.
Sin copas ni torneos continentales. Celda vacía = no verificable en las fuentes
consultadas; nunca se estimó ni se puso 0 por desconocido.

## Archivos

- `nunes_ucatolica_partidos.csv` — 60 filas: los 30 partidos de liga de la UC en
  2024 y los 30 de 2025, ordenados por fecha.
- `liga_chile_2024_equipos.csv` — 16 equipos, promedios por partido de la temporada.
- `liga_chile_2025_equipos.csv` — 16 equipos, promedios por partido de la temporada.
- `raw/ucatolica/` — caché de las respuestas crudas (68 HTML de FotMob) y el script
  `build_ucatolica.py` que genera los tres CSV desde esa caché.

## Tenencia de Nunes y criterio `dirigido_por_nunes`

- **Anuncio: 22 de marzo de 2024.** La UC anunció su llegada hasta fin de la
  temporada 2024, en reemplazo del interino Rodrigo Valenzuela; ese mismo viernes
  22 de marzo la UC jugó contra Unión La Calera (0-0) todavía dirigida por
  Valenzuela (Agencia Andina, que reproduce el anuncio del club @Cruzados del
  22-03-2024).
- **Debut: 30 de marzo de 2024**, Huachipato 0-0 Universidad Católica, fecha 6
  (Cooperativa, 30-03-2024: "debut del brasileño Tiago Nunes en la banca").
  Emol sitúa su llegada a la UC el 28 de marzo de 2024; Transfermarkt registra el
  periodo 24/03/2024–25/05/2025. Las tres fechas de inicio difieren (anuncio,
  registro, llegada), pero el primer partido dirigido es inequívoco: 30-03-2024.
- **Salida: 25 de mayo de 2025**, tras perder 1-3 de local ante Deportes La Serena
  (fecha 12), anunciada ese mismo día en conferencia junto a la directiva
  (Emol y La Tercera, 25-05-2025; Directv Sports, 25-05-2025). Ese fue su último
  partido.
- Criterio aplicado: `dirigido_por_nunes = si` si la fecha del partido está entre
  el 2024-03-30 y el 2025-05-25 inclusive. Resultado: **36 partidos de liga**
  (25 en 2024 + 11 en 2025), con 17G-7E-12P, 57 goles a favor y 41 en contra.
  Quedan `no` los 5 primeros de 2024 y los 19 últimos de 2025.
- Contexto: la prensa le atribuye 46 partidos en total en todas las competencias;
  el desglose G-E-P difiere entre fuentes (Emol: 19-10-17; 24horas y Directv
  Sports: 19-9-18). No se resolvió esa discrepancia porque excede el alcance
  (liga); el subconjunto de liga de este CSV es 17-7-12 según los marcadores de
  FotMob.

## Fuentes

Datos (FotMob, proveedor Opta según el JSON de la página de liga):

- Liga 273, temporada 2024: https://www.fotmob.com/leagues/273/overview/primera-division?season=2024
- Liga 273, temporada 2025: https://www.fotmob.com/leagues/273/overview/primera-division?season=2025
  (240 partidos y tabla de 16 equipos en cada una; de ahí salen fixture, marcadores
  y la tabla final.)
- Estadísticas de equipo por temporada (ids de torneo FotMob 22749 = 2024,
  24934 = 2025), páginas de detalle de cada métrica, p. ej.
  https://www.fotmob.com/leagues/273/stats/season/22749/teams/possession_percentage_team
  y la equivalente `poss_won_att_3rd_team` (y las de 2025 con 24934).
- Una página pública por partido de la UC: `https://www.fotmob.com/match/{id}`
  (60 en total; los ids están en los nombres de archivo de `raw/ucatolica/`).

Tenencia (prensa):

- Agencia Andina, anuncio: https://andina.pe/agencia/noticia-tiago-nunes-se-muda-a-chile-y-es-nuevo-entrenador-de-universidad-catolica-979116.aspx
- Cooperativa, debut 30-03-2024: https://www.cooperativa.cl/noticias/deportes/futbol/liga-de-primera/tiago-nunes-debuto-en-u-catolica-con-empate-ante-huachipato/2024-03-30/141925.html
- Emol, salida 25-05-2025: https://www.emol.com/noticias/Deportes/2025/05/25/1167326/tiagonunes-salida-catolica-juantagle.html
- La Tercera, salida: https://www.latercera.com/el-deportivo/noticia/nadie-esperaba-este-final-del-proceso-juan-tagle-aborda-la-salida-de-tiago-nunes-de-la-banca-de-la-uc/
- Transfermarkt, periodo 24/03/2024–25/05/2025 y 46 partidos: https://www.transfermarkt.mx/tiago-nunes/profil/trainer/58610

## Método

- No se usó `fotmob.com/api/data/*` (401, verificado el 14-12-2026). Se extrajo el
  JSON embebido `__NEXT_DATA__` de las páginas públicas de liga, de estadísticas y
  de cada partido (en la página de partido el payload parte con `{"general":`).
- Peticiones espaciadas 2 s, cada respuesta guardada en `raw/ucatolica/` antes de
  procesarla. FotMob no devolvió 429 ni bloqueos en esta extracción.
- `fecha` es la fecha local en Chile (America/Santiago) convertida desde el
  `utcTime` de FotMob; por eso algunos partidos nocturnos difieren un día respecto
  de la fecha UTC (p. ej. Deportes Iquique 2-3 UC figura 2024-04-13, no 04-14).
- En equipos, `goles_favor_prom`/`goles_contra_prom` se calcularon como
  goles de la tabla final / partidos jugados, redondeados a 3 decimales.
  `posesion_pct_prom` y `recuperaciones_campo_rival_prom` se tomaron tal como los
  publica FotMob (1 decimal). El orden de filas es el de la tabla final.
- Validaciones que pasaron: 240 fixtures por temporada y 30 partidos UC por
  temporada; marcador de cada página de partido idéntico al del fixture (60/60);
  suma de goles UC por partido = tabla final (44-34 en 2024, 44-26 en 2025);
  media de posesión UC por partido (52,6 en 2024; 54,2 en 2025) igual al promedio
  de temporada publicado por FotMob.

## Cobertura por columna

`nunes_ucatolica_partidos.csv` (60 filas):

| Columna | Cobertura |
|---|---|
| fecha, temporada, rival, local_visita, goles_favor, goles_contra | 60/60, FotMob |
| posesion_pct | 60/60, "Ball possession" de la página de cada partido (entero) |
| xg_favor, xg_contra | **en blanco 60/60** (ver abajo) |
| ppda | **en blanco 60/60** (ver abajo) |
| recuperaciones_campo_rival | **en blanco 60/60** (ver abajo) |
| dirigido_por_nunes | 60/60 (36 si, 24 no) |

`liga_chile_<temporada>_equipos.csv` (16 filas cada uno):

| Columna | Cobertura |
|---|---|
| equipo, partidos, goles_favor_prom, goles_contra_prom | 16/16, tabla final FotMob |
| posesion_pct_prom | 16/16, `possession_percentage_team` de FotMob |
| recuperaciones_campo_rival_prom | 16/16, `poss_won_att_3rd_team` de FotMob (definición abajo) |
| xg_favor_prom, xg_contra_prom | **en blanco 16/16** |
| ppda_prom | **en blanco 16/16** |

## Vacíos y por qué

- **xG**: FotMob no publica xG para la Primera División de Chile. En las 60 páginas
  de partido no hay ninguna estadística de expected goals (grupos: Top stats,
  Shots, Passes, Defence, Duels, Discipline; sin shotmap con xG), y la lista de
  estadísticas de equipo de la liga (26 métricas) no incluye expected goals.
  Alternativas revisadas el 19-12-2026: FBref devolvió **403 Forbidden** en el
  primer intento y no se volvió a insistir (sus tablas indexadas de Chile muestran
  posesión y tiros, sin columna xG); la API pública de Sofascore devolvió
  **403 (challenge)** en el primer intento y tampoco se insistió. Existen
  agregadores secundarios que muestran xG chileno, pero sin procedencia/modelo
  verificable (y FootyStats declara una fórmula propia que no es el xG de tiros),
  así que no se sustituyó la métrica: queda en blanco.
- **PPDA**: no publicado y no computable con los insumos disponibles. FotMob da
  pases totales y por mitad (propia/rival) y tackles/intercepciones/faltas
  totales, pero sin desglose por zona de las acciones defensivas ni pases del
  rival en su 60 % defensivo. Un cociente con totales de todo el campo no sería
  PPDA, así que la columna queda en blanco en partidos y en equipos.
- **Recuperaciones en campo rival**: por partido FotMob no publica la métrica
  (en la página de partido solo hay "Recoveries" totales por jugador, sin zona),
  así que en `nunes_ucatolica_partidos.csv` queda en blanco. En equipos sí se
  llenó con la métrica de temporada que FotMob publica como
  `poss_won_att_3rd_team` ("Possession won final 3rd per match"): posesiones
  ganadas en el **tercio final** por partido, no en todo el campo rival. Ojo al
  comparar con otras ligas/equipos si allá la definición es otra (p. ej. mitad
  rival completa).

## Advertencias de uso

- La fila "Universidad Católica" en los CSV de equipos es la temporada completa
  (30 partidos), no solo el tramo de Nunes; sirve como línea base de liga, igual
  que las demás filas.
- La posesión por partido es el entero que publica FotMob; los promedios de
  temporada tienen 1 decimal.
- Ningún número de estos CSV proviene de estimación: todo sale de las páginas
  cacheadas en `raw/ucatolica/` o de la división goles/partidos indicada arriba.
