# catálisis | Tiago Nunes, Tigres y el mercado
## Relevo para Claude Code · Jaime · Especial de tres partes

**Si vas a continuar hoy, empieza por los laterales.** La conclusión editorial de la parte 2 es que, si solo se pudiera hacer un fichaje, priorizaríamos un lateral capaz de crear ocasiones. Hay una alternativa interna que vale la pena contrastar antes de recomendar una compra. ¿Qué pasaría si Garza tuviera más libertad para atacar? El dato permite detectar una carencia de producción. Para separar el papel que le asignaron de lo que puede hacer, hace falta ver partidos.

**Corte de trabajo.** El paquete de Jaime identifica la consulta como 19 de diciembre de 2026. Usamos Apertura 2026, jornadas 1 a 17, y ligas de Nunes de 2018 a 2026. Son datos aportados con ese corte. Este relevo verifica cálculos internos, sin comprobar en vivo los hechos, contratos, fichajes ni anuncios. El repositorio mencionado era `claude/loving-brown-rni1mq`, ruta `catalisis_nunes/`. Esta copia se armó fuera de Git. Verifica la rama y las diferencias antes de integrar. No se hizo push.

### Guía de lectura
1. Historia editorial y decisiones de Jaime.
2. Nunes, resultados por etapa y puestos para Edu Torres.
3. Táctica, contexto de cada liga e hipótesis descartadas.
4. Diagnóstico de Tigres y modelo de goles.
5. Los 19 jugadores de campo, refuerzos y conclusiones por posición.
6. Scouting reproducible, candidatos, revisión de video y plan de la parte 3.
7. Producción, archivos finales y lenguaje gráfico.
8. Reproducción técnica, fuentes, límites y pendientes.

## 1. Qué se hizo y por qué

- **Parte 1 · ¿Quién es Tiago Nunes y cómo encajaría en Tigres?** Quedó en 15 piezas. Perfil, títulos, trayectorias, resultados, dibujos, posesión, defensa, recuperaciones y qué encontraría en Tigres. Se cerró anunciando un análisis de 19 jugadores. La versión inicial de 8 y la propuesta de 20 están superadas.
- **Parte 2 · ¿Quién encaja con Nunes?** Ocho piezas. Jaime pidió cubrir defensas, medios y delanteros y dar cabida a todos los extremos, sin convertirlo en un listado de aprobados y reprobados. Cambió la portada, se simplificó la metodología, se incorporaron imágenes y videos y se respondió la pregunta de portada en el cierre.
- **Parte 3 · ¿Qué lateral ficharías para Tigres?** Es la promesa que ya aparece en la parte 2. Falta investigación de mercado, revisión de partidos y producción. El filtro numérico de la sección 6 es trabajo nuevo de este relevo, no una lista aprobada por Jaime. Los extremos y los nueves quedan disponibles como investigación posterior.
- El mensaje de Edu Torres motivó un gráfico aparte sobre posiciones de liga. No confundirlo con la parte 3. No hay constancia aquí de publicación, entrega a terceros ni autorización para publicar.
- La conversación empezó con opiniones de un hilo de @PavlinhoR. Úsalas como preguntas. La prueba es el dato o la jugada identificada. La captura de televisión sobre posesión, salida limpia y bandas tampoco demuestra cómo jugará Tigres.
- El material inicial refería reportes de Edu Torres, Willy González y un acuerdo verbal por un año atribuido a César Luis Merlo. Para reutilizarlo, confirmar fecha, situación oficial y duración en el club. Hasta entonces mantener el condicional. Ningún mensaje privado ni captura de DM debe ir al carrusel.

## 2. Nunes · 210 partidos de liga, ocho clubes y once torneos

Se filtró por `dirigido_por_nunes == si`. Se excluyeron el walkover de Cristal del 05-02-2023 y los encuentros de LDU dirigidos por el asistente el 24 y 30 de agosto de 2025. Los 210 son de liga. No sumar torneos estatales, copas, amistosos ni Libertadores. Fuente reproducible en `referencias/partidos210.csv`. Promedios sin él corresponden al mismo club en las temporadas incluidas, con técnicos anteriores o posteriores.

| Club | PJ | Pts | Pts/PJ | Sin él | Posesión | GF/PJ | GC/PJ | Goles medios por equipo en su liga |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Athletico 2018–19 |56|94|1.68|1.35|55.2%|1.57|0.95|1.12|
| Corinthians 2020 |8|9|1.125|1.40|54.3%|1.38|1.50|1.22|
| Grêmio 2021 |7|2|0.29|1.32|61.7%|0.29|1.43|1.10|
| Ceará 2021 |20|26|1.30|1.33|46.9%|1.00|0.95|1.10|
| Sporting Cristal 2023 |35|68|1.94|—|58.3%|1.74|0.89|1.29|
| Botafogo 2023 |5|4|0.80|1.82|54.8%|0.80|1.40|1.25|
| U. Católica 2024–25 |36|58|1.61|1.92|52.9%|1.58|1.14|1.33|
| LDU Quito 2025–26 |43|73|1.70|1.66|54.3%|1.49|0.93|1.22|

**Duración.** Entre 20 y 35 partidos hay un salto natural. Las cuatro etapas de 35 o más suman 293 puntos en 170 juegos, 1.724 por partido. Las cuatro de 20 o menos, 41 en 40, 1.025. Son promedios ponderados por partidos. En 17 jornadas equivaldrían aritméticamente a unos 29 y 17 puntos. No proyectar eso como pronóstico. Ganar puede ayudar a durar y la calidad de las plantillas cambia. Se abandonó el corte de diez meses por la incertidumbre de las fechas de contratación, especialmente Cristal y Corinthians. Tampoco existe una barrera mágica de 35 juegos. Dos fases regulares de Liga MX suelen sumar 34 antes de liguilla.

**¿Mejoró a sus clubes?** El contraste más favorable es Athletico, +0.33 puntos por juego. LDU apenas +0.04. Ceará quedó parecido. U. Católica rindió menos que con los demás técnicos y Cristal carece de tramo comparable. En las cuatro etapas largas marcó más y concedió menos que la media de su propia liga. Entre las cortas, Ceará concedió menos, pese a no destacar en puntos. Es mejor describir estas diferencias que prometer éxito o afirmar que siempre deja espacios. Los porcentajes del hilo no coinciden en varios casos. Con puntos obtenidos sobre posibles en liga, Cristal 64.8%, Botafogo 26.7%, Católica 53.7%, LDU 56.6%. Se desconoce la base del hilo.

### Puestos por torneo · archivo independiente para Edu Torres

| Torneo | Recibió | Al salir | Final del club | Dirigió / total |
|---|---:|---:|---:|---:|
| Athletico 2018 |19.º|Cerró|7.º|26/38|
| Athletico 2019 |Inicio|6.º|5.º|30/38|
| Corinthians 2020 |Inicio|13.º|12.º|8/38|
| Grêmio 2021 |Inicio|20.º|17.º|7/38|
| Ceará 2021 |8.º|Cerró|11.º|20/38|
| Cristal 2023 |Inicio|Cerró|3.º acumulado|35/36|
| Botafogo 2023 |2.º|Cerró|5.º|5/38|
| Católica 2024 |12.º|Cerró|5.º|25/30|
| Católica 2025 |Inicio|8.º|2.º|11/30|
| LDU 2025 |4.º|Cerró|2.º|24/40|
| LDU 2026 |Inicio|6.º|4.º|19/40|

Cerró seis torneos. En los otros cinco, el club terminó mejor colocado que el día de salida. No adjudicarle el puesto final ni atribuir el cambio al relevo por sí solo. Botafogo jugó 38, Nunes dirigió los últimos cinco, empató cuatro y perdió uno. Jaime pidió quitar la explicación adicional del segundo lugar para dar aire al gráfico. Cristal figura con 36 en la tabla por el resultado administrativo, jugó 35. En Perú fue 2.º en Apertura y 4.º en Clausura. LDU fue 3.º y 5.º en las fases iniciales de 2025 y 2026. En los hexagonales acabó 2.º y 4.º.

Ver `referencias/Trayectoria_limpia.xlsx` con fechas y enlaces, PDF del gráfico, `Salidas.xlsx` y `puestos.py`. Los cortes son al terminar el día local del anuncio. Incluyen resultados de esa noche. Para Chile en mayo de 2025, por ejemplo, Católica pasó de 7.º tras jugar a 8.º al cierre. Se reconstruyeron diez posiciones intermedias con resultados de FotMob conservados en `referencias/fechas`. Las tablas finales se documentan por separado. Si Edu pide el texto, mandarlo cronológico y en dos bloques, 2018–21 y 2023–26.

### Contexto biográfico y copas

La documentación previa sitúa su nacimiento el 15-02-1980 en Santa Maria, Brasil, y su paso de la preparación física al banquillo. 46 años al corte, no usar esa edad sin actualizar. Los títulos fuertes para contar son la Sudamericana 2018 y la Copa do Brasil 2019 con Athletico. El material histórico también menciona Paranaense 2018, Gaúcho 2021 y J.League Cup/Sudamericana Championship 2019. La portada antigua habla de siete trofeos. Antes de repetir ese total verificar el palmarés completo, función y criterio del conteo. No deducirlo de las tablas de liga.

Libertadores 2025, marcadores con LDU primero según el relevo previo. Botafogo 0–1 y 2–0, São Paulo 2–0 y 1–0, Palmeiras 3–0 y 0–4, global 3–4 en semifinales. Son referencias de archivo, no parte de los 210. Evitar atribuir el desarrollo de jugadores a un solo entrenador.

## 3. Qué sí sabemos del juego

- **Dibujo inicial.** En 210 partidos, 67 veces 4-2-3-1 y 56 veces 4-3-3, 123 en conjunto. El 4-4-2 apareció 25 veces. Athletico usó 4-2-3-1 en 25 de 56, Corinthians 8 de 8, Grêmio 4 de 7 y Ceará 19 de 20. Cristal usó 4-3-3 en 28 de 35. Botafogo empató entre 4-3-3 y 3-5-2, dos juegos cada uno. Católica jugó 4-4-2 en 16 de 36. LDU usó 3-4-3 en 11 de 43 y abrió con tres o cinco atrás en 32 de 43. Existen cambios de estructura. Observar el rol de lateral y carrilero por separado. La alineación inicial no permite reconstruir las fases del partido.
- **Posesión.** Siete de ocho promedios arriba de la liga, con Ceará como excepción. En las tres etapas largas comparables, el mismo club registró algo más de balón con otros técnicos. Se puede decir que sus equipos suelen tener la pelota. No está demostrado que él eleve la posesión, que la salida sea limpia o que la amplitud sea obligatoria.
- **Recuperar arriba.** Puestos de temporada completa con varios técnicos. Athletico 2018 fue 12.º/20 y 2019 4.º/20. Ceará 8.º/20. Católica 13.º y 9.º de 16. LDU 2.º/16 en ambos años. Para la pieza pública se pidió al menos media temporada a cargo y datos disponibles. Los otros casos están en `referencias/etapas.txt`. No confundir recuperar cerca del área rival con número o calidad de presiones.
- **De dónde salían los goles.** Por posición registrada, extremos incluyendo RM/LM, puntas, medios y defensas, respectivamente. Athletico 2019 marcó 20, 12, 7, 10. Cristal 2023 marcó 22, 16, 15, 7. LDU 2025 marcó 21, 23, 16, 5. Tigres marcó 2, 5, 11, 0. Así, extremos más puntas generaron 32/49, 38/60, 44/65 y 7/18 de los goles atribuidos a jugadores, aproximadamente 65%, 63%, 68% y 39%. Se excluyen autogoles a favor y el walkover. Son temporadas completas, no todos los partidos los dirigió Nunes. En la parte 2 se compara solo LW/RW para métricas de extremos. No reutilizar esas agrupaciones como si fueran idénticas.
- **LDU 2026.** Recibió 0.875 por juego en 40 fechas, la mejor cifra de su liga. Con Nunes fueron 15 en 19, 0.789. Sofascore para toda la campaña muestra 14.4 tiros por juego, 3.º, y 1.258 goles esperados, 5.º y cerca de la media de 1.254. Marcó 44 ante 50.31 esperados. Falló 52 de 80 ocasiones claras, 65%, 14.º ordenando de menor a mayor tasa de fallo. La semejanza con Tigres es descriptiva. No equiparar los modelos de Sofascore y FotMob ni atribuirle los 40 partidos.
- **Lo que no sabemos.** Faltan PPDA, presiones, conducciones y pases progresivos, velocidad de centrales, altura real del bloque, orientación de las recuperaciones y volumen específico de centros en juego abierto. Las comparaciones con Sampaoli o Diniz, juicios sobre actitud y exigencias concretas del técnico no están respaldados. De 210 partidos solo ocho traen xG a favor, cinco de Botafogo y uno en Corinthians, Grêmio y Ceará. Esto actualiza la nota inicial.

## 4. Tigres · diagnóstico del Apertura 2026

| Indicador | Tigres | Lectura en 18 equipos |
|---|---:|---|
| Puntos |18|14 como local, 4 de visita|
| Goles |18|16.º. Media 25.28|
| Goles esperados |25.34|9.º. Media 25.67|
| Recibidos |25|9.º ordenando de menos a más|
| Goles esperados en contra |27.02|12.º. 1.59 por partido frente a 1.51|
| Posesión |51.24%|9.º|
| Recuperaciones en tercio final |4.2|2.º. Media 3.47|

La definición estuvo por debajo de la calidad estimada de los tiros. También hubo un problema de volumen y calidad por resolver, especialmente de visita. En ocho juegos de local promedió 1.50 goles, 1.73 esperados y 1.46 esperados en contra. En nueve salidas hizo 0.67, produjo 1.28 y permitió 1.70 esperados por juego. La diferencia real global fue −7, la esperada −1.68. Los goles recibidos quedaron dos por debajo de lo esperado. No inferir una ventaja defensiva sostenible.

**Modelo interno.** Poisson independiente con tasas de cada partido, sumando tres veces la probabilidad de ganar y una vez la de empatar, da 22.575 puntos frente a 18 reales. Con media total 25.34, la probabilidad de anotar 18 o menos bajo ese modelo es 8.18%. Eso no es la probabilidad de que la mala suerte haya causado el resultado ni acredita incapacidad de definir. El modelo ignora marcador, secuencia, dependencias y error del proveedor. No convertir la brecha en puntos que el equipo merecía. Ver `referencias/Tigres17.csv`.

El promedio de recuperaciones de Liga MX incluye liguilla para los ocho clasificados y Tigres no jugó esa fase según las notas. El resto usa fase regular. Clausura 2026 es otro torneo. Correa registró 6 goles y 8 asistencias y Brunetta 7 y 4. Correa no aparece con Tigres en el Apertura. El CSV de resultados del Clausura se corta en J14 y el de plantilla alcanza 17 partidos. No explicar el cambio de rendimiento solo por una salida.

## 5. Plantel · los 19 jugadores de campo

Se excluye del cruce a Nahuel Guzmán, portero con 1,530 minutos. Las posiciones son etiquetas del proveedor, no una evaluación de su mejor rol. Revisar especialmente Loroña, Rômulo, Diego Sánchez y Monreal antes de afirmar que siempre actuaron en esa posición. Ver `scouting/Plantel.csv` y el Excel para todos los indicadores. En las tablas siguientes los minutos y los goles más asistencias son de Tigres. Las tasas son por 90 del torneo entero, incluso para quienes cambiaron de club.

### Centrales · fortalezas complementarias

| Jugador | Min | G+A | Duelos ganados | Recuperaciones | Lectura |
|---|---:|---:|---:|---:|---|
| Joaquim |1114|0+2|5.90|2.42|73 duelos ganados. Cuarto entre 60 centrales con dato y 450+ minutos.|
| Alan Franco |1136|0+0|5.23|4.83|61 recuperaciones. Líder de los cuatro en este rubro, décimo de 59 en la liga.|
| Rafael Guerrero |661|0+0|5.17|4.36|Arriba de ambas medianas. Menos minutos, revisar sostenibilidad y decisiones.|
| Rômulo |781|0+0|3.69|3.69|2.07 intercepciones. Revisar cuándo actuó de central y cuándo más adelantado.|

Medianas de la liga 4.30 y 3.42. Los indicadores describen volumen, no porcentaje ganado, velocidad, defensa del espacio o calidad de pase. **Corrección importante**. Una primera lectura penalizaba a Joaquim por recuperar menos. Jaime señaló su papel de sostén. La decisión fue mostrar funciones separadas y comprobar el duelo, donde sí destaca. Tampoco respaldan los datos vender a Franco. Hay argumentos para construir desde la pareja, sin declarar la defensa resuelta.

### Laterales · primera prioridad

| Jugador | Min | Pases para tiro totales | Por 90 | Recuperaciones por 90 |
|---|---:|---:|---:|---:|
| Jesús Garza |1094|7|0.58|3.87|
| Mauro Laínez |966|3|0.28|3.54|
| Vladimir Loroña |554|3|0.49|2.92|
| Francisco Reyes |161|2|1.12|1.68|

Son 15 en 2,775 minutos, 0.4865 por 90. En Athletico fueron 1.3184 entre ocho laterales y en LDU 1.4376 entre dos. Al exigir 600 minutos, 0.437 contra 1.308 y 1.438. La diferencia persiste. Reyes tiene menos de dos partidos completos. No proyectar su tasa. El dato de centros precisos de Loroña está vacío. Garza y Mauro quedaron en percentiles 62 y 88 de entradas más intercepciones con 600 minutos y en 6 y 3 de centros completados en el análisis amplio. Loroña llegó a 93 en la primera métrica con corte 450. Son acciones por minuto, no eficacia defensiva.

**Interpretación**. Preguntar cuánto depende de instrucciones, balón parado, lado, compañero y altura de recepción. Para elegir banda hay que comparar el costo de darle más libertad a Garza con traer un lateral izquierdo o derecho. Recuperar o centrar más veces no equivale a defender o centrar mejor.

### Volantes y mediapunta

| Jugador | Min | G+A | Recuperaciones | Pases para tiro | Lectura |
|---|---:|---:|---:|---:|---|
| Juan Brunetta |1388|10+4|3.18|3.50|Participó en 14 de 18 goles. 54 pases para tiro y 71 remates.|
| Fernando Gorriarán |1333|1+2|5.00|1.62|Conecta recuperación y creación. 24 pases para tiro.|
| César Araujo |852|0+0|4.75|0.74|Recupera a un ritmo cercano a Gorriarán, genera menos remates.|
| Henrique Simeone |184|0+0|4.40|0.98|Dos pases para tiro. Muestra insuficiente para concluir.|

Los volantes DM/CM de Athletico y LDU promediaron 5.95 y 4.50 recuperaciones, 1.54 y 1.14 pases para tiro. Los mediapuntas AM de Athletico promediaron 1.34 pases para tiro. LDU no registró AM. Por eso Brunetta se contrasta con Athletico en la segunda lámina. Su 14/18 equivale a 77.8%, una concentración importante. Sigue siendo una pregunta abierta qué pasa si lo neutralizan. En la agrupación histórica amplia con 600 minutos, Brunetta tuvo percentil 100 en xA, 95 en xG, 93 en pases clave, 98 en toques en el área y 84 en recuperaciones en último tercio. Esa agrupación combina mediapuntas con jugadores de banda.

### Extremos · dos goles entre cinco

| Jugador | Min Tigres | G+A Tigres | Pases para tiro | Regates exitosos | Tiros | Recuperaciones |
|---|---:|---:|---:|---:|---:|---:|
| Diego Lainez |1142|0+1|1.65|1.50|2.05|4.96|
| Diego Sánchez |849|1+0|1.48|1.27|1.48|5.09|
| Ozziel Herrera |557|1+0|1.45|1.78|3.72|3.23|
| Emi Gómez* |479|0+1|1.30|1.73|1.52|4.12|
| Ricardo Monreal* |340|0+0|1.15|1.29|1.73|6.76|
| Athletico 2019 |—|—|1.38|1.24|2.92|3.26|
| LDU 2025 |—|—|2.12|2.21|2.42|4.53|

Asterisco indica tasas con el equipo anterior. Los cinco extremos de cada referencia se agruparon como LW/RW. Lainez produjo 21 pases para tiro y 26 remates sin gol. Sánchez aportó un gol en 14 tiros y recuperó 0.85 balones en último tercio por 90. Ozziel tuvo 23 tiros, un gol, ninguna asistencia y 557 minutos. **Más tiros no lo hacen el mejor extremo**. Jaime cuestionó esa lectura. Revisar calidad de tiro, decisiones, pérdidas y último pase. No convertir la impresión en un juicio sobre su actitud.

**Emi Gómez es la pregunta clave.** Jaime pidió integrar Puebla para evitar juzgarlo por nueve partidos con Tigres. En 830 minutos acumuló 16 regates exitosos, 12 pases para tiro, 14 remates y 38 recuperaciones. Aporta desequilibrio individual, entre ambos promedios en regate. Queda por debajo de ambos en tiros y pases para tiro. Su xG por 90 fue 0.08. En el grupo amplio con 600 minutos estuvo en percentil 72 en regates, 21 en xG y 12 en recuperaciones altas. La recuperación total y la del último tercio miden cosas distintas. El expediente permite darle oportunidad y comprobar si llega al área. No permite asegurar que resuelve la falta de gol. Monreal destaca por recuperar, pero sus 6.76 incluyen Necaxa. Hay que revisar dónde recupera y si traduce eso en ocasiones para Tigres.

### Delanteros · probar antes de comprar

| Jugador | Min Tigres | G+A Tigres | Tiros | Toques en área | Pases para tiro | Recup. último tercio |
|---|---:|---:|---:|---:|---:|---:|
| Rodrigo Aguirre |911|3+1|1.98|2.96|0.59|0.40|
| Guillermo Martínez* |439|2+0|3.11|5.30|1.10|0.18|

Aguirre registró 20 tiros y ganó 5.04 duelos por 90. En el grupo de delanteros con 600 minutos quedó en percentil 4 en toques dentro del área y 16 en tiros. Martínez registró 17 tiros en 492 minutos totales. En el corte de 450 llegó al percentil 72 en tiros y 7 en recuperación alta. Los nueves de Athletico y LDU promediaron 2.86 y 3.34 tiros y 1.50 y 1.16 pases para tiro. Martínez se acerca en remate, pero su muestra es corta. Antes de invertir, darle minutos y revisar si puede fijar centrales, recibir, descargar y atacar el área. La hipótesis del nueve que presiona requiere video, no se midió presión individual.

### Refuerzos del torneo y altas futuras

| Jugador | Equipo anterior | Min anteriores | G+A anteriores | PJ Tigres | Min Tigres | G+A Tigres | Min torneo |
|---|---|---:|---:|---:|---:|---:|---:|
| Emiliano Gómez | Puebla |351|1+0|9|479|0+1|830|
| Ricardo Monreal | Necaxa |286|0+0|10|340|0+0|626|
| Guillermo Martínez | Pumas UNAM |53|1+1|7|439|2+0|492|

Los valores previos son diferencias entre la fila combinada y el archivo de refuerzos. No prorratear remates, regates o recuperaciones. Si llegan nuevas altas, crear registros separados en `scouting/altas_pendientes.csv` por jugador, club y periodo con identificador, estado y fuente. Distinguir alta oficial, reporte, sugerencia de Jaime y resultado del filtro. Este paquete no acredita otros fichajes. Verificar si los candidatos siguen fuera de Tigres antes de incluirlos. No asociar solo por nombre, pues hay homónimos en los 400 jugadores.

## 6. Scouting para la parte 3

**Decisión editorial vigente.** La prioridad es un lateral creador. Como siguiente necesidad, un extremo que llegue a zona de remate y no dependa solo del regate. Tercero, evaluar a Martínez antes de contratar un nueve. No afirmar que esos tres puestos son las únicas carencias. La base de centrales y medio aporta fortalezas medibles. Faltan salida, defensa de transiciones, juego sin balón y profundidad de plantilla. La evaluación de mercado sigue abierta.

### Primer filtro nuevo y reproducible

Universo inicial disponible, Liga MX AP26. Sin dinero, edad límite, nacionalidad, cupos ni ligas objetivo definidos por Jaime. No imponer esos filtros. Excluir filas que contengan UANL y separar laterales LB/RB de carrileros LWB/RWB. Calcular tasas por 90 con minutos totales. Dentro de cada posición y corte conservar para el cálculo solo filas con ambas métricas. Aplicar cuartil superior de la principal y mediana o más de la secundaria, con cuantiles lineales de pandas y sin redondear antes. Mantener en la salida las filas con datos insuficientes. Es una regla exploratoria de priorización para video, no un puntaje de calidad ni una predicción de éxito.

| Rol | Señal principal | Apoyo | Externos con 600+ | Con ambas | Pasan |
|---|---|---|---:|---:|---:|
| Laterales | Pases para tiro ≥1.137442 aprox. | xA ≥0.093825 aprox. |25|24|5|
| Extremos | xG ≥0.28354 | Regates exitosos ≥1.57393 |29|28|5|
| Nueves | xG ≥0.62206 | Toques en área ≥4.70491 |25|24|6|

Pases clave y xA están correlacionados. El segundo matiza la calidad de lo generado, no es una segunda prueba independiente. Los goles esperados pueden incluir penales. Abrir juego en movimiento y balón detenido antes de decidir. Las tasas exploratorias de otros atacantes no prueban eficacia al definir o presión.

| Lateral | Equipo del corte | Lado según CSV | Min | Pases para tiro/90 | xA/90 | Centros completos/90 | Revisión |
|---|---|---|---:|---:|---:|---:|---|
| Mauricio Cuevas | Santos Laguna | RB |1509|2.028|0.184|1.431|Desagregar sus 34 pases para tiro por jugada y balón parado.|
| Francisco Venegas | Pachuca | LB |1244|1.881|0.103|1.158|26 pases para tiro. Revisar destino y calidad de los centros.|
| Emmanuel Echeverría | Santos Laguna | LB |854|1.370|0.099|1.265|Contrastar con Cuevas para separar efecto del sistema y banda.|
| Jesús Gallardo | Toluca | LB |1149|1.175|0.136|0.627|3.60 toques en el área por 90. Revisar llegada interior y retorno.|
| Kevin Álvarez | América | RB |790|1.139|0.107|0.684|Entra por margen mínimo. No tratarlo como selección robusta.|

**Sensibilidad.** A 450 minutos pasan siete laterales, a 600 cinco y a 900 tres. Cuevas, Venegas y Gallardo pasan en las tres variantes. Al bajar a 450, también aparecen Brian García, Santiago Simón y Carlos Sánchez. Kevin queda fuera porque se mueve el umbral. Venegas queda justo en la mediana de xA a 900. Echeverría y Álvarez no alcanzan 900. Mantener cifras sin redondear para aplicar el filtro. El orden de la tabla es por pases para tiro y no decide la compra. Ningún nombre implica seguimiento real de Tigres, disponibilidad o interés de su representante.

**Otras rutas a 600.** Extremos para revisar, Lucas Ocampos, Ismael Díaz, Alexis Vega, Helinho y Brian Rodríguez. Nueves, Julián Carranza, Gabriel Fernández, Henry Martín, Salomón Rondón, Federico Viñas y Paulinho. No presentar una operación como viable por jugar en Liga MX. Hay sesgo hacia equipos que atacan más y jugadores con penales. Si se exploran otras ligas, aplicar el mismo criterio por liga y por rol, revisar calidad de rivales, etapa y proveedor, y reportar el tamaño de la muestra. No agregar jugadores externos sin fuente.

### Qué hacer antes de presentar candidatos

1. Actualizar altas, bajas, préstamos y registro de Tigres. Fechar cada evidencia y revisar si hay una opción interna o juvenil omitida por el corte de 90 minutos. Confirmar pie, perfil real, banda y experiencia en línea de cuatro y de cinco.
2. Revisar por lado a Garza, Mauro, Loroña y Reyes con el mismo protocolo que a los candidatos. Comparar recepciones, libertad para subir, extremos que cierran hacia dentro, coberturas y quién ejecuta los balones detenidos. No descartar un jugador solo porque el sistema le pide quedarse.
3. Propuesta de video, tres partidos completos por candidato cuando estén disponibles, uno ante bloque bajo, uno de ida y vuelta y otro contra un rival que lo obligue a defender. Dejar fecha, rival, minuto, marcador, rol, URL, evidencia favorable y ejemplo contrario. Si solo hay resúmenes, declarar esa limitación.
4. Etiquetar desdoble exterior, llegada interior, centro atrás, pase al área, pase que acaba en tiro, acción a balón parado, pérdida y regreso, uno contra uno defensivo y segundo poste. Registrar oportunidades y errores, no solo aciertos. Nunca traducir duelos ganados por 90 como porcentaje de éxito.
5. Verificar al menos otro torneo, minutos y lesiones documentadas, fin de contrato, opción de compra, propiedad, costo y salario solo si hay fuente, tipo de operación, reglas de registro y elegibilidad. Guardar fecha, fuente y nivel de confianza. Valor de mercado y precio de transferencia son cosas distintas. Si no hay datos, escribir pendiente.
6. Preparar una ficha por candidato con fortaleza, duda, comparación interna, costo conocido o pendiente y veredicto condicional. Separar la mejor opción deportiva de la operación viable. Si no se verifica mercado, titular «Laterales para seguir» y explicar que se trata de un ejercicio de datos.
7. Guion tentativo de ocho piezas. Pregunta por el lateral, brecha de Tigres, cómo se filtró, tres perfiles con jugada y riesgo, comprar frente a potenciar al actual, conclusión y pregunta al lector. No fijar tres nombres hasta pasar los controles. La parte 2 prometió laterales, no una lista de 16 supuestos fichajes.

## 7. Entregables, estilo y decisiones de montaje

**Orden de autoridad.** Este relevo y el archivo de cada pieza final prevalecen sobre las propuestas. Los datos fuente y la comprobación aritmética prevalecen sobre el texto si algo no cuadra. Avisar de cualquier corrección antes de reutilizar. No hay evidencia de cuál versión terminó en Instagram.

| Material | Dónde verlo | Decisión |
|---|---|---|
| Técnico | `referencias/Parte1.jpg` y carpeta opcional `finales/Parte1/` | Copia de Especial/Tecnico.zip con los cambios 1, 13, 14, 15. Es la edición que enlaza con el plantel. |
| Jugadores | `referencias/Parte2.jpg` y `finales/Parte2/` | Copia de Jugadores_Final.zip con Caption.txt y portada de tres caras. |
| Historia de expectativa | `finales/Historias/Tigres_Nunes_Manana.mp4` | 12 s, 1080×1920. El texto dice “Parte 2 · Mañana”. Solo vale un día antes. |
| Copia pequeña | `finales/Historias/historia720.mp4` | Mismo montaje a 720×1280. |
| Referencia de estilo | `finales/Historias/Tigres720.mp4` | Historia anterior de Nunes. No confundir con historia720.mp4. |
| Edu Torres | `referencias/Trayectoria_limpia.pdf` y Excel | Un solo gráfico por orden cronológico. |
| Captions | `referencias/caption_parte2.txt` y `caption_v4.txt` | El primero corresponde al ZIP final. El segundo es un borrador histórico del técnico. Revisar sus afirmaciones temporales. |

El ZIP ligero trae vistas, referencias, fuentes de datos, código y análisis. El completo suma las piezas terminadas. El compacto no necesita los videos para recalcular. Las vistas de videos son fotogramas, no reproducen la secuencia. La primera edición todavía dice “1 de 2” en el encabezado porque entonces eran dos publicaciones. La serie creció a tres. Corregir numeración si se reedita. No cambiar materiales históricos a escondidas. La portada de la parte 1 menciona un posible acuerdo, no constituye un comunicado.

**Parte 2, orden inalterado.** 01 fotomontaje de tres caras, pregunta corta y escudo. 02 Brunetta comparado solo con los mediapuntas de Athletico y explicación de los dos referentes. 03 video de Joaquim y tabla de cuatro centrales. 04 Brunetta, Gorriarán y Araujo. 05 cinco extremos con minutos, goles y asistencias en Tigres. 06 video con barras de creación de laterales. 07 video de Emi con Puebla y cruce de sus dos clubes. 08 conclusión, orden de prioridades y toma de Nunes con «¿Qué lateral ficharías para Tigres?». La portada inicial «¿Tiene Tigres la plantilla que necesita Tiago Nunes?» y los ZIP previos son históricos. No usar la portada vieja que pueda estar suelta en TigresParte2.

**Estilo de Jaime.** Español mexicano natural, sin dobles sentidos, afirmaciones claras y leíbles en celular. Una idea por lámina. Mostrar qué compara cada barra, mínimo de minutos y fuente. Explicar los pases para tiro como el último pase antes de un remate. Evitar “jugador frío”, adivinar intenciones y llamar excelente o malo a alguien por una sola métrica. Mantener “catálisis” en minúscula con acento. Leer `skill_catalisis/SKILL.md` y `references/{lenguaje,metodo,caption}.md` dentro de esa carpeta. Actualizar consejos de plataforma si se vuelven a usar.

- Carrusel 1080×1350, formato 4:5, cuatro PNG y cuatro MP4 en la segunda parte. Fondo crema #F4F1EC, tinta #16151A, márgenes de 60–65 px, Inter ExtraBold, JetBrains Mono para créditos, azul #2466C7 para énfasis y un toque naranja o verde si ayuda. Escudos reales, aire, sin etiquetas amontonadas ni semáforos individuales. Comparar en una vista de unos 360 px de ancho.
- Videos de jugadores en marco crema con nombre, posición, club del clip, escudo y crédito. Mantener la velocidad original, dejar ver la jugada y pasar al dato con una transición breve. Jaime descartó el degradado oscuro con línea dorada, el encogimiento del clip y los swooshes. El cierre de la parte 2 conserva color natural. En carrusel se dejaron sin audio.
- Historia vertical aparte. Blanco y negro cálido, tipografía Anton y serif cursiva, música discreta. La apertura definitiva muestra la cancha y portería sin la frase “El Volcán en erupción”. Siguen la tribuna y el plantel en movimiento, un primer plano del plantel en lugar del corte de Joaquim, Nunes caminando y el cierre con escudo. Se ajustó el texto a “Mañana” porque Jaime planeaba subir el teaser un día antes. Si el post ya salió, adaptar el cierre. No hay métricas de audiencia para afirmar que una hora específica sea óptima.
- El último fotomontaje de portada procede de una imagen generada guardada en el proyecto. Tratarlo como montaje ilustrativo, no como fotografía documental. Para rostros nuevos priorizar originales, sin redibujar identidades. Fotos de fichas del plantel atribuidas al Club Tigres. Escudos de Wikipedia, videos aportados por Jaime con créditos visibles, entre ellos Club Tigres, @gerrypumass y Libertadores. No dar por liberados los derechos de imágenes, música o video. Revisar licencias y atribución antes de reutilizar.
- Entregar piezas por separado, ZIP y caption copiable. Jaime tuvo problemas de descarga con archivos grandes. Si se repite, ofrecer MP4 ligero con H.264, AAC y faststart. No publicar ni enviar mensajes a Edu automáticamente.

## 8. Datos, ejecución y controles

### Arranque desde la carpeta que contiene CLAUDE.md

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python auditoria.py
python puestos.py
python analisis/nunes_etapas.py
python analisis/perfil_tigres.py 600
python analisis/perfil_tigres.py 450
python datos_cruce.py
python scouting.py
```

En Windows se puede llamar a `.venv/Scripts/python.exe` en lugar de activar el entorno. Si no hay base horaria del sistema, instalar tzdata. Los scripts analíticos trabajan con archivos locales. `auditoria.py` regenera tablas de partidos, centrales y puntos del modelo. `scouting.py` vuelve a generar los CSV analíticos y el Excel. Guardar comentarios manuales en las plantillas separadas, fuera de esas salidas. Los textos de consola conservados en referencias son instantáneas. No son una sincronización en vivo.

- `datos/` incluye las notas del proveedor, 400 jugadores y 18 equipos de Liga MX, partidos y tablas de liga, plantillas históricas de los tres clubes y notas de verificación. Leer primero `datos/nota_nunes_datos.md`. Los archivos raw HTML que algunas notas citan no están incluidos. En este corte ya existe `nota_ceara.md`. El handover inicial es material histórico y sus advertencias de archivos faltantes pueden haber caducado.
- FotMob es la fuente principal documentada. Sofascore aparece en columnas concretas de Ecuador y Chile. No acreditar una extracción directa de Opta sin evidencia. Ningún número de este documento certifica que se haya consultado nuevamente un servicio externo.
- Las etiquetas combinadas de equipo explican que haya 24 cadenas distintas en jugadores. No contar esas cadenas como clubes. No mezclar los 17 partidos de liga de un equipo con la suma de minutos de sus jugadores. Para tasas usar 90 × eventos / minutos. Para una posición usar 90 × suma de eventos / suma de minutos de quienes tienen ese dato. No promediar las tasas individuales sin ponderar. Para goles por posición excluir autogoles y separar los tres refuerzos.
- Las 400 filas de AP26 tienen al menos 90 minutos según la nota. Hay 183 blancos en recuperaciones altas y 170 en centros precisos. Las 400 filas carecen de presiones, pases progresivos y conducciones progresivas. Faltan 55 xG y 23 xA. No imputar cero. `recuperaciones_campo_rival` significa último tercio, no toda la mitad rival. Los centros completos son conteos, no porcentaje de precisión. Los percentiles excluyen blancos por columna y usan rango medio con empates. Revisar el tamaño disponible y el sesgo por cobertura antes de comparar.
- `analisis/perfil_tigres.py` conserva los grupos amplios originales, con AM junto a extremos y carrileros junto a laterales. `datos_cruce.py` y `referencias/Cruce19.csv` agrupan DM/CM/AM para una exploración previa. Para el corte final por posición usar `scouting/Referencias.csv` que separa AM y DM/CM. En Tigres las referencias agregadas LW/RW y ST suman los clubes anteriores de las tres filas mixtas. No atribuir esas tasas a su camiseta actual. `scouting/Plantel.csv` separa minT de minutos totales.
- `referencias/archivos_finales.tsv` contiene nombres, tamaños y huellas SHA-256 de los originales. `produccion/` guarda scripts históricos, algunos con rutas relativas, scripts encadenados, materiales intermedios y dependencias adicionales. Es referencia de diseño, no un proyecto audiovisual portable de un solo comando. No sobrescribir los finales. El paquete adicional de recursos trae las fotos de fichas, la portada ilustrativa, tipografías disponibles y los clips fuente de la parte 2. No incluye todos los brutos de las historias ni el repositorio.
- La captura, el hilo, las fechas de Wikipedia, la hipótesis del año de contrato y las opiniones sobre fichajes necesitan verificación actual si se reutilizan. Las fuentes históricas pueden discrepar. Conservar el aviso de fecha junto a cada afirmación y citar su fuente primaria.

### Control antes de cerrar la parte 3

Comprobar el denominador y las exclusiones de cada gráfica. Abrir los MP4 y revisar inicio, transición, último cuadro y zonas seguras. Verificar que portada, caption y cierre hagan la misma promesa. Mantener las cifras históricas en su versión. Si cambia la plantilla, registrar alta, baja, fuente y fecha, actualizar el universo externo y comparar antes y después. No presentar un nombre como operación cerrada o viable sin evidencia.

### Mensaje inicial listo para Claude Code

> Lee CLAUDE.md y HANDOVER.md y revisa las vistas de ambas partes. Reproduce auditoria.py, puestos.py y scouting.py. Comprueba si ya hay incorporaciones o salidas posteriores al Apertura 2026 y sepáralas del corte original. Retoma la parte 3 por laterales. Contrasta a Cuevas, Venegas y Gallardo con las opciones internas por banda, revisa los dos perfiles sensibles a minutos y documenta también lo que no puedas demostrar. Antes de diseñar, entrega una tabla de fuentes, evidencia de juego, riesgos, costo o dato pendiente y una conclusión de fútbol para Jaime. Conserva el estilo de catálisis y no alteres los originales.
