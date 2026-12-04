# Video · Explicación del código (Equipo 6 · Nexxus Consulting)

Archivo: `app_olympic.py` (el notebook lo escribe como `app.py` en la celda 6).
Cada quien: **máximo 3 min**, pantalla compartida con **el código y el tablero en el navegador**, sin leer.

Estructura sugerida por persona (≈3 min):
- 0:00–0:20 · Qué parte me tocó y dónde está en el código (líneas).
- 0:20–2:30 · Recorrer el código y mostrar en el navegador qué produce. Decir **qué hace, por qué se usó y qué aporta**.
- 2:30–3:00 · Cómo se conecta con la siguiente parte.

> Ajusten quién hace qué según lo que realmente desarrolló cada uno. Lo importante es que las 5 partes sean distintas y que entre todas cubran a–h.

---

## 1 · Librerías, carga de datos, estructura y navegación · (a, b)
**Código**
- Líneas 14–30: imports y `st.set_page_config(layout="wide")`.
- Líneas 172–188: `cargar_datos()` con `@st.cache_data`.
- Líneas 958–995: valida que exista el CSV, encabezado y llamada al modelo con `st.spinner`.
- Líneas 1018–1050: barra lateral con filtros.

**Puntos a explicar**
- streamlit (app y estado), pandas/numpy (datos), plotly (gráficas interactivas), scikit-learn (modelo), base64/html (logos y textos seguros).
- `read_csv` → columnas en español, índice de tiempo `t` (0–23), `meses_inv = días de cobertura / 30.4`, `valor_inv = stock × precio`.
- `@st.cache_data`: el CSV se lee una sola vez y no se recarga en cada clic.
- Si falta el archivo, `st.error` + `st.stop()`.

- Navegación: `st.tabs` (línea 1744), `@st.fragment` (líneas 1443–1530: solo se recalcula la escena que cambió) y modo presentación (`PRES`, `pres_ir`, líneas 811–958: cada paso guarda pestaña, sección, filtros y escenario).

**En el navegador:** abrir la app, encabezado, filtros de la barra lateral, las 5 pestañas y avanzar 2 pasos del modo presentación.

## 2 · Modelo de Machine Learning · (g)
**Código**
- Líneas 201–234: `entrenar_y_pronosticar()` con `@st.cache_resource`.
- Líneas 190–199: `exactitud_modelo()`.

**Puntos a explicar**
- **Objetivo:** promedio de cobertura de los próximos 3 meses (`shift(-1,-2,-3)`), cortado en 4 niveles por cuartiles (Bajo, Medio, Alto, Crítico).
- **Entradas:** `units_expected`, `percentage`, `static_price`, `mes`, más `region` y `subcategory` → `get_dummies` (one-hot).
- `train_test_split` 70/30 estratificado y `random_state` fijo.
- `Pipeline(StandardScaler, MLPClassifier(64), early_stopping)`.
- `predict_proba` → probabilidad de cada nivel; `nivel_pred = argmax`.
- **Del pronóstico a la acción:**
  - Demanda en terciles.
  - `np.select` con las reglas de negocio: reducir, transferir, reabastecer o mantener.
  - `meses_fut` = Σ probabilidad × cobertura típica del nivel.
- `@st.cache_resource`: se entrena una vez por sesión.

**En el navegador:** pestaña **Explorar**: un producto–región con su nivel, la barra de probabilidades y la acción.

## 3 · Layout, diseño y visualizaciones del Diagnóstico · (c, d, e)
**Código**
- Líneas 36–53: paleta (`NAVY`, `COL_NIVEL`, `COL_ACCION`) y metas (`LIMITE_SANO`, `META_SANO`).
- Líneas 78–170: CSS global.
- Líneas 290–370: componentes `encabezado_seccion`, `tarjeta`, `tabla`, `grid`, `kpi_html`.
- Líneas 2223–2395: pestaña Diagnóstico con `st.columns` y `st.container(border=True)`.
- Líneas 1163–1204: `barco_svg`.
- Líneas 1349–1380: `tendencia_svg`.

**Puntos a explicar**
- Por qué un color por nivel (semáforo) y un color por acción, siempre los mismos en todo el tablero.
- Títulos tipo tablero y tarjetas con borde.
- `layout="wide"` y columnas con proporciones (ej. `[1.55, 1]`).
- Visuales en SVG/HTML (barco, tendencia) para control total del diseño; Plotly donde se necesita interacción.
- Ejes, leyendas y tooltips.

**En el navegador:** Diagnóstico: KPIs, tendencia 2025 vs 2024, barco por región y "¿Qué categoría está más atorada?".

## 4 · Olympic y simulador de escenarios · (h)
**Código**
- Líneas 395–440: `simular()`.
- Líneas 607–619: `pct_sano` y `pct_sano_futuro`.
- Bloque Olympic (≈ líneas 1930–1985): banda Anticipa → Recomienda → Simula y tarjetas de acción.
- Simulador (≈ líneas 2040–2150): `st.checkbox`, `st.slider`, botón "Aplicar plan Olympic" (`_plan_olympic`, línea 2048) y medidor de inventario sano.

**Puntos a explicar**
- **Reducir compras:** baja la cobertura.
- **Transferir:** busca la misma pieza en regiones con nivel Bajo y solo envía lo que cabe sin pasar de 6 meses; lo que no cabe se reporta "sin destino".
- **Reabastecer:** sube la cobertura al límite Bajo/Medio.
- **North Star:** % del valor del inventario con ≤ 6 meses de cobertura contra la meta de 50%.

**En el navegador:**
1. Mostrar Olympic.
2. Clic en "Aplicar plan Olympic" y ver cómo sube el medidor.
3. Mover los sliders de reducir y transferir.
4. Clic en "Quitar acciones".

## 5 · Matriz de pronóstico a 3 meses (Jaime) · (d, f)
**Código**
- Líneas 1873–1925: bloque de la matriz en Plan de acción.
- Líneas 450–542: `mapa_cuadrante()`.
- Líneas 543–606: `ranking_movimiento()`.
- Líneas 675–714: `grafica_movimiento`, `puntos_agrupados` y `agregar_detalle`.
- Líneas 761–780: `filtrar_por_clic()`.

**Guion de 3 min (puntos, no para leer)**
| Tiempo | En el código | En el navegador | Qué decir |
|---|---|---|---|
| 0:00–0:20 | Línea 1877 (`segmented_control` "Ver por") | Plan de acción → la matriz | "La matriz es el centro del pronóstico: dónde está cada región hoy y a dónde va en 3 meses si no hacemos nada." |
| 0:20–1:00 | `puntos_agrupados` (685) | Vista Región | Agrupa el pronóstico del modelo por región o subcategoría. La cobertura se **pondera por el valor del inventario**, para que pese más lo que más dinero tiene. `c0` = hoy (`meses_inv`), `c1` = en 3 meses (`meses_fut`, que sale de las probabilidades de la red). |
| 1:00–1:40 | `mapa_cuadrante` (450) | Pasar el mouse por los puntos | Eje X = cobertura en meses; eje Y = demanda esperada en escala logarítmica. Los cortes dividen 4 cuadrantes (alta rotación, exceso con salida, equilibrado, estancado). Círculo hueco = hoy, círculo de color = en 3 meses, con el color del nivel. El tooltip sale de `agregar_detalle`. |
| 1:40–2:10 | `grafica_movimiento` (675) y `ranking_movimiento` (543) | Cambiar a Subcategoría | Con más de 8 puntos el cuadrante se amontona, así que cambia a una fila por elemento sobre franjas de nivel (Bajo → Crítico). Decidimos esto por legibilidad. |
| 2:10–2:45 | `on_select` (línea 1918) y `filtrar_por_clic` (761) | Clic en una subcategoría (ej. Botas) | El clic regresa `customdata`; el callback escribe la categoría y la subcategoría en `st.session_state`, Streamlit vuelve a correr el script y **todo el tablero se filtra**. La matriz baja sola a Producto–región. |
| 2:45–3:00 | Rama `vista_a == "P107"` (1885) | Ver por → P107 | El mismo producto en cada región con su nivel y su acción: el modelo convertido en decisión. Pasa a Olympic. |

---

### Recomendaciones para grabar
- Pantalla dividida: código (Colab o VS Code) a la izquierda y navegador a la derecha. Haz zoom al código (Ctrl +) para que se lean las líneas.
- No leer: lleven solo estos puntos como guía.
- No agregar comentarios largos al código para el video; la rúbrica no lo acepta.
- Graben por separado y suban los 5 archivos a la misma carpeta de Drive con el nombre `Equipo6_Codigo_<parte>_<nombre>.mp4`.
