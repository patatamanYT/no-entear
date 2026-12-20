# Ceará — Tiago Nunes, Série A 2021

Archivo: `nunes_ceara_partidos.csv` — 38 partidos de liga (temporada completa),
mismo esquema que el resto del paquete. La tabla de la liga ya existía:
`liga_brasil_2021_equipos.csv` (20 equipos).

## Tenencia

- **Anunciado el 30-ago-2021**, en reemplazo de Guto Ferreira (despedido tras
  perder 0-2 vs América-MG el 29-ago). Contrato hasta fin de 2022.
- **Debutó el 12-sep-2021** vs Grêmio en Porto Alegre (0-2), su ex club; el
  partido de la jornada 19 vs Palmeiras se había aplazado por la fecha FIFA,
  por eso hubo dos semanas sin jugar entre su anuncio y el debut.
- **Se quedó en 2022**: fue despedido el **25-mar-2022**, tras las
  eliminaciones ante Iguatu (Campeonato Cearense) y CRB (Copa do Nordeste).
  Este archivo cubre solo la Série A 2021, como se pidió; su etapa 2022 en
  Ceará no está incluida.
- Fuentes: sitio oficial del Ceará (cearasc.com, notas del 03, 06 y 11-sep-2021
  sobre su llegada y debut), Esporte News Mundo y É o Time do Povo (anuncio
  30-ago-2021), TNT Sports y Jogada10 (salida 25-mar-2022), Wikipedia PT/EN.
  Transfermarkt registra 03-sep-2021 como inicio (día en que su comisión
  empezó a trabajar); se usa la fecha del anuncio oficial.

## Partidos de liga con Nunes (Série A 2021)

- **20 partidos** (12-sep a 09-dic-2021): 6G-8E-6P, GF 20, GA 19,
  posesión media 46.9%.
- Los otros 18 partidos de la temporada los dirigió Guto Ferreira.
- Matiz de banca: el campo de entrenador de FotMob en el partido del debut
  (12-sep-2021 vs Grêmio) dice "Guto Ferreira", pero el sitio oficial del
  club y la prensa de la época confirman que fue el debut de Nunes; el flag
  `dirigido_por_nunes` de esa fila va en `si` por esas fuentes, no por FotMob.
  En el resto de filas el flag coincide con el entrenador de la alineación
  FotMob, como en los demás archivos del paquete.

## Cobertura

- Posesión: 38/38.
- xG: solo 2/38 partidos (17-jun-2021 vs Bahia, 1.36–1.37, con Guto; y
  25-sep-2021 vs Chapecoense, 3.62–0.80, con Nunes). Es la misma cobertura
  parcial de FotMob en la Série A 2021 que en el archivo de Grêmio (2/38);
  el resto va en blanco, sin estimar.
- PPDA y recuperaciones en campo rival: en blanco, igual que en todo el
  paquete (ver `nota_brasil.md`).

## Reconciliación

- Temporada completa: 11G-17E-10P, GF 39, GA 38, 50 puntos, 11º lugar —
  idéntico a la tabla final de la Série A 2021 en la página de liga de FotMob
  y consistente con `liga_brasil_2021_equipos.csv` (GF prom 1.026 = 39/38,
  GA prom 1.0 = 38/38).
- Posesión media de los 38 partidos: 46.6% vs 46.5% del agregado FotMob en
  el archivo de liga (diferencia de redondeo/proveedor, como en los demás
  clubes brasileños del paquete).

## Método

El mismo de `nota_brasil.md`: calendario y marcadores del JSON embebido
(`__NEXT_DATA__`) de la página pública de liga de FotMob (liga 268, temporada
2021, ya cacheada en `raw/brasil/`); posesión y xG del JSON embebido de cada
página pública de partido (38 páginas, peticiones espaciadas ≥2 s, sin
429/403/401; crudos en `raw/brasil/fotmob_match_*.html`). Fecha = fecha local
America/Sao_Paulo (UTC-3). Valor no verificable = celda vacía, nunca 0.
