# Método de análisis

Cómo pasar de un CSV de jugadores a una lectura honesta. Cada paso existe porque en el
primer análisis (delanteros Liga MX, Apertura 2026) algo salió mal sin él.

## 1. Revisar los datos antes de graficar

- Cuántos jugadores quedan por posición y mínimo de minutos.
- Quién se cae por datos vacíos (p. ej. sin xG). Nómbralo en el pie: "sin X: faltan datos".
- Vacíos que en realidad son cero (p. ej. `penalty_goals` vacío = 0 penales). Trátalos como 0
  solo cuando tenga sentido; un xG vacío NO es 0.
- Equipos escritos "A / B": jugó en A y se fue a B. Se usa el último para el escudo.
  Avisa al usuario y deja `equipo_manual` para corregirlo.
- Jugadores duplicados (dos filas por traspaso).
- Nombres de equipo inconsistentes ("UNAM" vs "Pumas UNAM"): avisa si afectan.

## 2. Mínimo de minutos: decidirlo con datos, no a ojo

Calcula, para varios cortes (400, 500, 600, 700, 900…):
- cuántos jugadores quedan,
- qué % de los minutos posibles es (jornadas × 90),
- cuánto puede mover la suerte la métrica por 90. Para conteos (goles, asistencias) con
  Poisson: ruido ≈ sqrt(λ) / (minutos/90), con λ = tasa_típica × minutos/90.

Busca huecos naturales: si entre 500 y 690 minutos solo hay un jugador, cualquier corte ahí deja
a los mismos y el corte es estable. Recomendación por defecto: ~40% de los minutos posibles
(600 a la J17). Mostrar dos versiones (p. ej. 600+ "la más confiable" y 400+ "con pocos minutos")
funciona muy bien en carrusel.

## 3. No vender suerte como habilidad

Lo que se estabiliza rápido: volumen (tiros, xG, toques, entradas por 90).
Lo que NO se estabiliza en un torneo: eficiencia (goles − xG, % de conversión, % de atajadas).

Cuando un eje es "real" y el otro "esperado" (goles vs xG, asistencias vs xA, goles en contra vs
xG en contra), usa `"poisson": true` en la configuración: calcula `p_suerte`, la probabilidad de
que un jugador promedio con ese esperado se aleje tanto por pura suerte. Úsalo para:
- destacar solo lo que difícilmente es suerte (p. ej. `p_suerte <= 0.10`),
- redactar con cautela todo lo demás ("¿les durará?", "ya caerán los goles").

## 4. Grupos: reglas explícitas, no cajas a mano

Antes se dibujaban zonas a ojo y se clasificaba con cortes como 0.46 o 0.48 que solo servían
para meter o sacar a alguien. Problemas: cajas que no coincidían con la clasificación y jugadores
pegados a un grupo que quedaban fuera por milésimas.

Ahora (estilo "The Football Era"): pocos grupos chicos con historia, el resto en gris.
- Cada grupo = una regla en la configuración, con números fáciles de explicar: cuartiles
  (`qx3` = top 25%), promedio de la muestra (`prom_x`), números redondos (`y < 0.30` = menos de
  1 gol cada 3 partidos), minutos (`solido`).
- El orden importa: el jugador entra al primer grupo que cumple.
- El script avisa si la caja de un grupo cubre a alguien que no es del grupo. Eso casi siempre
  significa que el corte es arbitrario: ajusta la regla (no la caja).
- Al filtrar (p. ej. solo equipos en Liguilla) los grupos se calculan contra TODA la liga y luego
  se filtra, para que "muchas ocasiones" signifique lo mismo en todas las láminas.

## 5. ¿Clusters? Solo si el usuario los pide

Si alguien pregunta "¿esto es un cluster?": no lo es, son reglas. Se puede comprobar con k-means
(estandarizando ambos ejes) + silueta. En el primer análisis la silueta fue 0.42–0.52 para k=2..5:
los datos eran una nube continua y k-means solo separaba por volumen. Explícalo así:
"lo que los datos separan solo es el volumen; la definición no forma grupos propios".
Al nombrar clusters, si el promedio del grupo lo jalan unos pocos, di "definición mixta".

## 6. Diagonal y referencias

- Diagonal (`"diagonal": "anota lo esperado"`) solo si x e y están en las mismas unidades.
- Líneas de referencia = mediana de la muestra completa ("delantero típico", "central típico").
- Si el panel no es 1:1, la diagonal no se ve a 45°; el texto se rota con su ángulo real.
