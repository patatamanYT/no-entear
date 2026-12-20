---
name: analisis-futbol-catalisis
description: Análisis y gráficos de futbol con el estilo de catálisis. Toma un CSV de jugadores (Liga MX u otra liga), compara dos métricas en un gráfico de dispersión estilo ballity.com con escudos de los clubes, arma grupos con reglas claras al estilo "The Football Era", genera el carrusel de Instagram (portada y láminas 1080×1350) y escribe el caption. Úsala siempre que el usuario quiera analizar jugadores o equipos de futbol, comparar dos estadísticas (xG vs goles, entradas vs intercepciones, pases clave vs asistencias, etc.), hacer un scatter o gráfico para redes, un carrusel o un caption de futbol, aunque no mencione la skill ni el estilo. También cuando comparta un CSV de jugadores o pida revisar o mejorar un código de matplotlib de futbol.
---

# Análisis de futbol estilo catálisis

Esta skill replica el proceso que se armó con el usuario para su cuenta de Instagram (catálisis).
Tiene tres capas, en este orden: **un análisis honesto**, **un gráfico editorial claro** y **un texto
que entienda cualquier aficionado**. Las tres importan; un gráfico bonito con una conclusión que es
pura suerte, o con un título técnico, no sirve.

## Lo que más le importa al usuario

- **Lenguaje de aficionado, nada técnico.** Quien vea el post sabe de futbol, no de análisis.
  "Ocasiones vs Goles", no "npxG/90 vs NPG/90". Detalles y tabla de equivalencias en
  `references/lenguaje.md`; léela antes de escribir cualquier texto que se vaya a publicar.
- **Sin dobles sentidos** (español de México): "la meten", "les llega", etc. ya causaron cambios.
  Revisa cada título, píldora y caption buscando albures.
- **No encasillar por encasillar.** Grupos con reglas explicables y advertencias cuando puede ser racha.
- **Diseño estilo ballity.com** (crema, cuadrícula suave, cajas con píldora, título grande con "vs" en
  gris) **con escudos reales** de Wikipedia.

## Flujo de trabajo

### 1. Entender el pedido y revisar los datos
Pregunta solo lo indispensable: qué posición, qué dos métricas, para qué formato (post o carrusel).
Luego revisa el CSV (columnas, vacíos, equipos "A / B", duplicados) siguiendo `references/metodo.md`
paso 1, y cuéntale al usuario lo relevante en pocas líneas.

Si el usuario comparte código propio, revísalo primero: señala lo que puede engañar (cajas que no
coinciden con la clasificación, promedios simples presentados como "de la liga", textos escritos a mano
que se desactualizan) antes de rehacerlo.

### 2. Decidir el mínimo de minutos con datos
Calcula jugadores restantes, % de minutos posibles y ruido por suerte para varios cortes
(`references/metodo.md` paso 2). Recomienda uno (por defecto ~40% de los minutos posibles) y ofrece
dos versiones cuando cambie la historia (p. ej. 600+ y 400+).

### 3. Diseñar los grupos
Pocos grupos chicos con historia; el resto en gris. Cada grupo es una regla con números fáciles de
explicar (cuartiles, promedio, números redondos, minutos). Si un eje es "real" y el otro "esperado"
(goles vs xG), activa `"poisson": true` y usa `p_suerte` para no vender rachas como habilidad.
Ver `references/metodo.md` pasos 3–4. Nombres de grupo en lenguaje de aficionado.

### 4. Generar el gráfico con el script
No reescribas el gráfico desde cero: usa `scripts/grafico.py`, que ya resuelve escudos, cajas,
etiquetas que no se enciman, píldoras, formato post/Instagram y avisos útiles.

1. Copia `ejemplos/delanteros_xg_vs_goles.json` y adáptalo (posición, columnas, reglas, textos).
2. Corre desde la carpeta de trabajo (los escudos se guardan en `./escudos`):
   ```bash
   python <skill>/scripts/grafico.py config.json
   python <skill>/scripts/grafico.py config.json formato=ig lamina=2/4 min_minutos=600
   ```
   Los `clave=valor` al final sobreescriben la configuración (así se sacan varias láminas de un mismo
   archivo). Requiere pandas, numpy, matplotlib, pillow y scipy (si `poisson`).
3. **Mira la imagen** antes de entregarla y lee los AVISOS de la consola:
   - "la caja cubre a jugadores que no son del grupo" → la regla tiene un corte arbitrario; ajústala.
   - "no encontré hueco para X" → fija su etiqueta en `label_manual`
     (`"Jugador": [dx_pts, dy_pts, "left|right|center", con_linea]`). Jugadores casi en el mismo punto
     comparten etiqueta ("A · B"); fíjala con ese nombre combinado.
   - equipos "A / B" → confirma con el usuario si el escudo es el correcto (`equipo_manual`).
   - Con muchos jugadores (40+), las etiquetas grises se amontonan: muestra solo las que cuentan algo
     (`etiquetas_grises`: lista de nombres) y deja los demás solo con escudo.
   Itera hasta que no haya textos encimados, cosas fuera del panel ni etiquetas dentro de cajas ajenas.

### 5. Carrusel de Instagram (si lo pide)
- Formato vertical 4:5: `formato=ig`. Se guarda la imagen grande y una copia `_1080.png` exacta
  (1080×1350), que es la que se sube.
- Portada con `scripts/portada.py` (título, pregunta, escudos de los equipos, "Desliza →" con píldoras
  de lo que viene). Sin explicaciones técnicas en la portada: la explicación de xG va en el pie de las
  láminas.
- Numera las láminas (`lamina=2/4`) y mantenlas consistentes con las píldoras de la portada.
- Láminas filtradas (p. ej. equipos en Liguilla): `filtro_equipos`. Los grupos se siguen calculando con
  toda la liga. Si necesitas datos externos (clasificados, cruces), búscalos y cita la fuente.

### 6. Caption
Sigue `references/caption.md`: no repetir lo que ya está en las imágenes, gancho en ~125 caracteres,
palabras clave escritas, máximo 5 hashtags en el caption, pregunta + invitación a guardar o compartir.
Verifica con los datos cada número que pongas.

### 7. Entregar
Manda las imágenes (en orden, las `_1080.png` para Instagram) y la configuración/script usados para
que el usuario pueda regenerarlas en Colab. Explica en pocas líneas qué cambió y qué decidió el script
(grupos, quién quedó fuera y por qué). Si algo quedó a criterio (umbral, escudo de un jugador con dos
equipos), dilo.

## Configuración de `grafico.py` (resumen)

| Campo | Qué es |
|---|---|
| `csv`, `salida` | Archivo de datos y nombre de salida (`{min}`, `{formato}` se reemplazan) |
| `posiciones`, `min_minutos`, `min_solido` | Filtro de posición, mínimo de minutos y minutos para considerar la muestra "sólida" |
| `x`, `y` | `col`, `sumar`/`restar` (listas de columnas), `por90` (true/false), `eje` ("CORTO \| detalle") |
| `diagonal` | Texto de la diagonal y = x, o `null` si los ejes no son comparables |
| `poisson` | `true` si y es el conteo real y x su esperado (habilita `p_suerte`) |
| `grupos` | Lista de `{clave, color, label, regla}`; colores: morado, ambar, naranja, verde, azul, gris, rosa, cafe |
| `texto` | `encabezado`, `titulo` (lista, "vs" sale gris), `pildora`, `sub1`, `sub2`, `referencia`, `pie` (2 líneas). Admiten `{n}`, `{min}`, `{n_equipos}` |
| `formato`, `lamina`, `marca` | `post` o `ig`, número de lámina, marca |
| `etiquetas_grises` | `true` (todas), `false` (ninguna) o lista de nombres; útil con muchos jugadores (40+) |
| `filtro_equipos`, `equipo_manual`, `label_manual`, `wiki_articulos` | Filtro de equipos, corrección de escudos, etiquetas fijas, artículos de Wikipedia para equipos fuera de la Liga MX |

Variables para `regla`: `x`, `y`, `d` (= y − x), `minutos`, `solido`, `qx1 qx2 qx3`, `qy1 qy2 qy3`,
`prom_x`, `prom_y`, `p_suerte`. Operadores: `&`, `|`, `~`, comparaciones.

## Notas técnicas
- Los escudos vienen del infobox de cada club en en.wikipedia.org (`scripts/comun.py`). Para otra liga,
  agrega sus equipos en `wiki_articulos`. Wikipedia limita con 429: el script reintenta y descarga una
  vez por equipo.
- Fuentes: Inter + JetBrains Mono (en Colab se instalan solas); si no, DejaVu.
- Si el usuario prefiere modo oscuro u otra estética, adapta colores en `comun.py`, pero conserva la
  lógica de grupos, etiquetas y lenguaje.
