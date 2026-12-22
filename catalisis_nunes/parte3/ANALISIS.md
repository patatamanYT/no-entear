# Parte 3 · Laterales para Tigres (borrador para Jaime, 21 dic 2026)

Rendimiento: FotMob, Liga MX Apertura 2026 (corte 19 dic). Mercado: resultados de búsqueda del 21 dic 2026. La red de
la sesión no permitió abrir las notas, así que lo de mercado va como **reportado** y hay que abrir cada liga antes de publicar.
No se vieron partidos. Script: `parte3/laterales.py`.

## Lo que cambió desde el relevo
- Nunes ya es oficial (20–21 dic). Se reporta contrato hasta diciembre de 2027. Portada, historia y caption de la parte 1
  dicen "encajaría" y "acuerdo de palabra": quedaron viejos si se publican ahora.
- En octubre, con Vucetich, se reportó que Tigres buscaba central, contención, volante ofensivo y delantero. Lateral no.
- No encontré altas ni bajas oficiales de laterales en Tigres.
- Febrero 2026: Futbol Total, citando a Tom Bogert, reportó interés de Tigres en Mauricio Cuevas. Firmó con Santos en julio.

## Qué dicen los datos
- Laterales de Tigres: 15 pases para tiro en 2,775 min, 0.49 por 90. Último de los 14 equipos que registran laterales; resto 1.07.
- Izquierda (Mauro Laínez, Loroña, Reyes) 0.43 contra 1.08 del resto; derecha (Garza) 0.58 contra 1.07. FotMob registra a Loroña de lateral izquierdo.
- No es solo que Tigres ataque poco: Santos generó casi los mismos goles esperados (26.15 contra 25.34) y sus laterales dieron 47
  pases para tiro contra 15.

## Correcciones al filtro del relevo
- Dejaba fuera a los carrileros. Con ellos (600+ min, 32 jugadores) entran Walter Portales, Anderson Duarte y Omar Campos,
  y salen Gallardo y Kevin Álvarez. Con 900+ min solo quedan Cuevas y Portales.
- Por eso "tres laterales robustos" no se sostiene: el único que pasa los tres cortes en las dos versiones es Cuevas.
  Venegas pasa todos menos el de 900 con carrileros; Gallardo depende de no incluirlos.
- Duarte es delantero de origen; no presentarlo como lateral.
- Dos filas de Guadalajara (Rubén González y José Castillo) traen columnas recorridas. No tocan a ningún lateral, pero no usarlas.

## Candidatos
| Jugador | Banda, edad | Pases para tiro/90 | Goles esperados de sus pases/90 | Mercado reportado | Riesgo |
|---|---|---:|---:|---|---|
| Mauricio Cuevas, Santos | Der., 23 | 2.03 | 0.18 | Llegó en julio 2026; contrato hasta jun 2029 | No sabemos cuántos fueron a balón parado. Es la banda de Garza |
| Walter Portales, Atlante | Der. (carrilero), 22 | 1.44 | 0.17 | Contrato hasta dic 2027; América conservaría un porcentaje | Juega de carrilero; falta verlo en línea de 4 |
| Francisco Venegas, Pachuca | Izq., 28 | 1.88 | 0.10 | Préstamo de un año de Querétaro con opción de compra (fuentes no coinciden). Ex Tigres 2019–22 | Muchos pases, de menor peligro. Tres clubes en la operación |
| Emmanuel Echeverría, Santos | Izq., 23 | 1.37 | 0.10 | Sin dato de contrato | 854 min |
| Jesús Gallardo, Toluca | Izq., 32 | 1.17 | 0.14 | Renovó hasta 2029 | Edad y contrato: poco viable |
| Omar Campos, Cruz Azul | Izq. (carrilero), 24 | 1.23 | 0.14 | Cruz Azul habría rechazado más de 9 MDD | Poco viable |
| Kevin Álvarez, América | Der., 27 | 1.14 | 0.11 | Contrato hasta 2027 | Entra al filtro por margen mínimo |
| **Jesús Garza, Tigres** | Der., 26 | 0.58 | 0.02 | Contrato hasta 2029 | Referencia interna |
| **Mauro Laínez, Tigres** | Izq., 30 | 0.28 | 0.02 | Sin dato | Referencia interna |

## Conclusión provisional
Por números, Cuevas es el lateral que más cambia lo que hoy tiene Tigres. La duda es la banda: ahí está Garza, con contrato
largo, y el hueco más grande está en la izquierda, donde Venegas y Echeverría son las opciones. Es un ejercicio de datos:
no afirmar interés actual ni precio.

## No se puede demostrar todavía
Balón parado contra jugada, defensa a la espalda, papel que le pidieron a Garza, salarios y precios.

## Fuentes de mercado
- Nunes oficial: https://www.infobae.com/peru/deportes/2026/12/21/tiago-nunes-es-oficializado-como-tecnico-de-tigres-club-mexicano-destaco-su-paso-por-sporting-cristal/
- Contrato: https://bh24horas.com.br/esportes/tigres-oficializa-tiago-nunes-como-treinador-ate-dezembro-de-2027/
- Cuatro posiciones: https://www.futboltotal.com.mx/futbol-mexicano/liga-mx/tigres-vucetich-buscan-refuerzos-clausura-2027/2026/10/
- Cuevas y Tigres: https://www.futboltotal.com.mx/futbol-mexicano/liga-mx/mauricio-cuevas-es-colocado-en-la-orbita-de-tigres/2026/02/
- Contrato Cuevas: https://www.soccerway.com/player/cuevas-mauricio/EaqEf3mN/
- Venegas: https://criteriohidalgo.com/la-copa/pachuca-y-queretaro-intercambian-talento
- Portales: https://www.futboltotal.com.mx/futbol-mexicano/liga-mx/quien-es-walter-portales-figura-atlante/2026/09/
- Gallardo: https://www.capitalmexico.com.mx/deportes/jesus-gallardo-hace-oficial-su-renovacion-hasta-2029/
- Campos: https://www.365scores.com/es/news/america-atlas-buscan-omar-campos/
- Garza: https://www.mediotiempo.com/futbol/liga-mx/tigres-hace-oficial-la-renovacion-de-jesus-garza

## Prioridades: lateral y extremo con gol (`parte3/prioridades.py`)
- Extremos de Tigres: 0.07 goles por 90 contra 0.21 del resto; últimos de los 15 equipos que registran extremos con 900+ min.
  En goles esperados 0.12 contra 0.20, lugar 12 de 15: una parte es falta de puntería, no solo de llegada.
- Las cifras incluyen lo que Monreal y Emiliano Gómez jugaron en Necaxa y Puebla. Solo con Tigres: Lainez, Sánchez y Ozziel, 2 goles en 2,548 min.
- Las diferencias por posición no se suman como goles que ganaría el equipo: Brunetta absorbe parte de esos tiros.
- Ozziel Herrera: se reporta que no quiere renovar (contrato a junio de 2027); otra nota lo pone en duda.
- Extremos: Daniel Arcila (León, 24; 4 goles, 0.32 esperados/90; contrato 2028 según las notas más recientes, sondeos de Europa y Brasil),
  Ismael Díaz (León, 29; 4 goles en 751 min, 0.51 esperados/90; contrato 2028), Owen González (Necaxa, 23; 3 goles en 776 min, 0.33;
  prestado por Pachuca con opción de compra). Poco viables: Vega, Helinho, Brian Rodríguez, Ocampos.

## Doce candidatos, seis categorías (`parte3/doce_candidatos.csv`)
Un lateral y un extremo por categoría. Solo los 6 de Liga MX se comparan con la misma fuente. Los de fuera van con goles,
asistencias y minutos públicos leídos en resultados de búsqueda; falta una tabla de su liga para compararlos.
Descartados: Julián Araujo (Rayados), Hirving Lozano (salario; San Diego no contaba con él), Rodrigo Huescas (volvió en octubre tras un año lesionado),
Miguel Navarro (Colorado lo compró). Anthony Valencia (Flamengo, 23) se reportó en octubre como opción de Tigres, pero suma 11 minutos en el Brasileirão.
fbplot no publica pases para tiro de defensas y a veces muestra mal el club: no usarlo para laterales.
Brunetta: se reporta renovación hasta 2030.

## Corrección de Jaime: la lista de doce no era realista
`doce_candidatos_descartado.csv` queda solo como registro. Jaime descartó a Cuevas, Zendejas y Mateo Chávez.
Regla nueva: primero viabilidad (sin contrato, por terminarlo, préstamo, o club dispuesto), después números. Ver `candidatos_viables.csv`.
Faltan laterales viables de MLS y de Sudamérica: no se encontró uno con respaldo suficiente. No forzar dos por categoría.

## Segunda búsqueda: laterales viables, método e historial
- Laterales viables encontrados: Ignacio Galván (Racing) y Alexandros Katranis (libre). Lista final 3 + 3 en `candidatos_viables.csv`.
- **Factor interno omitido antes: Marco Farfán**, lateral izquierdo de Tigres con contrato a 2028. Se perdió el Clausura 2026 por fractura y no
  aparece con minutos en el Apertura 2026. Si está sano, baja la urgencia de comprar por la izquierda. Osvaldo Rodríguez también está lesionado y se reporta su salida.
- Tigres 2023–2026: 23 altas contadas en Wikipedia y prensa (puede faltar alguna). 13 llegaron de México, 4 de Europa, 3 de Brasil, 3 de MLS.
- Ángel Correa se vendió a River en julio de 2026 (15 a 19 mdd según la fuente): 6 goles y 8 asistencias en el Clausura.

## Farfán: confirmado fuera (Jaime, 21 dic)
Jaime confirma que sigue lesionado. En septiembre de 2026 él mismo dijo que la fractura no sanó como esperaban y que reiniciaba la recuperación
(https://abcnoticias.mx/deportes/2026/9/16/marco-farfan-rompe-el-silencio-sobre-su-lesion-no-sano-como-esperabamos-289823.html). Sin fecha de regreso encontrada.
Decisión: el carrusel lleva las dos prioridades, lateral izquierdo y extremo. Farfán tiene contrato a 2028: conviene un fichaje corto, no otro contrato largo.

## Contraste con el scouting externo (referencias/Scouting_Mercado_Tigres_codex.xlsx)
Tasas de Liga MX comprobadas contra nuestro CSV: coinciden. Esta sección sustituye la lista de `candidatos_viables.csv`.
- Corrección nuestra: faltaba Osvaldo Rodríguez (León, 2024). Quedan 24 altas, 14 de México y 4 laterales.
- Corrección nuestra: Arcila NO sale como libre probable. Las notas recientes ponen contrato a junio de 2028.
- Venegas: 1.º de 12 LI en pases para tiro/90 (1.88), pero 3.º en xA (0.103) y 11.º en duelos ganados. Préstamo de un año de Querétaro a Pachuca con
  opción de compra (una nota lo llama definitivo). Difícil en invierno. Fue de Tigres hasta enero de 2023.
- Echeverría: 23 años, 2.º en pases para tiro (1.37), 4.º en xA (0.099, casi igual que Venegas), 10.º en duelos ganados, 854 min.
  Vanguardia (26 nov): su continuidad en Santos está en evaluación, cuestionado por su desempeño. Contrato: dic 2026 o jun 2027 según la fuente.
- Arcila: 6.º de 32 extremos en xG/90 (0.32). En xA/90 (0.19) está a la par de Gómez y Monreal: su ventaja clara es el remate, no la creación.
- Orden propuesto: Angulo y Echeverría (primera llamada); Katranis alternativa de corto plazo; Arcila y Venegas ideales deportivos, operación difícil.

## Búsqueda ampliada con nueve agentes (22 dic) · fichas en `swarm_perfiles.csv`
Las fichas son hallazgos SIN verificar, salvo los finalistas de abajo, que se volvieron a buscar. Todo el mercado sale de resúmenes del buscador.
- **Batalla** (EXT, Bucaramanga, 25): 19 goles y 9 asistencias en 3,407 min de 2026 (otra fuente: 17 y 7). El club pide unos 3 mdd, solo venta.
  En contra: primera temporada de tantos goles, transiciones, extranjero, competencia de Cruz Azul (versiones encontradas).
- **Jesús "Canelo" Angulo** (Toluca, 29, mexicano): pidió salir, contrato a junio 2027. Datos propios: 676 min, xG/90 0.21, xA/90 0.26, 3.59 pases para tiro/90.
  FotMob lo etiqueta mediapunta: puede encimarse con Brunetta. Suenan Querétaro y Xolos, no Tigres. Valor reportado de 4.4 a 5 mdd.
- **Elordi** (LI, Racing, cedido en Ind. Rivadavia, 32): 7 asistencias en 3,198 min; opción de 0.5 mdd. En contra: edad, extranjero, Rivadavia negocia por él.
- **Cristián Cuevas** (LI, U. Católica, 31): dirigido por Nunes; 7 asistencias en 24 partidos de liga; contrato a dic 2026. La UC lo quiere renovar y también juega de volante.
- **Anderson Duarte** (LI, San Luis, 22): 1.35 pases para tiro/90, 6.92 duelos ganados/90; cesión de Toluca a dic 2026. Delantero de origen, extranjero.
- Caen al verificar: Amuzu (Grêmio avanza en renovar), Abada (Middlesbrough, Stoke y Wolves; salario alto), Ruvalcaba (casi en Toluca), F. Martínez (goles sin cuadrar), Montes (precio de mitad de año).
- Dupla propuesta: Echeverría + Batalla. Usa una sola plaza de extranjero.

## Segunda ronda (22 dic): ¿buen futbolista o su mejor temporada?
Informes en `informes/`, 12 perfiles sin verificar en `swarm_perfiles_ronda2.csv`.
- **Batalla baja a seguimiento.** Goles por partido de liga: 2 en 33 (2023), 4 en 30 (2024), 4 en 22 en Brasil (2025), 13 en 26 (Clausura 2026).
  Bucaramanga tuvo 46 a 48% de posesión. Dice que ahora juega junto a Pons o detrás. Penales, contragolpes y xG de temporada: no encontrados.
  Corte parcial de FotMob: 4 goles con 2.56 xG en 956 min. 15 de 19 goles identificados; ninguno descrito contra defensa cerrada.
- **La misma duda aplica a Iván Angulo.** 7 goles en 41 partidos de 2026 contra 11 en 132 antes (0.17 contra 0.08; resta propia de 18 en 173 con Orlando).
  Las 13 asistencias chocan con 5 o 6 de otras fuentes (la MLS cuenta también el pase previo, hipótesis). Unas fuentes lo ponen de carrilero y otras de extremo.
- **Arcila** es el único extremo con remate respaldado por xG completo y comparable: 4 goles con 4.21 xG en 1186 min.
- Echeverría: autogol contra León en J17; cobra algún córner; Santos busca otro lateral izquierdo; contrato y precio sin resolver.
- Duarte: 1.º en duelos y regates, 17.º de 17 en intercepciones; solo visto como carrilero; San Luis tiene opción de compra.
- Joab Gutiérrez (Real Estelí, 20, diestro): apuesta de desarrollo como central. Ficha de CC Scouting comprobada por 90; contrato no encontrado.
- No se recomienda cerrar ningún fichaje sin video.

## Rondas 3 a 5 (22 dic) y lista final
- Rondas: 25 búsquedas de mercado con agentes (9 + 4 + 8 + 2 + 2), más 2 auditorías de finalistas. 71 perfiles distintos en `swarm_perfiles*.csv`; solo los de `lista_final.csv` se volvieron a revisar.
- **Regla de menores**: 1,170 min por torneo con formados en México nacidos en 2004 o después; incumplir cuesta 3 puntos. Tigres sumó 1,197 en el Apertura 2026 (una sola fuente),
  849 de Diego Sánchez (extremo). Fichar extremo titular obliga a dar minutos a otro menor. Ver `informes/regla_menores.md`; reglamento oficial no abierto.
- Omar Moreno: 3 goles con 0.81 xG, no es remate sostenido. Éder López: 7 pases para tiro en 349 min, muestra mínima.
- Expansión: ningún fichaje recomendado. Extremo Erick Robles (10 goles, 4 de penal según una fuente) y lateral Raúl Sandoval (6 asistencias en el Apertura 2025) en seguimiento.
- Maicon (Levski): perfil ideal de lateral, 5 M€ pedidos y competencia europea.

## Contraste con el segundo documento externo (22 dic)
- Sus cifras por 90 coinciden con nuestra base, salvo regates de Duarte (1.44 contra 1.53). No pudimos comprobar porcentajes de duelos, posiciones por partido, penales ni xG por remate: no vienen en la base.
- El documento reporta haber leído el artículo 49 oficial; confirma 1,170 min, nacidos en 2004 o después, tope de 225 y 3 puntos.
- **Omar Moreno sale** de los finalistas. **Arcila baja**: 2 de sus 4 goles serían de penal.
- **Owen González entra, con reserva**: 1 gol en 12 PJ (2023-24), 1 en 22 (2024-25), 1 en 18 (2025-26) y 3 en 12 (Apertura 2026), según Wikipedia.
  Es la misma duda de Batalla, aunque sus 2.87 xG respaldan los 3 goles de este torneo.
- **Choque entre Owen y la regla**: Diego (849) + Éder (349) = 1,198, pero solo si Diego conserva sus minutos. Owen no cuenta por edad. Si Diego baja a la mitad (425), Éder necesitaría 745.

## Loor: datos completos (FotMob, abierto el 22-dic-2026)
Serie A de Ecuador 2026, 22 partidos, 1,835 min. Totales: 45 pases para tiro, 43 centros precisos, 12 regates exitosos, 28 toques en área rival, 60 duelos ganados (56.6%), 22 entradas, 23 intercepciones, 91 recuperaciones, 11 veces superado en regate, 5 asistencias.
- Las definiciones coinciden con nuestra base (comprobado con Duarte, Echeverría y Éder en la misma página). También quedan comprobadas las 24 veces que superaron a Duarte en regate y su 46.9% de duelos.
- Contrato: FotMob y 365Scores ponen fin el 31-dic-2026. Una lista de El Relato de contratos que vencen en el club NO lo incluye. Sin confirmar.
- Comparar su nivel con Liga MX es hipótesis: es otra liga y su equipo fue campeón.

## Banda derecha y carrusel v4 (22-dic-2026)
- Garza: 0.58 pases para tiro por 90 min; mediana de laterales derechos 0.99. Tigres casi no genera por ninguna banda.
- Candidato: Francisco Nevárez (Juárez, 26, mexicano, lateral natural). 1,107 min, 1.38 pases para tiro por 90, 51.2% de duelos, 18 veces superado. Supera a Garza en 7 de 8. Contrato no encontrado. Cruz Azul lo quiso en julio (El Futbolero, 365Scores; cifras entre 1.5 y 3 MDD sin confirmar).
- Descartado Portales frente a él: carrilero, 45.5% de duelos, FotMob lo lista como estadounidense.
- `carrusel_v4/` es la versión vigente (12 láminas).

## ¿Por qué laterales? (lámina 2 de carrusel_v4)
Pases para tiro por 90 de cada posición, contra la misma posición de los otros equipos (sin jugadores de dos clubes): centrales 2/18, mediapuntas 2/15, medios 6/18, extremos 10/15, delanteros 16/18, laterales 18/18 (0.49 vs mediana 1.05). También últimos en centros precisos (0.16 vs 0.64) y xA. 0 goles y 0 asistencias en 2,775 min. Segundos en duelos ganados.
Límite: es la mayor carencia EN GENERACIÓN. Los delanteros también salen mal (16/18 en pases para tiro, 18/18 en toques en el área).

## Carrusel v4 final: 14 láminas (22-dic-2026)
- Lámina 3: laterales en equipos de Nunes. Athletico 2019: 1.32 pases para tiro por 90 (8 goles, 8 asistencias; dirigió 30 de 38). LDU 2025: 1.44 (1 gol, 6 asistencias; 24 de 40; solo 2 registrados como laterales, los carrileros de otro puesto no cuentan). Tigres: 0.49. Ligas distintas y temporadas completas: referencia, no comparación exacta.
- Radares: el fondo naranja es la suma de los 4 laterales de Tigres (dos bandas) y la escala, los 34 laterales de Liga MX con 600+ min.
- Echeverría vs Tigres (J6) comprobado en FotMob: entró 22 min, cabezazo de Bullaude 90+2' atajado por Nahuel y remate bloqueado 90+6'.
- Lámina 4: Garza (superado 19 veces en 1,094 min, 1.56 por 90; 46.6% de duelos) contra Mauro Laínez (10 en 966 min, 0.93; 68.3%). Mauro fue presentado como extremo, pero ya había jugado de lateral en Mazatlán: por eso no se escribe "improvisado".

## Verificación de la base de laterales contra FotMob (22-dic-2026)
Los 35 laterales con 600+ min, jugador por jugador. Los que no tienen minutos extra coinciden, salvo ajustes de 1 a 3 acciones (Nevárez, Monárrez, R. López, Duarte). Las demás diferencias están en 8 equipos (América, Atlas, Cruz Azul, Guadalajara, León, Monterrey, Pachuca, Toluca): FotMob hoy suma sus partidos de liguilla y nuestra base es solo fase regular.
Con los totales de hoy, Tigres sigue último en pases para tiro de laterales (0.49; penúltimo Atlas 0.78; mediana 1.05). Los lugares de Garza cambian hasta 7 puntos; los de Laínez hasta 5. Se publica el corte de fase regular.

## Línea punteada = promedio (pedido de Jaime, 22-dic)
Promedio simple por 90 min de los laterales de Liga MX con 600+ min (33-34 con dato): pases para tiro 1.01, centros precisos 0.65, regates 0.72, toques en el área 1.47, intercepciones 1.09, recuperaciones 3.88, entradas 2.13, duelos ganados 4.47. En el radar se dibuja en el lugar que ese promedio ocupa en cada dato (50, 50, 61, 62, 53, 47, 65, 59). La lámina 2 usa los mismos promedios. Antes se usaba la mediana.
- Lámina 4 (v12): los 4 laterales de Tigres en conjunto (total entre minutos) contra el promedio de la liga. Todos los radares escriben promedios por 90 min; el dibujo sigue usando el lugar entre los laterales de Liga MX, porque cada dato tiene su propia escala.

## Lámina 5: Mauro y Garza (carrusel de 15)
Calificación promedio de FotMob en Liga MX. Garza: 7.20 (2024-25), 7.05 (2025-26), 6.71 (Apertura 2026). Mauro: 6.42, 6.52 (Mazatlán), 6.93. Garza jugó casi todo hasta el 19 de septiembre y 285 de los últimos 630 minutos; ABC Noticias reportó un golpe en el pie derecho el 17 de septiembre. No se sabe cuánto de la baja se debe a eso.
- Veces regateado por 90 min (FotMob, 22-dic; incluye liguilla para los clubes que la jugaron): promedio de 35 laterales 1.00; Garza 1.56 (56% más, cuarto más alto); Mauro 0.93 (7% menos). No es "el doble" del promedio. Tabla en `verificacion/laterales_regateados_fotmob_20261222.csv`.

## Calificación de encaje 1-10 (lámina 14 y láminas de jugador; carrusel de 16)
Fórmula y pesos en `encaje.py`: genera 40%, llega 20%, defiende 40%. Loor 8.0, Nevárez 7.0, Duarte 6.5, Echeverría 6.5, Éder 6.3; Mauro 3.2, Garza 2.6.
Los pesos son criterio editorial. En defensa pesan % de duelos y veces regateado, no duelos y entradas totales, porque los equipos de Nunes suelen tener el balón y el volumen depende de cuánto se defiende.
Sensibilidad: con pesos de 15 a 60% por bloque, Loor es primero en 70% de los casos y Duarte en 30%. Si se promedian los 8 datos del radar (volumen), Duarte 8.1, Nevárez 7.6, Loor 5.5. No hay ajuste por nivel de liga ni por minutos; no incluye precio ni plaza de extranjero.
