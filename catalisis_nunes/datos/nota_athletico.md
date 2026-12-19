# Nota — Athletico Paranaense 2018-2019 (Tiago Nunes)

Consultado el 19 de diciembre de 2026. Solo Brasileirão Série A (sin estadual,
copas ni continental).

## Etapa de Tiago Nunes en Athletico

No hubo una etapa anterior en el primer equipo; lo anterior fue en categorías
inferiores del mismo club:

- 21 abr 2017: llega como técnico del Sub-19/Sub-20; el 4 ene 2018 pasa al
  Sub-23 (aspirantes), con el que gana el Campeonato Paranaense 2018. Ese
  estadual lo disputó el equipo de aspirantes, no el primer equipo de liga.
- 26/27 jun 2018: asume el primer equipo como **interino** tras la salida de
  Fernando Diniz (despedido el 25 jun). Hay una discrepancia de un día entre
  fuentes: UmDois Esportes y Transfermarkt dan el 26 de junio (anuncio
  oficial); Wikipedia (EN/PT) da el 27 de junio. No afecta la clasificación:
  la liga estaba parada por el Mundial y no hay partidos de Série A del
  Athletico entre el 13 jun 2018 (Botafogo, visita, Diniz) y el 19 jul 2018
  (Internacional, local, ya Nunes).
- 11 ene 2019: firma por un año y queda como técnico **definitivo** (dejó de
  ser interino).
- 5 nov 2019: el club anuncia que "Tiago Nunes não faz mais parte da
  instituição", tras no renovar y aceptar la oferta de Corinthians (anunciado
  allí el 7 nov para 2020). Su último partido de liga fue el 3 nov 2019
  (Athletico 1-0 CSA); el siguiente, 6 nov 2019 vs Cruzeiro, ya no lo dirigió.

En liga: 56 partidos dirigidos (26 en 2018, desde la fecha 13; 30 en 2019,
hasta la fecha 30). `dirigido_por_nunes = si` para fechas locales entre el
26 jun 2018 y el 5 nov 2019 inclusive.

Fuentes de la etapa (consultadas 19 dic 2026):

- UmDois Esportes (26 jun 2018 – 5 nov 2019, 86 partidos / 497 días):
  https://www.umdoisesportes.com.br/athletico/odair-marca-tecnico-mais-longevo-athletico-tiago-nunes/
- Transfermarkt, historial de técnicos del club (26/06/2018 – 05/11/2019):
  https://www.transfermarkt.co.uk/club-athletico-paranaense/mitarbeiterhistorie/verein/679
- Wikipedia EN (Sub-19 21 abr 2017, Sub-23 4 ene 2018, interino 27 jun 2018,
  definitivo 11 ene 2019, salida 5 nov 2019):
  https://en.wikipedia.org/wiki/Tiago_Nunes
- Wikipedia PT (asume el equipo principal el 27 jun 2018; anuncio en
  Corinthians el 7 nov 2019): https://pt.wikipedia.org/wiki/Tiago_Nunes
- 365Scores, que reproduce el comunicado/tuit del club del 5 nov 2019:
  https://www.365scores.com/pt-br/news/magazine/titulos-no-furacao-e-decepcao-no-timao-relembre-a-carreira-de-tiago-nunes/

## Fuentes de datos y método

- FotMob, liga 268 (Série A), temporadas 2018 y 2019: página de liga con el
  JSON incrustado (`__NEXT_DATA__`), de donde salen los 380 fixtures por
  temporada, la tabla final y la lista de estadísticas de equipo:
  https://www.fotmob.com/leagues/268/overview/serie?season=2018 y
  https://www.fotmob.com/leagues/268/overview/serie?season=2019
- FotMob, una página pública por partido del Athletico
  (`https://www.fotmob.com/match/{id}`, 76 en total; ids en los nombres de
  archivo de `raw/athletico/`), JSON incrustado con marcador y estadísticas.
  No se usó `fotmob.com/api/data/*` (401 conocido).
- FotMob, estadísticas de equipo por temporada (archivos que la propia página
  de liga enlaza en `fetchAllUrl`; ids de temporada 12515 = 2018,
  13680 = 2019), p. ej.
  https://data.fotmob.com/stats/268/season/13680/possession_percentage_team.json
  y las equivalentes de goles, goles concedidos y `poss_won_att_3rd_team`.
- Peticiones espaciadas ≥2 s, con cada respuesta cruda cacheada en
  `raw/athletico/`. Sin HTTP 429. Dos archivos de xG 2018 devolvieron 403 de
  S3 (`AccessDenied`, objeto inexistente; ver abajo), no un bloqueo por
  ritmo: el resto de peticiones a la misma fuente siguió en 200.
- FBref: se intentó una sola petición a
  https://fbref.com/en/comps/24/2019/schedule/ y la conexión falló
  (curl 000, sin respuesta); no se reintentó ni se buscó circunvenir. En
  cualquier caso el xG de FBref para Brasil empieza ~2020, así que no cubre
  2018-19.
- `fecha` es la fecha **local** (America/Sao_Paulo) convertida desde la hora
  UTC de FotMob (p. ej. Internacional 2-2 figura 2018-07-19, no 07-20).
- En equipos, `goles_favor_prom`/`goles_contra_prom` se calcularon de los 380
  marcadores de la temporada (goles totales / 38, redondeados a 3 decimales)
  y se verificaron contra la tabla final de FotMob (20/20 equipos, ambas
  temporadas). `posesion_pct_prom` y `recuperaciones_campo_rival_prom` se
  tomaron tal como los publica FotMob (1 decimal). Orden de filas: tabla
  final.

## Cobertura por columna

`nunes_athletico_partidos.csv` (76 filas: 38 por temporada):

| Columna | Cobertura |
|---|---|
| fecha, temporada, rival, local_visita, goles_favor, goles_contra | 76/76, FotMob (marcador de la página de partido = fixture, 76/76) |
| posesion_pct | 75/76, "Ball possession" de cada partido (entero). Falta solo el 2018-04-15 vs Chapecoense (la página no trae estadísticas; partido pre-Nunes) |
| xg_favor, xg_contra | **en blanco 76/76** (ver abajo) |
| ppda | **en blanco 76/76** (ver abajo) |
| recuperaciones_campo_rival | **en blanco 76/76** (ver abajo) |
| dirigido_por_nunes | 76/76 (56 si, 20 no) |

`liga_brasil_<temporada>_equipos.csv` (20 filas cada uno):

| Columna | Cobertura |
|---|---|
| equipo, partidos, goles_favor_prom, goles_contra_prom | 20/20, calculados de los 380 fixtures y verificados vs tabla final |
| posesion_pct_prom | 20/20, `possession_percentage_team` de FotMob |
| recuperaciones_campo_rival_prom | 20/20, `poss_won_att_3rd_team` de FotMob (definición abajo) |
| xg_favor_prom, xg_contra_prom | **en blanco 20/20** en 2018 y 2019 (ver abajo) |
| ppda_prom | **en blanco 20/20** |

## Vacíos y por qué

- **xG**: FotMob no publica xG por partido para la Série A 2018-19: en las 76
  páginas de partido no hay estadística de goles esperados y el shotmap viene
  vacío en las 76. Por temporada, en 2018 la lista de estadísticas de equipo
  ni siquiera incluye xG (los archivos `expected_goals_team` /
  `expected_goals_conceded_team` de esa temporada no existen: 403
  `AccessDenied` de S3). En 2019 sí aparece `expected_goals_team`, pero solo
  con **4 de 20 equipos** (Vasco da Gama, Palmeiras, Ceará y CSA; Athletico
  no está) y con valores que no cuadran como promedio de temporada (p. ej.
  Vasco 1.9 por partido con subtotal de 39 goles en 38 partidos): es una
  serie parcial/corrupta, no usable como promedio de liga, así que no se
  volcó a ningún CSV. FBref no cubre xG de Brasil en 2018-19 (empieza ~2020)
  y además no respondió (ver arriba). xG queda en blanco antes que mezclar
  modelos o completar con una serie parcial.
- **PPDA**: no publicado y no computable con los insumos disponibles. FotMob
  da pases totales y por mitad (propia/rival) y tackles/intercepciones/faltas
  totales, pero sin desglose por zona de las acciones defensivas ni pases del
  rival en su 60 % defensivo. Un cociente con totales de todo el campo no
  sería PPDA, así que la columna queda en blanco en partidos y en equipos.
- **Recuperaciones en campo rival**: por partido FotMob no publica la métrica
  (en la página de partido solo hay "Recoveries" totales por jugador, sin
  zona), así que en `nunes_athletico_partidos.csv` queda en blanco. En
  equipos sí se llenó con la métrica de temporada que FotMob publica como
  `poss_won_att_3rd_team` ("Possession won final 3rd per match"): posesiones
  ganadas en el **tercio final** por partido, no en todo el campo rival. Ojo
  al comparar con otras ligas/equipos si allá la definición es otra (p. ej.
  mitad rival completa).

## Validaciones hechas

- 380 fixtures por temporada; 38 partidos del Athletico por temporada;
  marcador de cada página de partido idéntico al del fixture (76/76).
- Goles por equipo calculados de los fixtures = tabla final de FotMob
  (20/20 en 2018 y 2019). Total de goles de liga: 827 en 2018 y 876 en 2019.
- Athletico: 2018 GF 54 / GA 37; 2019 GF 51 / GA 32 (coincide con los
  subtotales de las estadísticas de temporada de FotMob).
- Solo partidos de Nunes (56): GF 88, GA 53, posesión media 55.2 % (56/56 con
  dato); 2018 (26): GF 44, GA 22, posesión 52.0 %; 2019 (30): GF 44, GA 31,
  posesión 57.9 %.
- Posesión media de liga (promedio de los 20 `posesion_pct_prom`): 50.0 % en
  ambas temporadas, como debe ser.
