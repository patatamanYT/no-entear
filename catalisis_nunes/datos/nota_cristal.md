# Tiago Nunes en Sporting Cristal (Perú) — nota de método y cobertura

Consultado el **19 de diciembre de 2026**.

## Archivos

- `nunes_sportingcristal_partidos.csv` — 36 partidos de Liga 1 de Sporting Cristal en 2023
  (Torneo Apertura + Torneo Clausura), una fila por partido.
- `liga_peru_2023_equipos.csv` — 19 equipos de la Liga 1 2023, promedios por partido
  (Apertura + Clausura; **sin** la final Universitario–Alianza Lima, ver abajo).
- `raw/cristal/` — respuestas crudas cacheadas (página de liga 2023 y JSON recortado
  por partido `md_{id}.json`), `cristal_fetch.py` (descarga) y `cristal_aggregate.py`
  (construcción de los CSV).

## Tenencia de Nunes en Sporting Cristal (verificada en varias fuentes)

- **Anunciado el 17 de noviembre de 2022** como DT para la temporada 2023:
  EFE vía Swissinfo («fue anunciado este jueves como nuevo director técnico de
  Sporting Cristal para la Liga 1 peruana y la Copa Libertadores de 2023», con el
  anuncio del club en Twitter) y Latina Noticias el mismo día.
- El comunicado de salida del club (11 de noviembre de 2023) dice que Nunes y su
  comando estuvieron al mando **«desde diciembre de 2022»** (citado por El Comercio
  y Depor).
- **Salida anunciada el 11 de noviembre de 2023**: comunicado oficial del club de que
  Nunes y su equipo no continuarían en 2024 (RPP y ESPN, 11/11/2023). Después firmó
  con Botafogo (anunciado el 16/11/2023).
- Wikipedia (EN): nombrado el 17/11/2022, se fue el 11/11/2023; su tabla de registro
  lo cuenta del 1/1/2023 al 11/11/2023 con 48 partidos, 23G-18E-7P, 78-45.
  Transfermarkt coincide en fechas (17/11/2022–11/11/2023) pero cuenta 47 partidos
  (excluye el walkover, ver abajo).

**Conclusión:** Nunes dirigió a Cristal solo en la temporada **2023** de Liga 1
(no dirigió partidos de liga en 2022; llegó a fines de 2022 para preparar 2023).
Primer partido de liga: 5/2/2023 vs Alianza Lima (walkover, no jugado);
primer partido jugado: 12/2/2023 en Mannucci (1-1).
Último partido de liga: 29/10/2023 vs Alianza Atlético (3-0).
Por eso `dirigido_por_nunes = si` en las 36 filas.

Matices sobre `dirigido_por_nunes`:
- 5/2/2023 vs Alianza Lima: partido **no jugado** (Alianza no se presentó por la
  protesta de derechos de TV; Cristal ganó 3-0 por walkover, resolución FPF).
  Cuenta en la tabla y en el registro oficial de Nunes (48 partidos), pero no hay
  posesión ni estadísticas de juego: `posesion_pct` queda en blanco en esa fila.
  Si el análisis es de rendimiento en cancha, conviene excluir esta fila
  (y, para goles, notar que suma 3 GF administrativos).
- 21/9/2023 en César Vallejo (1-0): Nunes estaba **suspendido** (expulsado ante
  Universitario) y dirigió en banca su asistente Evandro Fornari. Nunes seguía
  siendo el DT, así que la fila va como `si`, pero queda registrado aquí.

Registro en liga 2023 (de los CSV): 36 partidos, 19G-14E-3P, 64 GF, 31 GC
(Apertura 9-8-1, 33-18; Clausura 10-6-2, 31-13). Sumando los 12 partidos
continentales (10 Libertadores + 2 Sudamericana) da los 48 oficiales 23-18-7
que citan RPP/Wikipedia. Cristal terminó 3.º en la tabla acumulada y no jugó
la final (Alianza Lima ganó el Apertura, Universitario el Clausura y la final
1-1 / 2-0 el 4 y 8/11/2023).

## Formato y alcance

Liga 1 2023: 19 equipos, Apertura y Clausura todos contra todos a 19 fechas
(cada equipo juega 18 por torneo, con una fecha libre), 342 partidos de fase
regular + 2 de final = 344 en el fixture de FotMob. Hubo **8 partidos no
jugados adjudicados (awarded)**: 6 walkover 3-0 en la fecha 3 del Apertura
(protesta de derechos de TV) y 2 en el Clausura por suspensión de licencia de
Deportivo Municipal (Mannucci, fecha 3, 9/7; Atlético Grau, fecha 8, 14/8),
declarados ganadores con los 3 puntos **sin goles en la tabla** (el fixture de
FotMob los marca 0-0 y su tabla no suma GF/GC por ellos; la diferencia de gol
final coincide con la tabla acumulada de prensa: Grau 0, Municipal −18,
Mannucci −7). Ojo: la página del partido Municipal–Grau muestra 0-3 en el
header, inconsistente con el fixture/tabla; se usó el criterio fixture/tabla.
Partidos efectivamente jugados: 336.

Los CSV cubren Apertura + Clausura (36 partidos por equipo). La final
Universitario–Alianza Lima queda fuera de `liga_peru_2023_equipos.csv` para
que todos los equipos tengan el mismo denominador y sea comparable con el
archivo de Cristal (que no jugó la final). Los 2 partidos de la final sí están
cacheados en `raw/cristal/`.

`fecha` es la **fecha local de Perú** (UTC-5) del partido, no la fecha UTC de
FotMob; coincide con las fechas de FBref en los 36 partidos de Cristal.

## Fuentes y método

1. **FotMob (principal).** Liga 1 de Perú = league id 131; temporada 2023 en
   `fotmob.com/leagues/131/overview/liga-1?season=2023`. De su JSON embebido
   (`__NEXT_DATA__`) salieron el fixture completo (344 partidos), las tablas de
   Apertura y Clausura y las estadísticas de equipo de la temporada.
   Cada partido se bajó de la página pública `fotmob.com/match/{id}` (la API
   `api/data/*` devuelve 401) y se cacheó el JSON recortado
   (general/header/stats de equipo/DT) en `raw/cristal/md_{id}.json`.
   Pedidos espaciados 2 s; sin 429/403 de FotMob en esta descarga.
2. **FBref (corroboración).** La página de resultados 2023 de Sporting Cristal
   en Liga 1 coincide en fecha, localía y marcador en los 36 partidos
   (incluido «Match awarded to Sporting Cristal» el 5/2/2023). Su columna
   Poss está vacía en los 36 y no publica xG para esta liga.
3. **Prensa/club para tenencia y contexto** (URLs abajo).

## Cobertura por columna

### `nunes_sportingcristal_partidos.csv` (36 filas)
- `fecha`, `temporada`, `rival`, `local_visita`, `goles_favor`, `goles_contra`,
  `dirigido_por_nunes`: completas (36/36).
- `posesion_pct`: FotMob la publica por partido (entero %). 35/36 filas; en
  blanco solo el walkover no jugado. Promedio de Cristal: 58.31 % (n=35),
  el más alto de la liga.
- `xg_favor`, `xg_contra`: **en blanco en las 36 filas** (ver abajo).
- `ppda`, `recuperaciones_campo_rival`: **en blanco en las 36 filas** (ver abajo).

### `liga_peru_2023_equipos.csv` (19 filas)
- `equipo`, `partidos` (36), `goles_favor_prom`, `goles_contra_prom`: completas.
  Goles desde las tablas Apertura+Clausura de FotMob, verificados contra la suma
  de marcadores del fixture partido a partido (PJ/GF/GC coinciden por equipo).
  Incluyen los 18 goles administrativos de los 6 walkover 3-0 del Apertura;
  los 2 adjudicados del Clausura no suman goles (ver arriba).
- `posesion_pct_prom`: promedio de la posesión FotMob en los partidos con dato
  (326 de 342 partidos de Apertura+Clausura tienen posesión; faltan los 8
  adjudicados no jugados y 8 jugados sin estadísticas en FotMob:
  Cienciano–Cusco 10/2, Binacional–Grau 11/2, Alianza Lima–Sport Boys 12/2,
  Melgar–Municipal 13/2, Sport Boys–Alianza Atlético 26/3,
  Alianza Atlético–Cusco 22/7, Alianza Lima–Universitario 22/7 y
  Cusco–Cantolao 28/7). Partidos con dato por equipo (n): Cristal 35,
  Universitario 35, Garcilaso 35, Alianza Lima 33, Melgar 34, Binacional 34,
  Sport Huancayo 35, César Vallejo 36, Atlético Grau 33, Alianza Atlético 34,
  ADT 36, Cienciano 34, Cusco FC 32, Unión Comercio 36, UTC 35,
  Municipal 32, Mannucci 34, Sport Boys 34, Cantolao 35.
- `xg_favor_prom`, `xg_contra_prom`, `ppda_prom`,
  `recuperaciones_campo_rival_prom`: **en blanco en las 19 filas**.

## Por qué xG, PPDA y recuperaciones en campo rival van en blanco

- **xG:** FotMob no publica xG para la Liga 1 2023 de Perú: en las páginas de
  partido no hay estadística de goles esperados (el shotmap viene vacío) y las
  estadísticas de equipo de la temporada son solo goles/partido, goles
  recibidos/partido, porterías a cero y tarjetas; las de jugador, goles,
  asistencias y tarjetas. FBref tampoco publica xG ni posesión para esta liga
  (Poss vacía). El xG sí aparece en otros sitios (p. ej. Flashscore y
  prematchstats muestran xG por partido de 2023), pero: (a) no coinciden entre
  sí — Cienciano 1-0 Cristal del 23/10/2023 figura 2.43-0.62 en Flashscore y
  2.36-1.06 en prematchstats —, es decir son modelos/proveedores distintos y no
  comparables con el xG de FotMob de otras ligas; (b) no se pudo extraer la
  serie completa y consistente: la API pública de Sofascore devolvió
  **403 (challenge)** y prematchstats devolvió **403** a la descarga directa
  (su página de xG de la liga además muestra la temporada 2026 sin tabla 2023
  accesible, y al menos un partido de Cristal, el 2-0 a Huancayo del 3/10/2023,
  no trae xG en esa fuente). Ante eso, xG queda en blanco antes que mezclar
  modelos o completar con una serie parcial.
- **PPDA:** nadie lo publica para esta liga y no es computable de forma
  comparable con lo que publica FotMob: la cobertura de stats varía por partido
  (159 de 344 con cobertura «ratings» y stats completas de pases/tackles/etc.;
  185 con cobertura «lower», solo posesión, remates, remates a puerta y
  córners, o sin stats) y no hay acciones defensivas por zona
  (el PPDA estándar cuenta pases permitidos y acciones defensivas en el 60 %
  defensivo rival). Un cociente de todo el campo sería otra métrica con el
  mismo nombre, así que va en blanco.
- **Recuperaciones en campo rival:** FotMob publica recuperaciones por jugador
  solo en partidos con cobertura completa y sin división por zona; no hay
  recuperaciones en campo rival ni posesión ganada en último tercio para esta
  liga. En blanco.

## Validaciones hechas

- Marcadores del fixture vs header de cada página de partido: coinciden salvo
  el Municipal–Grau adjudicado ya explicado (header 0-3 vs fixture/tabla 0-0
  sin goles).
- Tablas Apertura/Clausura vs suma de marcadores: PJ/GF/GC por equipo coinciden.
- Cristal: 19-14-3, 64-31 en liga; + continentales = 48 oficiales 23-18-7
  (RPP/Wikipedia). En el lineup de FotMob el DT de Cristal es Tiago Nunes en
  los 35 partidos jugados (incluido el de Vallejo, donde en banca estuvo
  Fornari por suspensión); el walkover no tiene lineup.
- Total de goles Apertura+Clausura según tabla/fixture: 863 en 342 partidos
  (incluye 18 goles administrativos de los 6 walkover 3-0 del Apertura;
  sin la final, que tuvo 4 goles).

## Fuentes (consultadas el 19/12/2026)

- FotMob, Liga 1 2023: https://www.fotmob.com/leagues/131/overview/liga-1?season=2023
  y páginas `https://www.fotmob.com/match/{id}` de los 344 partidos.
- FBref, Sporting Cristal 2023 Liga 1:
  https://fbref.com/en/squads/8917b8a9/2023/matchlogs/c44/schedule/
- EFE/Swissinfo, 17/11/2022, anuncio de Nunes:
  https://www.swissinfo.ch/spa/f%C3%BAtbol-per%C3%BA_sporting-cristal-anuncia-al-brasile%C3%B1o-tiago-nunes-como-su-nuevo-entrenador/48067112
- Latina Noticias, 17/11/2022:
  https://latinanoticias.pe/deportes/oficial-tiago-nunes-es-nuevo-entrenador-de-sporting-cristal-noticia_20221117/
- RPP, 11/11/2023, salida oficial y registro 48 partidos:
  https://rpp.pe/futbol/descentralizado/sporting-cristal-oficial-tiago-nunes-no-seguira-para-temporada-2024-liga-1-peru-noticia-1516620?ref=rpp
- ESPN, 11/11/2023, salida:
  https://www.espn.co.cr/futbol/peru/nota/_/id/12855285/sporting-cristal-anuncio-la-salida-de-tiago-nunes
- El Comercio, 11/11/2023, comunicado («desde diciembre de 2022»):
  https://elcomercio.pe/deporte-total/futbol-peruano/tiago-nunes-dejo-de-ser-director-tecnico-de-sporting-cristal-noticia/
- Wikipedia EN, Tiago Nunes: https://en.wikipedia.org/wiki/Tiago_Nunes
- Transfermarkt, perfil de entrenador (fechas 17/11/2022–11/11/2023, 47 partidos):
  https://www.transfermarkt.co.uk/tiago-nunes/profil/trainer/58610
- RPP, walkover Cristal–Alianza Lima 5/2/2023:
  https://rpp.pe/futbol/descentralizado/alianza-lima-vs-sporting-cristal-en-vivo-ver-online-en-directo-transmision-liga-1-max-por-fecha-3-del-torneo-apertura-noticia-1464568
- Agencia Andina, 7/2/2023, sanciones por walkover:
  https://andina.pe/agencia/noticia-alianza-lima-recibe-castigo-severo-negarse-a-jugar-liga-1-928245.aspx
- OneFootball, Fornari dirigió en Vallejo por suspensión de Nunes (21/9/2023):
  https://onefootball.com/es/noticias/cuando-fue-la-ultima-vez-que-dirigio-evandro-fornari-por-suspension-de-tiago-nunes-39936617?utm_campaign=NativeShare
- Infobae, Mannucci declarado ganador del partido suspendido vs Municipal
  (Clausura fecha 3, suspensión de licencia):
  https://www.infobae.com/peru/2023/07/20/carlos-mannucci-fue-declarado-ganador-del-partido-suspendido-contra-municipal-por-liga-1/
- TV Perú, tabla Clausura con resoluciones que declaran ganadores a Mannucci
  (fecha 3) y Atlético Grau (fecha 8) vs Municipal:
  https://www.tvperu.gob.pe/node/107155
- Wikipedia ES, Liga1 2023 (formato, 19 equipos, final 4 y 8/11):
  https://es.wikipedia.org/wiki/Liga1_2023_(Per%C3%BA)
