# Tiago Nunes en Brasil — nota de método y cobertura

Consulta de fuentes: **19 de diciembre de 2026**. Alcance: solo Campeonato
Brasileiro Série A (sin estaduales, Copa do Brasil ni torneos continentales).
Temporada completa de liga de cada club en la que Nunes dirigió partidos de
Série A, con flag `dirigido_por_nunes` partido a partido.

## Archivos

| Archivo | Filas | Contenido |
|---|---:|---|
| `nunes_botafogo_partidos.csv` | 38 | Botafogo, Série A 2023 |
| `nunes_gremio_partidos.csv` | 38 | Grêmio, Série A 2021 |
| `nunes_corinthians_partidos.csv` | 38 | Corinthians, Série A 2020 (jugada ago 2020–feb 2021) |
| `liga_brasil_2023_equipos.csv` | 20 | Promedios por partido, Série A 2023 |
| `liga_brasil_2021_equipos.csv` | 20 | Promedios por partido, Série A 2021 |
| `liga_brasil_2020_equipos.csv` | 20 | Promedios por partido, Série A 2020 |

No se creó archivo de liga 2024 ni partidos Botafogo 2024: Nunes salió el
22-feb-2024 y la Série A 2024 empezó el 13-abr-2024, así que dirigió **0
partidos de liga en 2024** (en 2024 solo dirigió Carioca y la fase previa de
Libertadores, fuera de alcance). Por la misma razón no hay temporada 2019 de
Corinthians: fue anunciado en nov-2019 para asumir en 2020 y no dirigió
partidos de la Série A 2019.

## Fechas exactas de gestión (verificadas en ≥2 fuentes por club)

### Botafogo — 16-nov-2023 a 22-feb-2024
- Anunciado el 16-nov-2023 con contrato hasta fin de 2025; ya había dirigido
  el entrenamiento del 15-nov y debutó el 23-nov-2023 vs Fortaleza.
- Despedido el 22-feb-2024, al día siguiente del 1-1 vs Aurora (Libertadores),
  según nota oficial del club reproducida por la prensa.
- **Liga: 5 partidos** (23-nov a 06-dic-2023, jornadas 29 y 35–38):
  0G-4E-1P, GF 5, GA 7, posesión media 54.8%, xG 5.79 a favor / 6.05 en contra.
- Fuentes: Trivela (anuncio y despido, con la nota del club), Wikipedia EN,
  Xinhua (despido). Transfermarkt registra el alta el 15-nov-2023 (día del
  primer entrenamiento); se usa la fecha del anuncio oficial, 16-nov.

### Grêmio — 21-abr-2021 a 04-jul-2021
- Anunciado el 21-abr-2021 (anuncio oficial del club, contrato hasta dic-2022),
  en reemplazo de Renato Gaúcho. Debutó el 24-abr-2021 en el Gauchão.
- Salida anunciada la noche del 04-jul-2021 tras perder 0-1 vs Atlético-GO,
  en común acuerdo, según comunicado oficial de gremio.net y la colectiva del
  vicepresidente Marcos Herrmann.
- **Liga: 7 partidos** (30-may a 04-jul-2021; las jornadas 2 y 5 se jugaron
  después, ya sin él): 0G-2E-5P, GF 4, GA 10, posesión media 61.7%.
  xG solo en 1 de los 7 (ver cobertura).
- Fuentes: gremio.net (salida oficial), 365Scores (anuncio del club),
  Rádio Grenal, Wikipedia EN/PT. Transfermarkt registra 22-abr a 05-jul
  (desfase de un día en ambos extremos); se usan las fechas del anuncio y del
  comunicado oficial.

### Corinthians — anunciado 07-nov-2019, en funciones ene-2020 a 11-sep-2020
- Anunciado el 07-nov-2019 para la temporada 2020; presentado el 06-ene-2020
  y asumió el equipo desde el inicio de 2020.
- Despedido el 11-sep-2020, al día siguiente de perder 0-2 vs Palmeiras,
  según nota oficial del club reproducida por la prensa ("asumió a inicios de
  2020… agradecemos los servicios desde enero").
- **Liga: 8 partidos** (12-ago a 10-sep-2020, jornadas 2–9; la jornada 1 se
  jugó el 30-sep, ya sin él): 2G-3E-3P, GF 11, GA 12, posesión media 54.2%.
  xG solo en 1 de los 8 (ver cobertura).
- Fuentes: Wikipedia PT/EN, Meu Timão (nota oficial de despido), OneFootball/
  Central do Timão (anuncio 07-nov-2019 y presentación 06-ene-2020),
  Transfermarkt (01-ene-2020 a 11-sep-2020).

El flag `dirigido_por_nunes` no se asignó solo por fechas: se verificó contra
el campo de entrenador de la alineación de cada partido en FotMob
(`content.lineup.*.coach.name == "Tiago Nunes"`), y coincide exactamente con
los intervalos anteriores en los tres clubes (5, 7 y 8 partidos). Técnicos del
resto de cada temporada según ese mismo campo — Botafogo 2023: Luis Castro 12,
Bruno Lage 12, Lucio Flavio 8, Claudio Cacapa 1; Grêmio 2021: Luiz Felipe
Scolari 16, Vagner Mancini 14, Thiago Gomes 1; Corinthians 2020: Vagner
Mancini 23, Coelho 7.

## Método y fuentes de datos

- **FotMob (primaria).** Liga 268 (Série A). De las páginas públicas de liga
  por temporada (`fotmob.com/leagues/268/fixtures/serie-a?season=AAAA`) se
  extrajo el JSON embebido (`__NEXT_DATA__`): calendario completo (380
  partidos/temporada), marcadores y tabla. De cada página pública de partido
  (`fotmob.com/match/{id}`, 114 partidos: 38 por club) se extrajo el mismo
  JSON embebido: posesión (`BallPossesion`), xG (`expected_goals`) cuando
  existe, y entrenador. No se usó `fotmob.com/api/data/*`.
- **Agregados de liga por equipo**: JSON de estadísticas de equipo que la
  propia página de liga enlaza (`data.fotmob.com/stats/268/season/{id}/…`):
  posesión media, xG total y xG concedido total por equipo. Promedios =
  total / 38 partidos; goles a favor/contra salen de la tabla de la liga
  (GF/GA) divididos entre 38. La posesión agregada se validó contra la media
  de los 38 partidos del club foco: Botafogo 48.1 (media de partidos 48.0),
  Grêmio 51.9 (51.9), Corinthians 49.8 (49.8).
- **FBref (contraste).** Se contrastaron tabla y posesión (p. ej. Botafogo
  2023: 58-37 en goles y 48.1% de posesión, coincidentes). En las páginas
  actuales de FBref para la Série A **no hay columnas de xG** (ni en el log de
  partidos de Corinthians 2020 ni en shooting de Grêmio 2021 / Botafogo
  2023), así que FBref no pudo completar el xG faltante. Un intento de acceso
  directo a fbref.com fue cortado por el servidor (conexión cerrada sin
  respuesta); no se reintentó por esa vía ni se buscó circunvalar el bloqueo:
  el contraste se hizo con las páginas leídas vía buscador.
- **Fechas**: `fecha` es la fecha local del partido (America/Sao_Paulo,
  UTC-3, sin horario de verano en estas temporadas), convertida desde el
  `utcTime` de FotMob. Por eso algunos partidos nocturnos caen el día
  anterior al UTC (p. ej. Coritiba–Botafogo, 29-nov-2023).
- **Ritmo y caché**: peticiones a FotMob espaciadas ≥2 s, secuenciales, sin
  ningún HTTP 429/403/401 en FotMob. Todas las respuestas crudas están en
  `raw/brasil/` (páginas de liga 2020/2021/2023/2024, 114 páginas de partido,
  JSON de agregados y los scripts `fetch_*.py` / `build_*.py` usados).
- Regla aplicada en todo: valor no verificable = celda vacía, nunca 0 ni
  estimación. Los 0 que aparecen son verificados (marcadores).

## Cobertura por columna y club

| Columna | Botafogo 2023 | Grêmio 2021 | Corinthians 2020 |
|---|---|---|---|
| fecha, rival, local_visita, goles | 38/38 | 38/38 | 38/38 |
| posesion_pct | 38/38 | 38/38 | 38/38 |
| xg_favor / xg_contra | **38/38** | **2/38** (solo 04-jul-2021 vs Atlético-GO y 09-nov-2021 vs Fluminense) | **5/38** (12-ago-2020, 03-oct-2020, 13-ene-2021, 25-ene-2021, 10-feb-2021) |
| ppda | 0/38 (vacío) | 0/38 (vacío) | 0/38 (vacío) |
| recuperaciones_campo_rival | 0/38 (vacío) | 0/38 (vacío) | 0/38 (vacío) |
| dirigido_por_nunes | 38/38 (5 sí) | 38/38 (7 sí) | 38/38 (8 sí) |

Liga por equipos: goles y posesión 20/20 en las tres temporadas; xG
promedio 20/20 solo en 2023 y vacío en 2020/2021; `ppda_prom` y
`recuperaciones_campo_rival_prom` vacíos en las tres.

### Por qué el xG 2020/2021 está casi vacío
FotMob solo publica xG en partidos sueltos de esas temporadas (su
`coverageLevel` es "ratings", sin xG, en el resto). Sus agregados de temporada
lo confirman: la suma de xG a favor de los 20 equipos es 963.1 en 2023
(igual a la suma de xG concedido, 963.1: cobertura completa), pero solo
176.1 en 2020 (944 goles en la liga) y 84.4 en 2021 (842 goles; además falta
Athletico Paranaense en la lista, 19 equipos). Esos agregados son parciales y
**no** se usaron como promedio de temporada: en `liga_brasil_2020/2021` el xG
quedó vacío en vez de publicar un promedio falso. En los CSV de partidos se
dejaron los pocos xG por partido que FotMob sí publica, con el resto vacío;
no son comparables como serie completa ni contra el xG 2023 de Botafogo.
FBref tampoco publica xG de la Série A en estas temporadas (ver arriba), y no
se encontró otra fuente verificable y completa para 2020/2021 en el alcance
de este paquete.

### Por qué PPDA y recuperaciones en campo rival están vacíos
- **PPDA**: ninguna de las dos fuentes lo publica para la Série A en estas
  temporadas, y FotMob por partido no publica los insumos por zona que la
  métrica requiere (pases permitidos en la zona defensiva rival ni acciones
  defensivas por zona). Calcularlo con pases totales sería un proxy distinto
  con el mismo nombre, así que quedó vacío.
- **Recuperaciones en campo rival**: FotMob publica como agregado de
  temporada "posesión ganada en el tercio final por partido"
  (`poss_won_att_3rd_team`, p. ej. Botafogo 2023 en el JSON cacheado), pero
  eso es tercio final, no campo rival (mitad rival), y no existe por partido.
  No se sustituyó una métrica por otra: la columna quedó vacía en partidos y
  en liga. El JSON crudo de ese agregado quedó en `raw/brasil/` por si se
  quiere usar con su nombre correcto en otro archivo.

## Huecos y advertencias para el análisis
- La comparación Nunes vs liga con xG solo es sólida en **Botafogo 2023**
  (5 partidos de Nunes con xG completo y promedios de liga completos). En
  Grêmio 2021 y Corinthians 2020 la comparación debe hacerse con goles y
  posesión; el xG de Nunes ahí es 1 partido de 7 y 1 de 8 respectivamente.
- Muestras de Nunes en liga muy cortas (5, 7 y 8 partidos) y en contextos
  extremos (Botafogo en caída libre al final de 2023; Grêmio último en 2021).
- Posesión de FotMob vs FBref difiere a veces en 1 punto por redondeo/
  proveedor (p. ej. Corinthians en Grêmio, 15-ago-2020: 52 FotMob, 53 FBref);
  se mantuvo FotMob en todo el paquete por consistencia.
- La temporada "2020" terminó el 25-feb-2021; `temporada=2020` en partidos
  de ene/feb-2021 es correcto (es la Série A 2020).

## Fuentes consultadas (19-dic-2026)
- FotMob, Série A (liga 268), temporadas 2020/2021/2023/2024:
  https://www.fotmob.com/leagues/268/fixtures/serie-a?season=2023 (y
  `season=2021`, `season=2020`, `season=2024`); partidos en
  https://www.fotmob.com/match/{id}; agregados enlazados desde la página de
  liga en data.fotmob.com/stats/268/season/{seasonId}/.
- FBref (contraste): https://fbref.com/en/comps/24/2023/ ;
  https://fbref.com/en/squads/bf4acd28/2020/matchlogs/all_comps/schedule/ ;
  https://fbref.com/en/squads/d5ae3703/2021/matchlogs/c24/shooting/
- Botafogo anuncio: https://trivela.com.br/brasil/campeonato-brasileiro/botafogo-anuncia-tiago-nunes/
- Botafogo despido: https://trivela.com.br/brasil/botafogo-anuncia-demissao-tiago-nunes/
  y https://english.news.cn/20240223/f6d3c1cefedc487fb3da2c876c75e3e8/c.html
- Grêmio anuncio: https://www.365scores.com/pt-br/news/magazine/apos-demissao-de-renato-portaluppi-gremio-anuncia-contratacao-de-tiago-nunes/
- Grêmio salida oficial: https://gremio.net/news/detalhes/24456/tiago-nunes-deixa-o-comando-tecnico-do-gremio
  y https://www.radiogrenal.com.br/gremio-perde-para-atletico-go-e-tecnico-tiago-nunes-e-demitido-apos-o-jogo/
- Corinthians anuncio/presentación: https://onefootball.com.br/en/news/tiago-nunes-on-his-corinthians-stint-player-exits-and-his-work-in-2020-43945404
- Corinthians despido (nota oficial): https://www.meutimao.com.br/noticias-do-corinthians/357371/tiago-nunes-nao-resiste-a-pressao-e-nao-e-mais-tecnico-do-corinthians
- Wikipedia: https://en.wikipedia.org/wiki/Tiago_Nunes y
  https://pt.wikipedia.org/wiki/Tiago_Nunes
- Transfermarkt (contraste de fechas):
  https://www.transfermarkt.co.uk/tiago-nunes/profil/trainer/58610
- Série A 2024, inicio 13-abr-2024:
  https://en.wikipedia.org/wiki/2024_Campeonato_Brasileiro_S%C3%A9rie_A
