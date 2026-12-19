# Datos Tiago Nunes / Apertura 2026 — nota general

Consultado el 19 de diciembre de 2026. Fuente principal: FotMob (JSON embebido en
páginas públicas de liga/partido; la API `fotmob.com/api/data/*` devuelve 401).
Peticiones espaciadas ≥1.5–2 s, todo cacheado en `raw/`. Sin 429 de FotMob.
FBref devolvió 403 y Sofascore 403 (challenge) donde se intentaron; no se
insistió ni se circunvaló. Detalle por etapa en `nota_ldu.md`,
`nota_ucatolica.md`, `nota_brasil.md`, `nota_cristal.md`, `nota_athletico.md`.

Regla aplicada en todo el paquete: nada inventado ni estimado; lo no verificable
va en blanco, nunca 0. Solo partidos de liga (sin copas ni torneos continentales).

## Parte A — Liga MX Apertura 2026 (fase regular)

- `jugadores_apertura2026.csv` (400 jugadores, 18 equipos): extracción exacta de
  `jugadores_apertura2026_j17.csv` de Jaime (corte 90+ minutos; jugadores con
  menos de 90 min no están). Mapeo: pases_clave=chances_created,
  regates_exitosos=successful_dribbles, entradas=tackles (totales FotMob),
  centros_precisos=successful_crosses, toques_area_rival=touches_in_opposition_box,
  recuperaciones_campo_rival=possession_won_final_3rd (tercio final).
  Los blancos del archivo fuente se preservaron tal cual (p. ej. goles/asistencias
  en blanco en 32, en su mayoría porteros; recuperaciones_campo_rival en blanco
  en 183/400; centros_precisos en 170/400).
- `edad`: completa 400/400, tomada de las alineaciones FotMob de los 153 partidos
  (edad en su último partido de fase regular; 6 variantes de nombre resueltas:
  Purata, Schlegel, Rotondi, Castillo, Rondón, Ozziel/Jonathan Herrera).
- `conducciones_progresivas`, `pases_progresivos`, `presiones`: en blanco en las
  400 filas. FotMob no publica esas métricas por jugador y FBref (que sí tiene
  progresivas para Liga MX) devolvió 403. No se rellenó con fuentes mixtas.
- `equipos_apertura2026.csv` (18 equipos): GF/GA/xG/posesión sumados partido a
  partido de los 153 encuentros de fase regular (xG y posesión completos
  153/153; posesión = media simple por partido). GF total 455, corroborado con
  la tabla final (Sportradar/Excélsior: Guadalajara 27-15, Cruz Azul 37-27,
  América 38-24, Atlas 30-33, Toluca 35-23, Monterrey 29-25). UANL xG 25.34 /
  xGA 27.02 coincide exacto con el archivo Tigres verificado de Jaime.
  Orden = tabla final. Nombres de equipo como en los archivos de Jaime
  (UANL, Guadalajara, UNAM, América, Atlético San Luis, Querétaro).
- `ppda`: en blanco. FotMob no da acciones defensivas por zona; un cociente con
  totales no sería PPDA.
- `recuperaciones_campo_rival_prom`: promedio por partido publicado por FotMob
  (`poss_won_att_3rd_team` = posesiones ganadas en el tercio final, no todo el
  campo rival). Ojo: es promedio de torneo completo, incluye liguilla para los
  8 clasificados (la posesión publicada difiere de la media de fase regular
  justo en esos equipos); no existe versión solo-fase-regular publicada.

## Parte B — Equipos de Tiago Nunes vs su liga

Cada archivo de partidos cubre las temporadas completas en que Nunes estuvo en
el club, con `dirigido_por_nunes` si/no para filtrar solo sus partidos.
Cada archivo de liga trae una fila por equipo con promedios por partido de esa
temporada (temporada completa, no solo el tramo Nunes).

### Tenencias verificadas (≥2 fuentes por extremo; detalle en cada nota)

| Club | Tenencia | Partidos de liga dirigidos |
|---|---|---|
| Athletico Paranaense | 26/27 jun 2018 – 5 nov 2019 | 56 (26 en 2018, 30 en 2019) |
| Corinthians | ene 2020 – 11 sep 2020 | 8 |
| Grêmio | 21 abr 2021 – 4 jul 2021 | 7 |
| Sporting Cristal | dic 2022 – 11 nov 2023 | 36 (toda la Liga 1 2023) |
| Botafogo | 16 nov 2023 – 22 feb 2024 | 5 (todos en 2023) |
| Universidad Católica | 30 mar 2024 – 25 may 2025 | 36 (25 en 2024, 11 en 2025) |
| LDU Quito | 6 jun 2025 – 16 jul 2026 | 45 (26 en 2025, 19 en 2026) |

Matices documentados en las notas: en LDU, 2 partidos de 2025 con el asistente
en banca (24 y 30 ago) y posible debut con Nunes en tribuna (14 jun 2025);
en Cristal, el 5/2/2023 fue walkover 3-0 no jugado (posesión en blanco,
conviene excluirlo en análisis de rendimiento) y el 21/9/2023 dirigió en banca
Fornari por suspensión. En Brasil el flag se verificó contra el entrenador de
la alineación partido a partido.

### Cobertura por métrica

- **Fecha, rival, localía, goles**: completos en los 7 archivos de partidos y
  en los 11 archivos de liga.
- **Posesión**: completa en partidos (salvo walkover de Cristal y un partido
  pre-Nunes de Athletico 2018 sin stats) y en todas las ligas. En Perú 2023 la
  media por equipo se calculó sobre los partidos con dato (n=32–36 por equipo).
- **xG**: solo existe completo en Brasil 2023 y 2024 (partidos de Botafogo
  38/38 y liga 20/20). En Brasil 2020/2021 FotMob solo publica xG en una
  minoría de partidos (Corinthians 5/38, Grêmio 2/38; de Nunes, 1 partido en
  cada caso) y sus agregados de temporada son parciales, así que el promedio
  de liga 2020/2021 va en blanco en vez de publicar un promedio falso.
  En LigaPro (Ecuador), Chile, Perú y Brasil 2018/2019 FotMob no publica xG
  (ni FBref para esas ligas/años): columnas en blanco. No se mezclaron modelos
  xG de otros sitios (valores distintos entre sí, no comparables).
- **PPDA**: en blanco en todo el paquete. Ninguna fuente lo publica para estas
  ligas y no es computable en su definición estándar sin corte por zona.
- **Recuperaciones campo rival**: por partido, en blanco en todo (solo existe
  como promedio de temporada). En archivos de liga va el promedio publicado
  por FotMob `poss_won_att_3rd_team` = posesiones ganadas en el **tercio
  final** por partido, completo salvo Perú 2023 (no publicado). Misma
  definición en todas las ligas donde aparece, incluida la Parte A; no es
  todo el campo rival.

### Brasil 2024

`liga_brasil_2024_equipos.csv` (20 equipos) se armó con la tabla final que
Jaime pasó por captura de pantalla el 19 dic 2026 (GF/GA, corroborados exacto
contra los subvalores de FotMob) más xG, posesión y recuperaciones de las
stats de equipo de FotMob. Nunes dirigió 0 partidos de liga en 2024 (salió el
22 feb 2024; la Série A 2024 empezó el 13 abr 2024), así que es solo contexto
de liga, no una etapa suya.

## Reconciliaciones hechas

- Apertura 2026: GF total 455 = suma de la tabla final; UANL xG/xGA idénticos
  al archivo Tigres verificado.
- LDU: sumas de temporada = tabla final y suma de marcadores; subconjunto
  Nunes 2026 (19 partidos, 8G-4E-7P, 19-15) idéntico al balance EFE.
- U. Católica: marcadores 60/60 vs fixtures; suma de goles = tabla final;
  posesión media por partido = promedio publicado.
- Brasil: xG de liga 2023 suma xGF=xGA=963.1 (completo); 2024 GF/GA de la
  captura de Jaime = subvalores FotMob en 20/20 equipos.
- Cristal: 36 marcadores/fechas corroborados con FBref; registro de liga
  19G-14E-3P + 12 continentales = 48 oficiales publicados.
- Athletico: goles de liga calculados de los 380 fixtures, verificados contra
  tabla final 20/20 en 2018 y 2019.

## Actualización 19 dic 2026 — columnas Sofascore (capturas/videos de Jaime)

- `liga_ligapro_2026_equipos.csv`: se agregaron columnas Sofascore transcritas del video de Jaime de la pantalla Stats → Teams de la LigaPro 2026: `xg_favor_sofascore_total`, `xg_favor_sofascore_prom` (total/partidos), `big_chances_sofascore`, `big_chances_falladas_sofascore`, `tiros_prom_sofascore`, `tiros_a_puerta_prom_sofascore`. Es xG solo a favor; Sofascore no muestra xG en contra (xGOT y xA en 0 para todos).
- `liga_chile_2025_equipos.csv`: se agregaron `big_chances_sofascore`, `big_chances_falladas_sofascore`, `tiros_prom_sofascore`, `tiros_a_puerta_prom_sofascore` del video de Jaime de Stats → Teams de la Liga de Primera 2025.
- xG en Sofascore: existe en la pantalla de liga Stats → Teams de la LigaPro 2026, pero Jaime verificó el 19 dic 2026 que la categoría "Expected goals (xG)" no aparece en Chile 2025 ni en las demás ligas revisadas (LigaPro 2025, Chile 2024, Perú 2023), ni en las páginas de equipo de LDU y Universidad Católica. Por eso el xG de liga sudamericana solo quedó en LigaPro 2026.
- La tabla de Brasil 2024 y la de Perú 2023 se corroboraron con capturas de FotMob que envió Jaime el 19 dic 2026 (Cristal: 64 GF / 31 GC en 2023, coincide con el archivo).
