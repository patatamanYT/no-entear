# Parte 4: la pizarra de Nunes (video, 43 s, 1080x1920, sin audio)
- Estilo: referencia de Jaime (pizarra de Fàbregas en el Como).
- Partido: LDU 3-0 Palmeiras, 23-oct-2025. Alineación 3-5-2, minutos y lugar de los tiros: FotMob, partido 4821784.
- 1-0 (16'): pase de Quiñónez, tiro de Villamil a unos 8 m. 3-0 (45+2'): saque de Domínguez, pase de Ramírez, tiro de Villamil a unos 10 m.
- Los recorridos y los rivales son aproximados, vistos en el video de los goles. El 2-0 fue de penal y no sale.
- Tigres con 3-5-2 y Brunetta llegando al área es una idea nuestra; el video lo dice ("Todavía no se ha visto").
- Foto de apertura: publicación de @clubtigres en Instagram, enviada por Jaime. Solo se le quitó el fondo.

## Cómo sale jugando (22-dic-2026)
Datos: FotMob, 43 partidos de liga de LDU y 36 de U. Católica con Nunes (`salida/`, se recalcula con `mide.py`).
- Pases largos del portero: LDU 33% (383 de 1,144) y sus rivales 61%; menos que el rival en 35 de 43 partidos. U. Católica 43% y sus rivales 53%.
- LDU con línea de tres (25 partidos): el central izquierdo es el que más pasa (49.5 por 90) y el que más manda al último tercio (9.4). El derecho, 44.2 y 7.6; el del medio, 40.9 y 5.0.
- Leonel Quiñónez fue titular sobre todo de central izquierdo en liga; contra Palmeiras, FotMob lo pone de carrilero.
- Contra Palmeiras (3-0) el portero sacó largo 23 de 37 (62%): cambió el plan. Así nace el 3-0.
- Declaración en Chile (La Tercera, leída en un resumen del buscador, falta abrirla): "Yo no soy fanático de salir jugando en todas".
- Botafogo (botafogohoje.com.br, también en resumen): dos centrales y un volante como tercero para facilitar la salida.
- Los datos dicen quién pasa y si es largo o corto; no dicen cómo se acomodan ni el movimiento de cada saque.
- Dibujo: 167 de 210 partidos con cuatro atrás; LDU 32 de 43 con tres o cinco. No está confirmado cuál usará en Tigres.

## Versión 2, por capítulos (`pizarra2.py`, `Nunes_pizarra_v2.mp4`, 60 s, 23-dic-2026)
1. Cómo se para: 4-2-3-1 es su dibujo más usado (67 de 210); 167 de 210 con cuatro atrás; LDU 32 de 43 con tres o cinco.
2. Cómo sale: el 1-0 a Palmeiras visto en el resumen de CONMEBOL que mandó Jaime (min. 1:55 a 2:18): central, portero, central izquierdo, banda, pared, pase al área. Dato del portero: 383 de 1,144 pases largos, liga de Ecuador.
3. Cómo ataca: el 1-0 y el 3-0 (resumen, 5:26 a 5:40). En el 3-0 Palmeiras aprieta y Domínguez, con el balón en los pies, la manda larga; no es saque de meta.
4. Tigres: once del 3-2 a Juárez (amistoso, 22-dic-2026) según Milenio y Telediario; no es alineación oficial. En duda: Garza o Loroña, Araújo o Vigón. El lado de Franco y Joaquim es supuesto nuestro.
- La pared del 1-0 se dibuja con Ramírez por su posición; el número no se lee en el video. Los tres centrales van sin nombre por la misma razón.
- El contención que baja entre centrales es idea nuestra; en Botafogo usó un volante como tercero (botafogohoje.com.br, leído en resumen).
- Sin capítulo de presión: el resumen no muestra cómo se acomoda LDU para presionar.

## Versión 3, modelo de juego por fases (`pizarra3.py`, `Nunes_pizarra_v3.mp4`, 69 s, 23-dic-2026)
Jaime pidió la explicación igual que la del Como y sin jugadas de LDU. Fases: base, construcción, salida de 3, ataque, sin balón, si la pierde, Tigres.
- Con datos: 4-2-3-1 (67 de 210), portero de LDU en corto (761 de 1,144 pases), 2 de cada 3 goles de extremos y delanteros (sus etapas largas, parte 1), LDU 2.º de su liga en recuperar arriba (temporada con más de un técnico).
- Descrito por prensa, leído en resúmenes del buscador: presión alta y tras pérdida, laterales al ataque (365Scores, Telemundo, Tabasco Hoy), volante como tercero en Botafogo (botafogohoje.com.br).
- Supuesto nuestro, sin fuente: los movimientos exactos, las marcas de la presión contra la banda, los extremos por dentro, el pase al mediapunta y la jugada por banda. Por eso dice "Movimientos ilustrativos" todo el video.
- La voz del video del Como no se pudo transcribir; se siguieron sus escenas y rótulos.
- Corrección: la voz del video del Como sí se transcribió después (faster-whisper small.en). `GUION_v3.md` sigue su lógica: qué hace el equipo, qué provoca en el rival y qué espacio se abre.

## Versión 4, con la voz de Jaime (`con_voz.py`, `Nunes_pizarra_v4_voz.mp4`, 64 s, 23-dic-2026)
Mismas escenas y textos que la v3; el tiempo de cada escena se acomodó a la voz (tabla `ANCLA`). Se agregaron cuatro pausas cortas (tabla `PAUSA`) y se limpió y niveló el audio. `voz/voz_original.m4a` va sin metadatos.

## Versión 5 (`Nunes_pizarra_v5_voz.mp4`)
Misma imagen que la v4. Usa la versión de la voz sin ruido que mandó Jaime (`voz/voz_mejorada.flac`): es la misma toma, con los mismos tiempos.

## Versión 6 (`Nunes_pizarra_v6.mp4`, 65.6 s)
Subtítulos (tabla `SUB` en `con_voz.py`) y cierre con la firma de catálisis (`cierre.py`). La cancha va al 90 % para que quepan. Pasos: `con_voz.py audio`, `con_voz.py parte 0..3`, unir con ffmpeg y `cierre.py entrada salida`.
El cierre de esta versión usaba la palabra catálisis; lo reemplaza la v7.

## Versión 7 (`Nunes_pizarra_v7.mp4`, 67.2 s): descartada, a Jaime le pareció recargada
Igual que la v6 hasta el 1:02. Cierre animado con el logo (`cierre.py`, `rec/logo_catalisis.png` recortado de la captura que mandó Jaime): el balón llena la pantalla, el gato cae de golpe, se arma el logo y le brilla el ojo.
Los dos efectos de sonido del cierre están hechos con código (función `sonido`), sin audio de terceros. La voz no cambia.
Para rehacerlo: `con_voz.py audio voz.wav` y `cierre.py Nunes_pizarra_v6.mp4 voz.wav salida.mp4`.

## Versión 8 (`Nunes_pizarra_v8.mp4`, 66.8 s): reemplazada por los finales de abajo
Cierre minimalista: el balón llena la pantalla, el logo se dibuja solo sobre fondo liso y el gato parpadea una vez. Sin luces, chispas, destellos, sacudida ni golpe. Solo queda un soplido suave del balón. Preferencia de Jaime para los cierres: menos es más.

## Versión para TikTok (`Nunes_TIKTOK.mp4`, 68.4 s, `Caption_TikTok.txt`)
Misma v8 con la cancha al 81 %, subtítulos más arriba y el título del inicio arriba, para librar la descripción y los botones de TikTok. Se genera con `TIKTOK=1 python3 con_voz.py ...`. Las zonas que tapa TikTok son aproximadas: hay que verlas en la vista previa.

## Finales para publicar
- `Nunes_INSTAGRAM.mp4` (67.2 s) con `Caption.txt`: la v8 más @catalisisft en el cierre.
- `Nunes_TIKTOK.mp4` (68.4 s) con `Caption_TikTok.txt`: el cierre invita a ver el especial en Instagram.

## ¿Arriesga cuando va ganando? (23-dic-2026)
Script y datos: `salida/cambios_ganando.py`, `salida/cambios_nunes.csv`. 79 partidos de liga (43 LDU, 36 U. Católica), FotMob; sin copas. Línea según el puesto habitual del jugador, que no siempre es donde jugó.
- Ganando por 1, del 70' en adelante: 47 cambios en 20 partidos: 34 en la misma línea, 11 más defensivos, 2 más ofensivos. Rivales de esos partidos: 60 cambios en 24 partidos: 37 / 19 / 4.
- Metió un defensa por un medio o atacante en 9 de 20 partidos; los rivales, en 12 de 24. No hay costumbre de cerrar metiendo un 9.
- Ejemplo suelto: LDU-Barcelona SC, 17-oct-2025, 2-0 al 67': Pastrán (atacante) por Allala (defensa).
- La anécdota de Jaime (un 9 en vez de un defensa para cerrar) sigue sin partido identificado: no publicarla como hecho.
- Copa de Brasil 2019, final de vuelta, Inter 1-2 Athletico (global 1-3): con 1-1 y global a favor 2-1, al 67' Cirino por Marco Ruben (delantero por delantero); al 60' Madson por Khellven (lateral por lateral); al 83' Lucho por Cittadini (medio por medio). No metió un defensa de más. Cirino dio el pase del gol de Rony al 90+6. Fuente: Wikipedia, "2019 Copa do Brasil finals"; jugada: SI. SÍ se puede usar.
- Libertadores 2023, Cristal 5-1 Nacional (PAR), ida 0-2: al descanso, 0-0, Ávila por Sosa y Távara por Pretell; Ávila metió dos. Al 90', ya 4-1 (global 4-3), Lutiger (defensa) por Brenner (delantero): ahí SÍ cerró con un defensa. Fuentes: Ovación y ESPN, leídas en resúmenes del buscador.
