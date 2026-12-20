# Revisión de diseño · Carrusel "Tiago Nunes" de catálisis

Para quien revise (Codex en Astra u otra IA): este archivo explica qué es el carrusel, cómo está hecho y qué
queremos que revises **en diseño**. Los datos ya están verificados: **no cambies números ni conclusiones**. Si
algo de los datos te parece raro, anótalo aparte, pero no lo modifiques. El contexto completo del análisis está en
`HANDOVER.md`.

---

## 1. Qué es

- **Cuenta:** catálisis, Instagram de futbol explicado con datos. Público: aficionados de Liga MX, no analistas.
- **Tema:** Tiago Nunes, posible nuevo técnico de Tigres (reportado por César Luis Merlo; no es oficial).
- **Objetivo:** que la gente lo conozca: quién es, cómo juegan sus equipos, cómo encajaría en Tigres y qué esperar.
- **Formato:** carrusel de 15 piezas en 1080×1350 (12 imágenes y 3 videos), más dos historias en 1080×1920.
- **Lo que pide el dueño de la cuenta:** que sea sencillo para cualquier público, que se lea bien en el celular,
  con jerarquía visual clara y consistente, y que se vea "top" para impulsar la cuenta.

## 2. Orden del carrusel (archivos finales en `carrusel/`)

| # | Pieza | Archivo final | Script que la genera |
|---|---|---|---|
| 1 | Portada | `l1_portada_1080.png` | `carrusel/portada_foto.py` |
| 2 | Lo mejor de su carrera | `l2_destacado_1080.png` | `carrusel/lamina_destacado.py` |
| 3 | Su primer título grande (video) | `l3_video_sudamericana.mp4` | `carrusel/laminas_video.py` |
| 4 | El 3-0 a Palmeiras (video) | `l4_video_palmeiras.mp4` | `carrusel/laminas_video.py` |
| 5 | Tiago Nunes, club por club | `l5_carrera_1080.png` | `lamina_quien_es.py` (se copia a `carrusel/`) |
| 6 | Con tiempo, le va bien | `l6_tiempo_1080.png` | `carrusel/laminas_nunes.py` |
| 7 | ¿Mejora a sus equipos? | `l7_mejora_1080.png` | `carrusel/laminas_nunes.py` |
| 8 | Su dibujo, y cómo cambió | `l8_dibujo_1080.png` | `carrusel/laminas_juego.py` |
| 9 | Sus goles vienen de arriba | `l9_goles_1080.png` | `carrusel/laminas_juego.py` |
| 10 | Sus equipos tienen el balón | `l10_balon_1080.png` | `carrusel/laminas_nunes.py` |
| 11 | ¿Ataca o defiende? | `l11_ataque_defensa_1080.png` | `carrusel/laminas_nunes.py` |
| 12 | ¿Presiona arriba? | `l12_presion_1080.png` | `carrusel/laminas_nunes.py` |
| 13 | ¿Qué esperar en Tigres? | `l13_que_esperar_1080.png` | `carrusel/laminas_nunes.py` |
| 14 | Puede funcionar, si le dan tiempo | `l14_conclusion_1080.png` | `carrusel/lamina_conclusion.py` |
| 15 | ¿Le alcanzará un año? (video) | `l15_cierre.mp4` | `carrusel/laminas_video.py` (3er argumento) |
| — | Historia (imagen) | `historia_nunes_1080.png` | `carrusel/historia.py` |
| — | Historia (video) | `historia_nunes_video.mp4` | `carrusel/historia_video.py` |
| — | Caption | `caption.txt` | a mano |

`l15_cierre_1080.png` es la versión fija del cierre, de respaldo. Los `*_cuadro.png` son un cuadro de cada video,
para revisarlos como imagen.

## 3. Cómo volver a generar todo

Desde la carpeta `catalisis_nunes/`, con Python 3, `pandas`, `numpy`, `matplotlib`, `pillow` y `ffmpeg`.
Fuentes: **Inter** y **JetBrains Mono** instaladas en el sistema (si no están, cae a DejaVu y se ve distinto).

```bash
python carrusel/portada_foto.py fotos/nunes_tigres_montaje2.png "Imagen: fotomontaje" carrusel/l1_portada.png montaje
python carrusel/lamina_destacado.py
python lamina_quien_es.py && cp lamina2_quien_es_nunes.png carrusel/l5_carrera.png && cp lamina2_quien_es_nunes_1080.png carrusel/l5_carrera_1080.png
python carrusel/laminas_nunes.py          # 6, 7, 10, 11, 12, 13
python carrusel/laminas_juego.py          # 8, 9
python carrusel/lamina_conclusion.py      # 14 y cierre fijo
python carrusel/laminas_video.py videos/athletico_sudamericana_2018.mp4 videos/ldu_palmeiras_ida_2025.mp4 videos/nunes_banca_ldu.mp4
python carrusel/historia.py
python carrusel/historia_video.py videos/nunes_banca_ldu.mp4
```

Cada lámina se dibuja a 2160×2700 y se guarda también en `_1080.png` (1080×1350) para Instagram.

## 4. Sistema de diseño (no romperlo sin razón)

Todo vive en `carrusel/estilo.py` (clase `Lamina`) y en `carrusel/comun.py` (paleta y escudos; es copia del
`scripts/comun.py` de la skill, que viene completa en `skill_catalisis/`).

- **Fondo crema** `#f4f1ec`, tinta `#16151a`, gris de apoyo `#6a655d`, gris tenue `#9a958c`.
- **Colores de datos:** verde `#1f9d55` (bien / etapas largas), naranja `#e0603c` (mal / etapas cortas),
  azul `#2f6fd0` (Nunes / neutral), morado `#7c4ddb`, ámbar `#d99a1e` (poco contraste sobre crema: evitarlo en
  texto). Se revisaron con un validador de daltonismo; verde-naranja queda al límite, por eso siempre van con
  número o etiqueta.
- **Jerarquía (igual en todas):** encabezado `catálisis | SECCIÓN` + `n/15` → título grande negro (2 líneas) →
  subtítulo (línea negra + línea gris) → encabezados de sección en negrita → texto de apoyo gris → etiquetas y
  fuentes en mono chico → caja de conclusión (`s.remate`) al final → pie con fuentes.
- **Legibilidad:** `ESCALA = 1.2` agranda todo el texto chico y los escudos; ningún texto baja de 11 pt
  (`Lamina.texto`). `Lamina.guardar` corre `revisar()`, que avisa si un texto se sale o se encima con otro.
- **Valores en tinta, no en el color de la serie;** el color solo dice de quién es cada cosa.
- **Videos:** marco grueso de color con esquinas redondeadas, sombra suave y etiqueta "▶ VIDEO · …". Sin audio
  (derechos). Los clips son de cuentas de TikTok; el crédito va en el pie.
- **Historias:** dejan libre ~12% de arriba y ~14% de abajo (zonas que tapa Instagram).

## 5. Lo que ya se probó y no gustó (para no repetirlo)

- Láminas con mucho espacio vacío o "muy vacías" (la 6 empezó como dispersión y no funcionó).
- Cajas de colores con muchos números del mismo tamaño (la conclusión en tres cajas se veía pesada).
- Texto chico que no se lee en el celular.
- Ordinales tipo `2.º` en números gigantes: la `º` se ve suelta.
- Títulos en dos colores (ahora todos los títulos son negros).

Lo que sí gustó: "¿Mejora a sus equipos?" (7), las tarjetas con número grande (13), el cierre con acciones (15),
los videos con marco.

## 6. Qué queremos que revises (solo diseño)

1. **Consistencia:** márgenes, alturas de título y subtítulo, posición de la caja de conclusión y del pie entre las
   15 piezas. ¿Alguna se siente de otra "familia"?
2. **Legibilidad en celular** (verlas a ~390 px de ancho): ¿qué texto sigue chico? Sobre todo 5, 9, 11 y 12.
3. **Espacio:** huecos grandes o zonas apretadas. Ej.: la 2 está muy llena; la 14 tiene aire abajo.
4. **Una idea por lámina:** ¿se entiende el mensaje en 3 segundos? ¿Sobra algún elemento?
5. **Gráficas:** ¿hay una forma más clara para alguna? (5 línea de tiempo, 8 canchitas, 12 puntos por liga).
6. **Videos (3, 4, 15):** ¿marco, etiqueta y tamaño funcionan? ¿El texto junto al video se lee?
7. **Portada e historias:** ¿enganchan? ¿El título y los números se leen de un vistazo?
8. **Ritmo del carrusel:** ¿el orden fluye? ¿Hay láminas que se repiten o que se podrían juntar?

**Cómo entregar la revisión:** una lista por lámina con (a) el problema, (b) la propuesta concreta y (c) si es
fácil o difícil de cambiar. Si cambias código, respeta `estilo.py` y vuelve a correr el script para comprobar que
`revisar()` no da avisos.

## 7. Reglas que no se pueden romper

- Lenguaje de aficionado, sin tecnicismos; **sin dobles sentidos ni albures** (ej.: nada de "le metió").
- No inventar datos ni cambiar los existentes. No presentar el fotomontaje como foto real (lleva la etiqueta).
- No poner como oficial el fichaje: es "según César Luis Merlo".

## 8. Carpetas del paquete

- `carrusel/` — piezas finales, scripts y `estilo.py` / `comun.py`. `extra_tigres/` y `alternativas/` son
  versiones descartadas (solo referencia).
- `datos/` — CSV de FotMob/Sofascore y notas de procedencia. `analisis/` — scripts de los números.
- `escudos/`, `fotos/`, `videos/` — recursos. `skill_catalisis/` — la skill de catálisis (guía de estilo y
  lenguaje en `SKILL.md` y `references/`).
- `HANDOVER.md` — contexto completo del análisis y de dónde sale cada número.
