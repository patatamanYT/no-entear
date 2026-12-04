# Video · Explicación del código (Equipo 6 · Nexxus Consulting)

Archivo: `app_olympic.py` (el notebook lo escribe como `app.py` en la celda 6).
Cada quien: **máximo 3 min**, pantalla compartida con **el código y el tablero en el navegador**, sin leer.

Estructura sugerida por persona (≈3 min):
- 0:00–0:20 · Qué parte me tocó y dónde está en el código (líneas).
- 0:20–2:30 · Recorrer el código y mostrar en el navegador qué produce. Decir **qué hace, por qué se usó y qué aporta**.
- 2:30–3:00 · Cómo se conecta con la siguiente parte.

> Ajusten quién hace qué según lo que realmente desarrolló cada uno. Lo importante es que las 5 partes sean distintas y que entre todas cubran a–h.

---

## 1 · Librerías, carga de datos y estructura general · (a, b)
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

**En el navegador:** abrir la app, encabezado, filtros de la barra lateral y las 5 pestañas (`st.tabs`, línea 1744).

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

## 5 · Interacción: filtros, clics en gráficas y modo presentación · (f)
**Código**
- Líneas 761–780: `filtrar_por_clic()`.
- Líneas ≈1873–1925: matriz con `segmented_control` "Ver por" (Región, Subcategoría, Producto–región, P107) y `st.plotly_chart(on_select=..., selection_mode="points")`.
- Línea 801: `PERSISTIR` (estado de widgets en `st.session_state`).
- Líneas 1443–1530: `@st.fragment` (solo se recalcula la escena que cambió).
- Líneas 811–958: modo presentación (`PRES`, `pres_ir`, `barra_presentacion`, `bajar_a_ancla`).

**Puntos a explicar**
- Cómo un clic en un punto de la gráfica lee `customdata` y escribe los filtros en `session_state`; Streamlit vuelve a correr el script y **todas las gráficas se actualizan con el filtro nuevo**.
- Por qué callbacks (`on_click`, `on_select`): cambian el estado antes de que se dibujen los widgets.
- Modo presentación: cada paso guarda pestaña, sección, filtros y escenario del simulador.

**En el navegador:**
1. Clic en una subcategoría de la matriz y ver cómo se filtra todo el tablero.
2. Cambiar "Ver por" a P107.
3. Iniciar la presentación y avanzar 2–3 pasos.

---

### Recomendaciones para grabar
- Pantalla dividida: código (Colab o VS Code) a la izquierda y navegador a la derecha. Haz zoom al código (Ctrl +) para que se lean las líneas.
- No leer: lleven solo estos puntos como guía.
- No agregar comentarios largos al código para el video; la rúbrica no lo acepta.
- Graben por separado y suban los 5 archivos a la misma carpeta de Drive con el nombre `Equipo6_Codigo_<parte>_<nombre>.mp4`.
