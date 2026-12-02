"""
OLYMPIC · Una nueva forma de navegar — DanuStore (versión con presentación completa dentro del tablero)
Elaborado por Nexxus Consulting · Equipo 6 · TI3002C

Datos : data_DanuStore_Equipo6_Mensual.csv (en la misma carpeta que app.py)
Logo  : logo_danu.png (opcional, en la misma carpeta)
Modelo: Red neuronal MLP de la Etapa 5.1
        StandardScaler + MLP(64), alpha=0.001, learning_rate_init=0.001,
        partición 70/30 estratificada, random_state=42.
        Objetivo: nivel de sobrestock del trimestre siguiente (t+1…t+3) en 4 niveles por cuartiles.

Ejecutar:  streamlit run app.py
"""
import base64
import html
import urllib.parse
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
import streamlit.components.v1 as componentes
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

st.set_page_config(page_title="Movimiento de Inventario - DanuStore", layout="wide")

CARPETA = Path(__file__).parent
ARCHIVO = CARPETA / "data_DanuStore_Equipo6_Mensual.csv"
LOGO_DANU = CARPETA / "logo_danu.png"
RANDOM_STATE = 42

# ──────────────────────────────────────────────────────────────────────────────
# Paleta y catálogos
# ──────────────────────────────────────────────────────────────────────────────
NAVY, GRIS, TINTA = "#1F3A5F", "#5B6673", "#1D2733"
NIVELES = ["Bajo", "Medio", "Alto", "Crítico"]
COL_NIVEL = ["#2E9E5B", "#E3B23C", "#E07A2E", "#C0392B"]
PILL = [("#DFF2E7", "#1E6B41"), ("#FDF1D6", "#7A5A00"), ("#FCE6D6", "#9A4A12"), ("#FBE3E0", "#A32D21")]
ACCIONES = ["Reducir compras", "Transferir", "Reabastecer", "Mantener"]
COL_ACCION = ["#B03A2E", "#D9822B", "#2E9E5B", "#8A96A3"]
NIVELES_ACCION = [[2, 3], [3], [0], [0, 1]]
QUE_HACER = ["Pausar o reducir el próximo pedido y activar promociones.",
             "Mover inventario a regiones de mayor rotación antes de comprar.",
             "Asegurar el próximo pedido para evitar faltantes.",
             "Conservar el nivel de compra actual y monitorear."]
DEMANDA = ["Baja", "Media", "Alta"]
LIMITE_SANO = 6.0      # meses: inventario que se vende en este tiempo o menos se considera "sano" (North Star)
META_SANO = 50.0       # % del valor del inventario que debería estar sano

MESES_EN = ["January", "February", "March", "April", "May", "June", "July",
            "August", "September", "October", "November", "December"]
MESES = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]
REGION_ES = {"Zona Metropolitana de Guadalajara": "ZM Guadalajara", "Zona Metropolitana de Monterrey": "ZM Monterrey"}
CATEGORIA_ES = {"Accessories": "Accesorios", "Casual Wear": "Ropa casual", "Fitness Wear": "Ropa fitness", "Footwear": "Calzado"}
ORDEN_CATEGORIA = ["Calzado", "Accesorios", "Ropa casual", "Ropa fitness"]
SUBCAT_ES = {"Bags": "Bolsas", "Belts": "Cinturones", "Boots": "Botas", "Bottoms": "Bottoms", "Dresses": "Vestidos",
             "Hats": "Sombreros", "Jewelry": "Joyería", "Outerwear": "Chamarras", "Pants": "Pantalones",
             "Sandals": "Sandalias", "Shirts": "Camisas", "Sneakers": "Tenis", "Tops": "Tops"}

ICONOS = {
    "check": '<path d="M9 11l3 3 8-8"/><path d="M20 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>',
    "alert": '<path d="M12 3.5l9 16H3z"/><path d="M12 10v4"/><path d="M12 17.2v.3"/>',
    "layers": '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
    "trend": '<path d="M3 17l6-6 4 4 8-8"/><path d="M15 7h6v6"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "sliders": '<path d="M4 6h10M18 6h2M4 12h4M12 12h8M4 18h12M20 18h0"/><circle cx="16" cy="6" r="2"/><circle cx="10" cy="12" r="2"/><circle cx="18" cy="18" r="2"/>',
    "star": '<path d="M12 3l2.7 5.6 6.2.9-4.5 4.3 1.1 6.1L12 17l-5.5 2.9 1.1-6.1L3.1 9.5l6.2-.9z"/>',
    "compass": '<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>',
    "box": '<path d="M21 8l-9-5-9 5v8l9 5 9-5z"/><path d="M3 8l9 5 9-5"/><path d="M12 13v8"/>',
}

# ──────────────────────────────────────────────────────────────────────────────
# Estilo global (CSS)
# ──────────────────────────────────────────────────────────────────────────────
st.markdown(f"""
<style>
  [data-testid="stAppViewContainer"], [data-testid="stHeader"] {{ background: #F4F6F9; }}
  .block-container {{ padding-top: 2.8rem; padding-bottom: 5rem; padding-left: 2.2rem; padding-right: 2.2rem; max-width: 100%; }}
  section[data-testid="stSidebar"] {{ background: #FFFFFF; border-right: 1px solid #E3E7ED; }}
  section[data-testid="stSidebar"] .block-container, section[data-testid="stSidebar"] [data-testid="stSidebarContent"] {{ padding-top: 1rem; }}
  div[data-testid="stExpander"] details {{ background: #FFFFFF; border: 1px solid #E3E7ED; border-radius: 12px; }}
  div[data-testid="stExpander"] summary p {{ font-size: 13px; font-weight: 600; color: {GRIS}; }}
  html, body, [class*="css"] {{ font-family: 'Segoe UI', Inter, system-ui, sans-serif; }}
  div[data-testid="stTabs"] button p {{ font-size: 15px; font-weight: 600; }}
  label p {{ font-size: 12px !important; font-weight: 600 !important; color: {GRIS} !important; }}
  div[data-testid="stVerticalBlockBorderWrapper"] {{ background: #FFFFFF; }}
  .stPlotlyChart {{ background: #FFFFFF; border: 1px solid #E3E7ED; border-radius: 12px; padding: 8px 6px 0; }}

  /* ── Historia (presentación) ── */
  .hx {{ display:flex; flex-direction:column; justify-content:center; gap:30px; box-sizing:border-box; margin:0 0 26px; padding:64px 72px;
        background:#FFFFFF; border:1px solid #E3E7ED; border-radius:22px; font-family:'Segoe UI',Inter,sans-serif; color:{TINTA}; position:relative; }}
  .hx-dark {{ background:linear-gradient(160deg,#0B1A2E 0%,{NAVY} 100%); border:none; color:#FFFFFF; }}
  .hx-et {{ font-size:12px; font-weight:700; letter-spacing:.2em; text-transform:uppercase; color:#8A96A3; }}
  .hx-dark .hx-et {{ color:#A9C4E4; }}
  .hx-h {{ margin:0; padding:0; font-size:40px; font-weight:700; line-height:1.15; color:{NAVY}; max-width:980px; letter-spacing:-.01em; }}
  .hx-dark .hx-h {{ color:#FFFFFF; }}
  .hx-p {{ margin:0; font-size:19px; line-height:1.55; color:{GRIS}; max-width:760px; }}
  .hx-dark .hx-p {{ color:#C9D6E6; }}
  .hx-fila {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(230px,1fr)); gap:40px; align-items:start; }}
  .hx-dato {{ display:flex; flex-direction:column; gap:8px; max-width:380px; }}
  .hx-num {{ font-weight:800; line-height:1; font-variant-numeric:tabular-nums; letter-spacing:-.02em; white-space:nowrap; }}
  .hx-sub {{ font-size:14px; line-height:1.45; color:{GRIS}; }}
  .hx-frase {{ margin:0; font-size:24px; line-height:1.4; color:{TINTA}; padding-top:22px; border-top:1px solid #E3E7ED; max-width:980px; }}
  .hx-frase b {{ color:{NAVY}; }}
  .hx-card {{ display:flex; flex-direction:column; gap:12px; padding:22px 24px; border:1px solid #E3E7ED; border-radius:14px; background:#FFFFFF; box-sizing:border-box; }}
  .hx-card-t {{ font-size:16px; font-weight:700; color:{TINTA}; }}
  .hx-barra {{ display:grid; grid-template-columns:170px 1fr 70px; gap:14px; align-items:center; font-size:14px; color:{GRIS}; }}
  .hx-barra div {{ height:16px; border-radius:8px; background:#EEF1F4; }}
  .hx-barra i {{ display:block; height:16px; border-radius:8px; }}
  .hx-barra b {{ text-align:right; font-size:18px; color:{TINTA}; }}
  .hx-chip {{ padding:10px 16px; border-radius:22px; background:#EEF3F9; color:{NAVY}; font-size:15px; font-weight:600; }}
  .hx-nota {{ margin-top:10px; padding:12px 14px; border-left:4px solid {NAVY}; background:#F4F6F9; border-radius:8px; font-size:14px; line-height:1.5; color:#3D4752; }}
  .hx-baja {{ position:absolute; bottom:28px; left:72px; font-size:13px; letter-spacing:.12em; color:#A9C4E4; }}
  .hx-aviso {{ font-family:'Segoe UI',Inter,sans-serif; font-size:12px; color:#8A96A3; text-align:right; margin:4px 0 10px; }}
  [class*="st-key-hx_"] {{ background:#FFFFFF; border:1px solid #E3E7ED; border-radius:22px; padding:56px 64px 40px; margin-bottom:26px; gap:22px; min-height:84vh; }}
  [class*="st-key-ancla_"] {{ scroll-margin-top:96px; height:0 !important; min-height:0 !important; max-height:0 !important; flex:0 0 0 !important; overflow:hidden; margin:0 0 -1rem 0 !important; padding:0 !important; }}
  a.hx-liga, a.hx-liga:visited {{ font-family:'Segoe UI',Inter,sans-serif; font-size:12px; font-weight:600; color:#3B74B8 !important; text-decoration:none; white-space:nowrap; }}
  a.hx-liga:hover {{ text-decoration:underline; }}
  a.hx-liga-claro, a.hx-liga-claro:visited {{ color:#A9C4E4 !important; font-size:14px; }}
  .hx-puente {{ display:flex; flex-direction:column; gap:10px; padding:16px 20px; border-radius:12px; background:#F4F6F9; font-family:'Segoe UI',Inter,sans-serif; font-size:13px; color:#8A96A3; }}

  /* Modo presentación: barra fija abajo al centro */
  .st-key-presbar {{ position:fixed; bottom:10px; right:12px; z-index:1001; width:auto !important; gap:2px !important;
                    background:rgba(255,255,255,.55); border:1px solid rgba(0,0,0,.06); border-radius:999px; padding:2px 6px;
                    opacity:.35; transition:opacity .2s; }}
  .st-key-presbar:hover {{ opacity:1; }}
  .st-key-presbar button {{ min-height:0 !important; height:22px !important; padding:0 6px !important; border:none !important;
                           background:transparent !important; box-shadow:none !important; }}
  .st-key-presbar button p {{ font-size:11px !important; font-weight:600 !important; color:#6B7785 !important; }}
  .st-key-pres_iniciar button, .st-key-pres_iniciar_lat button {{ background:{NAVY} !important; border-color:{NAVY} !important; }}
  .st-key-pres_iniciar button p, .st-key-pres_iniciar_lat button p {{ color:#FFFFFF !important; font-weight:800 !important; font-size:15px !important; }}

  /* Navegación de la presentación */
  .st-key-navbar {{ position:fixed; bottom:14px; right:18px; z-index:1000; width:auto !important;
                   background:#FFFFFF; border:1px solid #D5DCE4; border-radius:14px; box-shadow:0 10px 30px rgba(20,32,46,.18); padding:8px 10px; }}
  .st-key-navbar button p {{ font-size:13px !important; font-weight:700 !important; }}
  [class*="st-key-hxnav_"] {{ margin:-6px 0 22px; }}
  [class*="st-key-hxnav_"] button {{ border-radius:999px !important; }}
  [class*="st-key-hxnav_"] button p {{ font-size:14px !important; font-weight:700 !important; }}
  [class*="st-key-hx_"] [class*="st-key-hxnav_"] {{ margin:6px 0 0; }}
  /* Barco: un área por región con tooltip al pasar el mouse */
  .bz-wrap {{ position:relative; }}
  .bz {{ position:absolute; cursor:help; border-radius:6px; }}
  .bz:hover {{ background:rgba(255,255,255,.14); outline:2px solid rgba(31,58,95,.35); }}
  .bz .bz-tip {{ display:none; position:absolute; top:8px; left:50%; transform:translateX(-50%); z-index:60; min-width:270px; background:#FFFFFF;
                border:1px solid #D5DCE4; border-radius:10px; box-shadow:0 10px 28px rgba(20,32,46,.18); padding:10px 12px;
                font:12px 'Segoe UI',Inter,sans-serif; color:{TINTA}; white-space:nowrap; text-align:left; }}
  .bz.bz-ini .bz-tip {{ left:0; transform:none; }}
  .bz.bz-fin .bz-tip {{ left:auto; right:0; transform:none; }}
  .bz:hover .bz-tip {{ display:block; }}
  .bz-tip table {{ border-collapse:collapse; margin-top:6px; }}
  .bz-tip td, .bz-tip th {{ padding:3px 8px; text-align:right; font-variant-numeric:tabular-nums; }}
  .bz-tip th {{ font-size:10.5px; color:#8A96A3; font-weight:600; text-transform:uppercase; letter-spacing:.04em; }}
  .bz-tip td:first-child, .bz-tip th:first-child {{ text-align:left; color:{GRIS}; padding-left:0; }}
  /* Simulador compacto (bloque C): todo visible a la vez */
  .st-key-simbox [class*="st-key-simcard_"] {{ padding:10px 12px !important; gap:4px !important; }}
  .st-key-simbox [class*="st-key-simcard_"] [data-testid="stCheckbox"] label p {{ font-size:16px !important; }}

  /* Simulador: nombre de cada acción como título de tarjeta */
  [class*="st-key-simcard_"] [data-testid="stCheckbox"] label p {{ font-size: 19px !important; font-weight: 800 !important; color: {NAVY} !important; }}
  [class*="st-key-simcard_"] [data-testid="stCheckbox"] label {{ align-items: center; }}
</style>
""", unsafe_allow_html=True)


# ──────────────────────────────────────────────────────────────────────────────
# Datos y modelo
# ──────────────────────────────────────────────────────────────────────────────
@st.cache_data
def cargar_datos(ruta: Path) -> pd.DataFrame:
    df = pd.read_csv(ruta)
    df["mes"] = df["month"].map({m: i for i, m in enumerate(MESES_EN, 1)})
    df["t"] = (df["year"] - 2024) * 12 + df["mes"] - 1                      # 0..23
    df["Región"] = df["region"].replace(REGION_ES)
    df["Categoría"] = df["category"].map(CATEGORIA_ES)
    df["Subcategoría"] = df["subcategory"].map(SUBCAT_ES)
    df["Producto"] = df["Subcategoría"] + " · P" + df["product_id"].astype(str)
    df["meses_inv"] = df["Dias_Cobertura_Inventario"] / 30.4
    df["valor_inv"] = df["Stock_Restante_Mensual"] * df["static_price"]   # inventario × precio de lista (un solo mes)
    return df.sort_values(["region", "product_id", "t"]).reset_index(drop=True)


@st.cache_data(show_spinner=False)
def exactitud_modelo(_d: pd.DataFrame) -> float:
    """% de aciertos en el 30 % de datos que el modelo NO usó para entrenar (misma partición que el entrenamiento)."""
    num, cat = ["units_expected", "percentage", "static_price", "mes"], ["region", "subcategory"]
    X = pd.get_dummies(_d[num + cat], columns=cat, drop_first=True).astype(float)
    ok = _d["nivel_real"].notna()
    y = _d.loc[ok, "nivel_real"].astype(int)
    _, X_te, _, y_te = train_test_split(X[ok], y, test_size=0.30, random_state=RANDOM_STATE, stratify=y)
    return float((_d.loc[X_te.index, "nivel_pred"] == y_te).mean() * 100)


@st.cache_resource
def entrenar_y_pronosticar(df: pd.DataFrame):
    d = df.copy()
    cortes = d["meses_inv"].quantile([.25, .5, .75]).values
    g = d.groupby(["region", "product_id"])["meses_inv"]
    d["meses_trim"] = pd.concat([g.shift(-h) for h in (1, 2, 3)], axis=1).mean(axis=1, skipna=False)
    d["nivel_real"] = pd.cut(d["meses_trim"], [-np.inf, *cortes, np.inf], labels=False)
    d["nivel_obs"] = pd.cut(d["meses_inv"], [-np.inf, *cortes, np.inf], labels=False).astype(int)

    num, cat = ["units_expected", "percentage", "static_price", "mes"], ["region", "subcategory"]
    X_all = pd.get_dummies(d[num + cat], columns=cat, drop_first=True).astype(float)
    con_obj = d["nivel_real"].notna()
    X_tr, _, y_tr, _ = train_test_split(X_all[con_obj], d.loc[con_obj, "nivel_real"].astype(int),
                                        test_size=0.30, random_state=RANDOM_STATE,
                                        stratify=d.loc[con_obj, "nivel_real"].astype(int))
    modelo = Pipeline([("scaler", StandardScaler()),
                       ("mlp", MLPClassifier(hidden_layer_sizes=(64,), alpha=1e-3, learning_rate_init=1e-3,
                                             activation="relu", solver="adam", max_iter=500, early_stopping=True,
                                             validation_fraction=0.1, n_iter_no_change=10,
                                             random_state=RANDOM_STATE))]).fit(X_tr, y_tr)
    prob = modelo.predict_proba(X_all)
    d["nivel_pred"] = prob.argmax(1)
    for k, n in enumerate(NIVELES):
        d[f"p_{n}"] = prob[:, k]
    cortes_dem = d.loc[con_obj, "units_expected"].quantile([1 / 3, 2 / 3]).values
    d["demanda"] = pd.cut(d["units_expected"], [-np.inf, *cortes_dem, np.inf], labels=False).astype(int)
    lv, dm = d["nivel_pred"], d["demanda"]
    d["accion"] = np.select([((lv >= 2) & (dm == 0)) | ((lv == 2) & (dm >= 1)), (lv == 3) & (dm >= 1), (lv == 0) & (dm == 2)],
                            [0, 1, 2], default=3)
    # Cobertura esperada del trimestre siguiente: Σ P(nivel k) × cobertura mediana observada en el nivel k
    tipica = d[con_obj].groupby("nivel_real")["meses_trim"].median().reindex(range(4)).values
    d["meses_fut"] = prob @ tipica
    return d, cortes, cortes_dem


# ──────────────────────────────────────────────────────────────────────────────
# Componentes HTML
# ──────────────────────────────────────────────────────────────────────────────
def esc(x) -> str:
    return html.escape(str(x))


def dinero(v: float) -> str:
    return f"${v / 1e6:,.1f} M" if v >= 1e6 else f"${v / 1e3:,.0f} K" if v >= 1e3 else f"${v:,.0f}"


def meses(dias: float) -> str:
    return f"{dias / 30.4:.1f} meses"


def pct(a, b) -> str:
    return f"{a / b * 100:.1f}%" if b else "—"


def etiqueta_mes(t: int) -> str:
    return f"{MESES[t % 12]} {2024 + t // 12}"


def pill(k: int, chico=False) -> str:
    bg, fg = PILL[k]
    pad, fs = ("1px 7px", 10) if chico else ("2px 10px", 12)
    return f'<span style="display:inline-block;padding:{pad};border-radius:10px;font-size:{fs}px;font-weight:700;background:{bg};color:{fg};">{NIVELES[k]}</span>'


def svg_img(svg: str, w: int, h: int) -> str:
    """st.html no muestra <svg> en línea: se incrusta como imagen."""
    b64 = base64.b64encode(svg.encode()).decode()
    return f'<img src="data:image/svg+xml;base64,{b64}" width="{w}" height="{h}" alt="" style="display:block;">'


def icono(nombre: str) -> str:
    return svg_img(f'<svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="{NAVY}" '
                   f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICONOS[nombre]}</svg>', 22, 22)


LOGO_NEXXUS = ('<svg xmlns="http://www.w3.org/2000/svg" width="30" height="30" viewBox="0 0 30 30"><rect x="1" y="1" width="6" height="28" rx="1" fill="#FFFFFF"/>'
               '<rect x="23" y="1" width="6" height="28" rx="1" fill="#FFFFFF"/><polygon points="1,1 7,1 29,29 23,29" fill="#7FA8D6"/></svg>')


def punto(color: str, s: int = 9) -> str:
    return f'<span style="width:{s}px;height:{s}px;border-radius:50%;display:inline-block;flex:none;background:{color};"></span>'


def ancla(id_: str):
    """Ancla invisible: los enlaces ↗ de la Historia (…#id_) bajan hasta aquí."""
    with st.container(key=f"ancla_{id_}"):
        st.subheader("·", anchor=id_)


def encabezado_seccion(num: str, icono_: str, titulo: str, sub: str, ancla_: str | None = None):
    """Encabezado de bloque: número, título grande y una línea que dice qué responde el bloque."""
    if ancla_:
        ancla(ancla_)
    st.html(f"""
    <div style="display:flex;align-items:center;gap:14px;margin:14px 0 4px;font-family:'Segoe UI',Inter,sans-serif;">
      <span style="width:40px;height:40px;border-radius:10px;background:#EEF3F9;display:flex;align-items:center;justify-content:center;flex:none;">{icono(icono_)}</span>
      <div style="display:flex;flex-direction:column;gap:3px;">
        <span style="font-size:21px;font-weight:800;color:{NAVY};line-height:1.2;">{esc(titulo)}</span>
        <span style="font-size:13.5px;color:{GRIS};line-height:1.4;">{esc(sub)}</span>
      </div>
    </div>""")


def tarjeta(titulo: str, sub: str, cuerpo: str, alto: int | None = None) -> str:
    h = f"min-height:{alto}px;" if alto else ""
    return f"""
    <div style="{h}padding:18px 20px;background:#FFFFFF;border:1px solid #E3E7ED;border-radius:12px;display:flex;flex-direction:column;gap:14px;font-family:'Segoe UI',Inter,sans-serif;color:{TINTA};box-sizing:border-box;">
      <div style="display:flex;flex-direction:column;gap:3px;">
        <span style="font-size:16px;font-weight:800;color:{NAVY};">{esc(titulo)}</span>
        <span style="font-size:12px;color:{GRIS};">{esc(sub)}</span>
      </div>{cuerpo}
    </div>"""


def tabla(columnas, filas, alto_max: int | None = None, fuente: int = 12) -> str:
    """columnas: [(titulo, 'l'|'r')]; filas: listas de celdas HTML ya formateadas."""
    th = "padding:8px 10px;font-size:11px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:#8A96A3;border-bottom:1px solid #E3E7ED;position:sticky;top:0;background:#FFFFFF;"
    td = "padding:8px 10px;border-bottom:1px solid #F0F2F5;font-variant-numeric:tabular-nums;white-space:nowrap;"
    cab = "".join(f'<th style="{th}text-align:{"right" if a == "r" else "left"};">{esc(c)}</th>' for c, a in columnas)
    cuerpo = "".join("<tr>" + "".join(
        f'<td style="{td}text-align:{"right" if a == "r" else "left"};">{celda}</td>' for celda, (_, a) in zip(fila, columnas)) + "</tr>"
                     for fila in filas)
    if not filas:
        cuerpo = f'<tr><td colspan="{len(columnas)}" style="{td}color:{GRIS};">Sin registros para los filtros seleccionados.</td></tr>'
    caja = f"max-height:{alto_max}px;overflow:auto;" if alto_max else "overflow-x:auto;"
    return f'<div style="{caja}"><table style="width:100%;border-collapse:collapse;font-size:{fuente}px;color:{TINTA};">' \
           f'<thead><tr>{cab}</tr></thead><tbody>{cuerpo}</tbody></table></div>'


def barras_h(items, color: str = NAVY) -> str:
    """items: [(etiqueta, valor, texto)] → barras horizontales de una sola medida."""
    mx = max([v for _, v, _ in items] + [1e-9])
    return '<div style="display:flex;flex-direction:column;gap:13px;">' + "".join(
        f'<div style="display:grid;grid-template-columns:124px 1fr max-content;gap:12px;align-items:center;font-size:13px;">'
        f'<span style="color:#3D4752;">{esc(n)}</span><div style="height:12px;background:#F0F2F5;border-radius:6px;">'
        f'<div style="height:12px;border-radius:6px;background:{color};width:{v / mx * 100:.1f}%;"></div></div>'
        f'<span style="text-align:right;font-weight:700;">{esc(txt)}</span></div>' for n, v, txt in items) + "</div>"


def barras_nivel(valores, textos, alto: int = 200, resaltar: int | None = None) -> str:
    mx = max(list(valores) + [1e-9])
    cols = "".join(
        f'<div style="flex:1;height:100%;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;gap:6px;">'
        f'<span style="font-size:13px;font-weight:700;">{esc(t)}</span>'
        f'<div style="width:100%;max-width:88px;border-radius:6px 6px 0 0;background:{COL_NIVEL[k]};height:{max(1, v / mx * (alto - 30)):.0f}px;'
        f'opacity:{1 if resaltar is None or resaltar == k else .35};"></div></div>' for k, (v, t) in enumerate(zip(valores, textos)))
    ejes = "".join(f'<span style="flex:1;text-align:center;font-size:12px;font-weight:600;color:#3D4752;">{n}</span>' for n in NIVELES)
    return (f'<div style="height:{alto}px;display:flex;align-items:flex-end;gap:28px;padding:0 28px;border-bottom:1px solid #E3E7ED;">{cols}</div>'
            f'<div style="display:flex;gap:28px;padding:0 28px;">{ejes}</div>')


def kpi_html(titulo, valor, unidad, delta, bueno_si_sube, sufijo="%", vs="vs año anterior", color_titulo=None, nota=None) -> str:
    if nota is not None:
        tendencia, color = nota, GRIS
    elif delta is None or not np.isfinite(delta):
        tendencia, color = "— <span style='color:#8A96A3;font-weight:400;'>sin año anterior</span>", "#8A96A3"
    else:
        bueno = (delta >= 0) == bueno_si_sube
        color = "#1E7A47" if bueno else "#B03A2E"
        tendencia = f"{'▲' if delta >= 0 else '▼'} {delta:+.1f}{sufijo} <span style='color:#8A96A3;font-weight:400;'>{vs}</span>"
    return f"""<div style="min-height:112px;height:100%;padding:14px 16px;background:#FFFFFF;border:1px solid #E3E7ED;border-radius:12px;display:flex;flex-direction:column;justify-content:space-between;box-sizing:border-box;font-family:'Segoe UI',Inter,sans-serif;">
      <span style="font-size:12px;font-weight:600;color:{GRIS};">{esc(titulo)}</span>
      <span><span style="font-size:26px;font-weight:700;color:{NAVY};">{esc(valor)}</span> <span style="font-size:13px;color:{GRIS};">{esc(unidad)}</span></span>
      <span style="font-size:12px;font-weight:600;color:{color};">{tendencia}</span></div>"""


def grid(celdas, columnas: int, gap: int = 14) -> str:
    return f'<div style="display:grid;grid-template-columns:repeat({columnas},minmax(0,1fr));gap:{gap}px;">{"".join(celdas)}</div>'


def grafica_linea(x, y, color, titulo, sub, formato):
    fig = go.Figure(go.Scatter(x=x, y=y, mode="lines+markers", line=dict(color=color, width=3), marker=dict(size=6),
                               hovertemplate="%{x}<br>%{y:" + formato + "}<extra></extra>"))
    fig.update_layout(height=300, margin=dict(l=12, r=12, t=64, b=10), plot_bgcolor="white", paper_bgcolor="white",
                      title=dict(text=f"<b>{titulo}</b><br><span style='font-size:12px;color:{GRIS}'>{sub}</span>",
                                 x=0.01, y=0.95, font=dict(size=15, color=TINTA)),
                      font=dict(family="Segoe UI, Inter, sans-serif", size=12), showlegend=False)
    fig.update_yaxes(gridcolor="#F0F2F5", zeroline=False, tickfont=dict(color="#8A96A3"))
    fig.update_xaxes(showgrid=False, tickfont=dict(color="#8A96A3"), tickangle=0, nticks=12)
    return fig


MAPA_INK, MAPA_MUTED, MAPA_FAINT, MAPA_LINE = TINTA, GRIS, "#8A96A3", "#E3E7ED"
MAPA_NIVEL = COL_NIVEL
MAPA_FONT = "Segoe UI, Inter, sans-serif"

CUADRANTES = [  # (nombre, acción sugerida, fondo, texto, posición) · X = cobertura, Y = demanda
    ("Alta rotación", "reabastecer", "rgba(46,158,91,.08)", "#1E6B41", "arriba-izq"),
    ("Exceso con salida", "transferir", "rgba(224,122,46,.08)", "#9A4A12", "arriba-der"),
    ("Equilibrado", "mantener", "rgba(138,150,163,.07)", "#5B6673", "abajo-izq"),
    ("Estancado", "reducir compras", "rgba(192,57,43,.07)", "#A32D21", "abajo-der"),
]


def simular(m: pd.DataFrame, dest_map: dict, aplicar: set, red: float, tras: float):
    """Cobertura esperada en 3 meses si se aplican las acciones marcadas (m: un renglón por producto–región del mes base).
    Reducir compras: la cobertura baja `red`.
    Transferir: cada origen intenta enviar `tras` de su inventario. Cada destino solo recibe lo que puede vender sin pasar
      de inventario sano (cobertura ≤ LIMITE_SANO meses); lo que no cabe pasa a la siguiente región destino y, si no hay, se queda.
    Reabastecer: la cobertura sube al menos al límite Bajo/Medio.
    Regresa (cobertura con acciones, valor transferido, valor que no encontró destino)."""
    sin = m["meses_fut"].to_numpy()
    con = sin.copy()
    acc = m["accion"].to_numpy()
    enviado_val = sin_destino_val = 0.0
    if 0 in aplicar:
        con[acc == 0] *= 1 - red
    if 2 in aplicar:
        con[acc == 2] = np.maximum(con[acc == 2], CORTES[0])
    if 1 in aplicar:
        idx = {(p, r): i for i, (p, r) in enumerate(zip(m["product_id"], m["Región"]))}
        stock, vend = m["Stock_Restante_Mensual"].to_numpy(), m["units_sold"].to_numpy()
        precio = m["static_price"].to_numpy()
        tope = LIMITE_SANO                                   # un destino no debe dejar de estar sano (≤ 6 meses)
        origenes = np.flatnonzero(acc == 1)
        origenes = origenes[np.argsort(-m["valor_inv"].to_numpy()[origenes])]   # primero los de mayor valor
        for i in origenes:
            quiere = stock[i] * tras
            if quiere <= 0:
                continue
            pendiente = quiere
            pid = m["product_id"].iat[i]
            for r in dest_map.get(pid, []):
                if pendiente <= 0:
                    break
                j = idx.get((pid, r))
                if j is None or j == i or vend[j] <= 0:
                    continue
                cabe = max(0.0, (tope - con[j]) * vend[j])      # unidades que el destino vende antes de llegar a Alto
                envio = min(pendiente, cabe)
                if envio > 0:
                    con[j] += envio / vend[j]
                    pendiente -= envio
            enviado = quiere - pendiente
            con[i] -= sin[i] * (enviado / stock[i]) if stock[i] else 0
            enviado_val += enviado * precio[i]
            sin_destino_val += pendiente * precio[i]
    return con, enviado_val, sin_destino_val


def posiciones_etiqueta(pts: pd.DataFrame, ly: pd.Series, zoom: bool) -> list:
    """Nombre del lado contrario a la flecha (no la tapa) y, con muchos puntos, alternando arriba/abajo entre vecinos."""
    lado = np.where(pts["c2"].to_numpy() >= pts["c0"].to_numpy(), "right", "left")
    if not zoom:
        return [f"middle {l}" for l in lado]
    orden = np.argsort(np.argsort(ly.to_numpy()))
    return [f"{'top' if o % 2 else 'bottom'} {l}" for o, l in zip(orden, lado)]


def mapa_cuadrante(pts: pd.DataFrame, corte_cob: float, corte_dem: float, mes_hoy: str, mes_fut: str,
                   etiquetas: bool, flechas: bool, con_acciones: bool, alto: int = 580):
    """pts: nombre, dem, c0 (cobertura hoy), c1 (en 3 meses sin acciones), c2 (en 3 meses final), valor, nivel2, detalle."""
    ly = np.log10(pts["dem"].clip(lower=1))
    cy = np.log10(corte_dem)
    zoom = len(pts) > 8                                 # muchos puntos (subcategorías): acercar la vista a donde están
    if zoom:
        xs_ = list(pts[["c0", "c1", "c2"]].to_numpy().ravel()) + [corte_cob]
        pad = max(.8, (max(xs_) - min(xs_)) * .18)
        x_lo, x_max = max(0, min(xs_) - pad), max(xs_) + pad
        pad_y = max(.05, (ly.max() - ly.min()) * .15)
        y_min, y_max = ly.min() - pad_y, ly.max() + pad_y
        if y_min - .12 < cy < y_max + .12:              # el corte de demanda solo se incluye si está cerca de los datos
            y_min, y_max = min(y_min, cy - .03), max(y_max, cy + .03)
    else:
        y_min, y_max = min(ly.min(), cy) - .15, max(ly.max(), cy) + .15
        x_max = max(pts[["c0", "c1", "c2"]].max().max(), corte_cob) * 1.1
        x_lo = -0.22 * x_max if etiquetas else 0        # margen para los nombres, que van a la izquierda del punto
    fig = go.Figure()
    zonas = {"arriba-izq": (x_lo, corte_cob, cy, y_max), "arriba-der": (corte_cob, x_max, cy, y_max),
             "abajo-izq": (x_lo, corte_cob, y_min, cy), "abajo-der": (corte_cob, x_max, y_min, cy)}
    for nom, acc, bg, fg, pos in CUADRANTES:
        x0, x1, y0, y1 = zonas[pos]
        y0, y1 = max(y0, y_min), min(y1, y_max)
        if y1 <= y0:
            continue
        fig.add_shape(type="rect", x0=x0, x1=x1, y0=y0, y1=y1, fillcolor=bg, line_width=0, layer="below")
        izq, arriba = pos.endswith("izq"), pos.startswith("arriba")
        fig.add_annotation(x=x0 if izq else x1, y=y1 if arriba else y0, xanchor="left" if izq else "right",
                           yanchor="top" if arriba else "bottom", align="left" if izq else "right", showarrow=False,
                           text=f"<b>{nom.upper()}</b><br><span style='font-size:12px'>→ {acc}</span>", font=dict(size=13.5, color=fg),
                           xshift=10 if izq else -10, yshift=-8 if arriba else 8)
    fig.add_shape(type="line", x0=corte_cob, x1=corte_cob, y0=y_min, y1=y_max, line=dict(color="#C5CDD6", width=1, dash="dot"))
    if y_min < cy < y_max:
        fig.add_shape(type="line", x0=x_lo, x1=x_max, y0=cy, y1=cy, line=dict(color="#C5CDD6", width=1, dash="dot"))

    # Trayectoria hoy → 3 meses (horizontal: la demanda se mantiene en la del mes base)
    if flechas:
        for y, a, b in zip(ly, pts["c0"], pts["c2"]):
            if abs(b - a) > .05:
                fig.add_annotation(x=b, y=y, ax=a, ay=y, xref="x", yref="y", axref="x", ayref="y", showarrow=True, text="",
                                   arrowhead=2, arrowsize=1, arrowwidth=1.6, arrowcolor="rgba(91,102,115,.55)", standoff=7)
    else:
        xs, ys = [], []
        for y, a, b in zip(ly, pts["c0"], pts["c2"]):
            xs += [a, b, None]; ys += [y, y, None]
        fig.add_trace(go.Scatter(x=xs, y=ys, mode="lines", line=dict(color="rgba(91,102,115,.25)", width=1), hoverinfo="skip", showlegend=False))

    tam = 10 + 30 * np.sqrt(pts["valor"] / max(pts["valor"].max(), 1e-9))
    fig.add_trace(go.Scatter(x=pts["c0"], y=ly, mode="markers", name=f"Hoy ({mes_hoy})", text=pts["nombre"],
                             marker=dict(size=tam * .55, color="rgba(255,255,255,.9)", line=dict(color="#8A96A3", width=1.5)),
                             hovertemplate="<b>%{text}</b><br>Hoy: %{x:.1f} meses de cobertura<extra></extra>"))
    if con_acciones:
        cambia = (pts["c1"] - pts["c2"]).abs() > .05
        fig.add_trace(go.Scatter(x=pts.loc[cambia, "c1"], y=ly[cambia], mode="markers", name="Sin acciones", text=pts.loc[cambia, "nombre"],
                                 marker=dict(size=12, symbol="x-thin", color="#5B6673", line=dict(color="#5B6673", width=2.5)),
                                 hovertemplate="<b>%{text}</b><br>Sin acciones: %{x:.1f} meses<extra></extra>"))
    if zoom and etiquetas:
        alto_px = alto - 130                             # alto aproximado del área de la gráfica
        py = ((y_max - ly) / (y_max - y_min) * alto_px).to_numpy()
        lado = np.where(pts["c2"].to_numpy() >= pts["c0"].to_numpy(), 1, -1)   # del lado contrario a la flecha
        for sgn in (1, -1):
            ultimo = -1e9
            for i in [i for i in np.argsort(py) if lado[i] == sgn]:
                y_txt = max(py[i], ultimo + 16)          # mínimo 16 px entre nombres del mismo lado
                ultimo = y_txt
                fig.add_annotation(x=pts["c2"].iat[i], y=ly.iat[i], xref="x", yref="y", text=esc(pts["nombre"].iat[i]),
                                   showarrow=True, arrowhead=0, arrowwidth=.8, arrowcolor="#B8C1CC", standoff=6,
                                   ax=sgn * 52, ay=y_txt - py[i], xanchor="left" if sgn > 0 else "right",
                                   font=dict(size=11, color=TINTA), bgcolor="rgba(255,255,255,.75)")
    fig.add_trace(go.Scatter(x=pts["c2"], y=ly, mode="markers+text" if etiquetas and not zoom else "markers", showlegend=False,
                             text=list(pts["nombre"]), textposition=posiciones_etiqueta(pts, ly, zoom),
                             textfont=dict(size=11, color=TINTA),
                             marker=dict(size=tam, color=[COL_NIVEL[k] for k in pts["nivel2"]], opacity=.88, line=dict(color="#FFFFFF", width=1.2)),
                             customdata=pts[["detalle", "nombre"]].values, hovertemplate="%{customdata[0]}<extra></extra>"))
    for k, n in enumerate(NIVELES):
        fig.add_trace(go.Scatter(x=[None], y=[None], mode="markers", name=f"{n} en {mes_fut}", marker=dict(size=11, color=COL_NIVEL[k])))

    ticks = [v for v in ([10, 20, 50, 100, 200, 300, 500, 700, 1_000, 1_500, 2_000, 3_000, 5_000, 10_000, 20_000, 50_000] if zoom else
                         [10, 20, 50, 100, 200, 500, 1_000, 2_000, 5_000, 10_000, 20_000, 50_000, 100_000]) if y_min <= np.log10(v) <= y_max]
    fig.update_layout(height=alto, margin=dict(l=10, r=10, t=10, b=10), plot_bgcolor="white", paper_bgcolor="white",
                      font=dict(family="Segoe UI, Inter, sans-serif", size=12, color=TINTA),
                      legend=dict(orientation="h", y=1.02, x=0, yanchor="bottom", font=dict(size=12)),
                      hoverlabel=dict(bgcolor="white", font_size=12, bordercolor="#E3E7ED"))
    fig.update_xaxes(range=[x_lo, x_max], title=dict(text="Cobertura del inventario (meses)  →  más sobrestock", font=dict(size=12, color=GRIS)),
                     gridcolor="#F0F2F5", zeroline=False, tickfont=dict(color="#8A96A3"),
                     tickvals=None if zoom else list(range(0, int(x_max) + 1, 5)), dtick=1 if zoom else None)
    fig.update_yaxes(range=[y_min, y_max], tickvals=[np.log10(v) for v in ticks], ticktext=[f"{v:,}" for v in ticks],
                     title=dict(text="Demanda esperada (uds/mes)", font=dict(size=12, color=GRIS)),
                     showgrid=False, zeroline=False, tickfont=dict(color="#8A96A3"))
    return fig


def ranking_movimiento(pts: pd.DataFrame, mes_hoy: str, mes_fut: str, con_acciones: bool):
    """Un renglón por producto–región: hoy → 3 meses sobre franjas de nivel. pts en el orden a mostrar (de arriba abajo)."""
    n = len(pts)
    y = np.arange(n)[::-1]                                   # el primero arriba
    x_max = max(pts[["c0", "c1", "c2"]].max().max(), CORTES[2]) * 1.08
    fig = go.Figure()
    bordes = [0, *CORTES, x_max]
    for k, nom in enumerate(NIVELES):                        # franjas de nivel
        fig.add_shape(type="rect", x0=bordes[k], x1=bordes[k + 1], y0=-.6, y1=n - .4, line_width=0, layer="below",
                      fillcolor=MAPA_NIVEL[k], opacity=.10 if k >= 2 else .07)
        fig.add_annotation(x=(bordes[k] + bordes[k + 1]) / 2, y=n - .4, yanchor="bottom", showarrow=False, yshift=4,
                           text=f"<b>{nom}</b>", font=dict(size=12, color=MAPA_NIVEL[k]))
    for i in range(n - 1):                                   # separadores de renglón
        fig.add_shape(type="line", x0=0, x1=x_max, y0=i + .5, y1=i + .5, line=dict(color="rgba(20,32,46,.05)", width=1), layer="below")

    xs, ys, xs_sin, ys_sin = [], [], [], []
    for yy, a, b, c in zip(y, pts["c0"], pts["c1"], pts["c2"]):
        xs += [a, c, None]; ys += [yy, yy, None]
        if con_acciones and abs(b - c) > .05:
            xs_sin += [a, b, None]; ys_sin += [yy, yy, None]
    if xs_sin:
        fig.add_trace(go.Scatter(x=xs_sin, y=ys_sin, mode="lines", line=dict(color="rgba(20,32,46,.18)", width=1, dash="dot"),
                                 hoverinfo="skip", showlegend=False))
    fig.add_trace(go.Scatter(x=xs, y=ys, mode="lines", line=dict(color="rgba(20,32,46,.35)", width=1.6), hoverinfo="skip", showlegend=False))
    fig.add_trace(go.Scatter(x=pts["c0"], y=y, mode="markers", name=f"Hoy · {mes_hoy}", text=pts["nombre"], customdata=pts[["nombre"]].values,
                             marker=dict(size=12, color="#FFFFFF", line=dict(color="#8A96A3", width=2.2)),
                             hovertemplate="<b>%{text}</b><br>Hoy: %{x:.1f} meses<extra></extra>"))
    if con_acciones:
        cambia = (pts["c1"] - pts["c2"]).abs() > .05
        fig.add_trace(go.Scatter(x=pts.loc[cambia, "c1"], y=y[cambia.to_numpy()], mode="markers", name="Sin acciones", text=pts.loc[cambia, "nombre"],
                                 marker=dict(size=10, symbol="line-ns", color="#9EA1A6", line=dict(color="#9EA1A6", width=1.5)),
                                 hovertemplate="<b>%{text}</b><br>Sin acciones: %{x:.1f} meses<extra></extra>"))
    fig.add_trace(go.Scatter(x=pts["c2"], y=y, mode="markers", showlegend=False,
                             marker=dict(size=16, color=[MAPA_NIVEL[k] for k in pts["nivel2"]], line=dict(color="#FFFFFF", width=1.5)),
                             customdata=pts[["detalle", "nombre"]].values, hovertemplate="%{customdata[0]}<extra></extra>"))
    fig.add_trace(go.Scatter(x=[None], y=[None], mode="markers", name=f"{mes_fut} · color según nivel",
                             marker=dict(size=10, color=MAPA_NIVEL[1], line=dict(color="#FFFFFF", width=1))))

    # Columnas a la derecha: cambio en meses y valor del inventario
    for yy, a, c, v in zip(y, pts["c0"], pts["c2"], pts["valor"]):
        d = c - a
        color = "#1E7A47" if d < -.05 else ("#B03A2E" if d > .05 else MAPA_FAINT)
        fig.add_annotation(x=1, xref="paper", y=yy, xanchor="left", showarrow=False, xshift=14, align="left",
                           text=f"<span style='color:{color}'>{d:+.1f} m</span>", font=dict(size=11.5))
        fig.add_annotation(x=1, xref="paper", y=yy, xanchor="left", showarrow=False, xshift=92, align="left",
                           text=dinero(v), font=dict(size=11.5, color=MAPA_MUTED))
    for txt, sh in (("Δ MESES", 14), ("INVENTARIO", 92)):
        fig.add_annotation(x=1, xref="paper", y=n - .4, yanchor="bottom", xanchor="left", showarrow=False, xshift=sh, yshift=4,
                           text=f"<b>{txt.capitalize()}</b>", font=dict(size=11, color=MAPA_FAINT))

    etiquetas = [f"<b>{esc(p_)}</b>  <span style='color:{MAPA_FAINT}'>{esc(r_)}</span>" for p_, r_ in zip(pts["producto"], pts["region"])]
    fig.update_layout(height=110 + 34 * n, margin=dict(l=4, r=170, t=30, b=40), plot_bgcolor="white", paper_bgcolor="rgba(0,0,0,0)", showlegend=False,
                      font=dict(family=MAPA_FONT, size=12, color=MAPA_INK),
                      legend=dict(orientation="h", y=1, x=0, yanchor="top", yref="container", font=dict(size=11, color=MAPA_MUTED),
                                  bgcolor="rgba(0,0,0,0)"),
                      hoverlabel=dict(bgcolor="white", font_size=12, bordercolor="#E3E7ED"))
    fig.update_yaxes(range=[-.6, n - .4], tickvals=y, ticktext=etiquetas, showgrid=False, zeroline=False, ticks="",
                     tickfont=dict(size=12, color=MAPA_INK), automargin=True)
    fig.update_xaxes(range=[0, x_max], showgrid=False, zeroline=False, showline=True, linecolor="#E3E7ED", ticks="outside",
                     ticklen=4, tickcolor="#E3E7ED", tickfont=dict(size=11, color=MAPA_FAINT),
                     title=dict(text="Cobertura del inventario (meses)  →  más sobrestock", font=dict(size=12, color=GRIS)))
    return fig


def pct_sano(df: pd.DataFrame, col: str = "meses_inv") -> float:
    """% del valor del inventario que se vende en LIMITE_SANO meses o menos."""
    v = df["valor_inv"].sum()
    return df.loc[df[col] <= LIMITE_SANO, "valor_inv"].sum() / v * 100 if v else 0.0


def pct_sano_futuro(df: pd.DataFrame, col: str) -> float:
    """% sano en 3 meses. El valor de cada producto–región en ese momento = precio × venta mensual × meses de cobertura,
    así reducir compras o transferir sí cambia cuánto dinero hay y dónde está (no se cuenta con el valor de hoy)."""
    v = df["static_price"] * df["units_sold"].clip(lower=0) * df[col].clip(lower=0)
    return v[df[col] <= LIMITE_SANO].sum() / v.sum() * 100 if v.sum() else 0.0


def north_star_html(hoy: float, fut: float, con: float, serie: list, mes_hoy: str, mes_fut: str) -> str:
    """Métrica North Star: % del inventario sano hoy, en 3 meses sin acciones, con acciones, y la meta."""
    def dif(v, base):
        d = v - base
        c = "#1E7A47" if d > 0.05 else ("#B03A2E" if d < -0.05 else GRIS)
        return f'<span style="color:{c};">{d:+.1f} pp</span>'

    def col(etiqueta, valor, nota, borde=True, extra=""):
        b = "border-left:1px solid #EEF1F4;padding-left:22px;" if borde else ""
        return (f'<div style="display:flex;flex-direction:column;gap:6px;{b}">'
                f'<span style="font-size:12px;font-weight:600;color:{GRIS};">{etiqueta}</span>'
                f'<span style="font-size:28px;font-weight:700;color:{NAVY};font-variant-numeric:tabular-nums;line-height:1;">{valor}</span>'
                f'<span style="font-size:12px;color:#8A96A3;">{nota}</span>{extra}</div>')

    # Tendencia de los últimos meses (línea punteada = meta)
    w, h = 120, 28
    serie = serie or [hoy]
    lo, hi = max(min(serie + [META_SANO]) - 5, 0), min(max(serie + [META_SANO]) + 5, 100)
    y_ = lambda v: h - 3 - (v - lo) / (hi - lo) * (h - 6)
    xs = np.linspace(2, w - 2, len(serie)) if len(serie) > 1 else np.array([w / 2])
    linea = " ".join(f"{x:.1f},{y_(v):.1f}" for x, v in zip(xs, serie))
    spark = '<span title="Últimos 12 meses · línea punteada = meta">' + svg_img(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
                    f'<line x1="0" x2="{w}" y1="{y_(META_SANO):.1f}" y2="{y_(META_SANO):.1f}" stroke="#C5CDD6" stroke-width="1" stroke-dasharray="3 3"/>'
                    f'<polyline points="{linea}" fill="none" stroke="{NAVY}" stroke-width="1.5"/></svg>', w, h) + '</span>'
    falta = META_SANO - con
    return f"""
    <div style="display:grid;grid-template-columns:1.25fr 1fr 1fr 1fr 1fr;gap:22px;align-items:start;padding:16px 20px;margin-bottom:14px;
                background:#FFFFFF;border:1px solid #E3E7ED;border-radius:12px;font-family:'Segoe UI',Inter,sans-serif;color:{TINTA};">
      <div style="display:flex;flex-direction:column;gap:6px;">
        <span style="font-size:15px;font-weight:700;color:{TINTA};">Inventario sano</span>
        <span style="font-size:12px;color:{GRIS};line-height:1.5;">% del valor del inventario que se vende en {LIMITE_SANO:.0f} meses o menos.</span>
      </div>
      {col("Hoy", f"{hoy:.1f}%", mes_hoy, extra=spark)}
      {col("Sin acciones", f"{fut:.1f}%", f"{mes_fut} · {dif(fut, hoy)}")}
      {col("Con el plan", f"{con:.1f}%", f"{mes_fut} · {dif(con, hoy)}")}
      {col("Meta", f"{META_SANO:.0f}%", f"Faltan {falta:.1f} pp" if falta > 0 else "Se alcanza con el plan")}
    </div>"""


def leyenda_movimiento(mes_hoy: str, mes_fut: str, con_acc: bool) -> str:
    """Leyenda visible de las gráficas por filas: ○ Hoy → ● en 3 meses (color = nivel)."""
    puntos_nivel = "".join(f'<span style="width:13px;height:13px;border-radius:50%;background:{c};border:2px solid #FFFFFF;margin-left:-5px;"></span>'
                           for c in COL_NIVEL)
    sin = (f'<span style="width:1px;height:22px;background:#E3E7ED;"></span>'
           f'<span style="display:inline-flex;align-items:center;gap:8px;"><span style="width:2px;height:16px;background:#8A96A3;"></span>'
           f'Sin acciones</span>') if con_acc else ""
    return (f'<div style="display:inline-flex;align-items:center;gap:16px;flex-wrap:wrap;padding:9px 16px;margin:2px 0 8px;background:#FFFFFF;'
            f'border:1px solid #E3E7ED;border-radius:10px;font-family:Segoe UI,Inter,sans-serif;font-size:14px;font-weight:700;color:{TINTA};">'
            f'<span style="display:inline-flex;align-items:center;gap:9px;"><span style="width:14px;height:14px;border-radius:50%;border:2.5px solid #8A96A3;'
            f'background:#FFFFFF;box-sizing:border-box;"></span>Hoy<span style="font-weight:500;color:{GRIS};">· {mes_hoy}</span></span>'
            f'<span style="font-size:20px;color:#8A96A3;line-height:1;">→</span>'
            f'<span style="display:inline-flex;align-items:center;gap:9px;"><span style="display:inline-flex;padding-left:5px;">{puntos_nivel}</span>'
            f'{mes_fut}<span style="font-weight:500;color:{GRIS};">· color según nivel</span></span>{sin}</div>')


def grafica_movimiento(pts: pd.DataFrame, mes_hoy: str, mes_fut: str, con_acc: bool, alto: int = 580):
    """Hoy → 3 meses. Pocos puntos (regiones): mapa de cuadrante. Muchos (subcategorías): una fila por elemento,
    porque con demandas parecidas el cuadrante los amontona. Regresa (figura, es_filas)."""
    if len(pts) > 8:
        filas = pts.sort_values("valor", ascending=False).assign(producto=lambda x: x["nombre"], region="")
        return ranking_movimiento(filas, mes_hoy, mes_fut, con_acc), True
    return mapa_cuadrante(pts, CORTES[1], CORTES_DEM[0], mes_hoy, mes_fut, etiquetas=True, flechas=True,
                          con_acciones=con_acc, alto=alto), False


def puntos_agrupados(base: pd.DataFrame, col: str, mes_fut: str, con_acc: bool) -> pd.DataFrame:
    """Promedio de cobertura (ponderado por valor del inventario) por región o subcategoría: hoy, sin acciones y con acciones."""
    w = base.assign(p0=base["meses_inv"] * base["valor_inv"], p1=base["meses_fut"] * base["valor_inv"], p2=base["meses_con"] * base["valor_inv"])
    g = w.groupby(col).agg(dem=("units_expected", "mean"), p0=("p0", "sum"), p1=("p1", "sum"), p2=("p2", "sum"),
                           valor=("valor_inv", "sum")).reset_index()
    g = g[g["valor"] > 0]
    pts = pd.DataFrame({"nombre": g[col], "dem": g["dem"], "c0": g["p0"] / g["valor"], "c1": g["p1"] / g["valor"],
                        "c2": g["p2"] / g["valor"], "valor": g["valor"]})
    for k in range(3):
        pts[f"nivel{k}"] = pd.cut(pts[f"c{k}"], [-np.inf, *CORTES, np.inf], labels=False).astype(int)
    return agregar_detalle(pts, mes_fut, con_acc)


def agregar_detalle(pts: pd.DataFrame, mes_fut: str, con_acc: bool) -> pd.DataFrame:
    """Tooltip de cada punto: hoy → sin acciones → con acciones, con el cambio en cobertura, nivel y % de mejora."""
    def cambio(a, b):
        d = b - a
        rel = f" ({d / a * 100:+.0f}%)" if a else ""
        return f"{d:+.1f} meses{rel}"
    pts["detalle"] = [f"<b>{esc(n)}</b><br>Hoy: {a_:.1f} meses · {NIVELES[k0]}<br>"
                      f"{mes_fut} sin acciones: {b_:.1f} meses · {NIVELES[k1]} ({cambio(a_, b_)} vs hoy)<br>" +
                      (f"<b>Con acciones: {c_:.1f} meses · {NIVELES[k2]}</b><br>"
                       f"<b>Mejora vs sin acciones: {cambio(b_, c_)}{' · nivel ' + NIVELES[k1] + ' → ' + NIVELES[k2] if k1 != k2 else ''}</b><br>"
                       if con_acc else "") +
                      f"Demanda esperada: {d_:,.0f} uds/mes · Inventario: {dinero(v)}"
                      for n, a_, b_, c_, k0, k1, k2, d_, v in zip(pts["nombre"], pts["c0"], pts["c1"], pts["c2"], pts["nivel0"],
                                                                 pts["nivel1"], pts["nivel2"], pts["dem"], pts["valor"])]
    return pts


def titulo_fig(fig, titulo: str, sub: str, alto: int):
    fig.update_layout(height=alto, plot_bgcolor="white", paper_bgcolor="white",
                      title=dict(text=f"<b>{titulo}</b><br><span style='font-size:12px;color:{GRIS}'>{sub}</span>",
                                 x=0.01, y=0.97, yanchor="top", font=dict(size=15, color=TINTA)),
                      font=dict(family="Segoe UI, Inter, sans-serif", size=12, color=TINTA),
                      hoverlabel=dict(bgcolor="white", font_size=12, bordercolor="#E3E7ED"))
    return fig


def grafica_tendencia(por_mes: pd.DataFrame, alto: int = 340):
    """Ventas por mes (barras) y % del inventario en Alto/Crítico (línea, eje derecho)."""
    div_v, suf_v = (1e6, "M") if por_mes["ventas"].max() >= 1e6 else (1e3, "K")
    fig = go.Figure()
    fig.add_trace(go.Bar(x=por_mes["Mes"], y=por_mes["ventas"] / div_v, name=f"Ventas ($ {suf_v})", marker_color="#A9C4E4",
                         hovertemplate="%{x}<br>Ventas: $%{y:,.1f} " + suf_v + "<extra></extra>"))
    fig.add_trace(go.Scatter(x=por_mes["Mes"], y=por_mes["alto"], name="% inventario en Alto/Crítico", yaxis="y2", mode="lines+markers",
                             line=dict(color=COL_NIVEL[2], width=2.5), marker=dict(size=5),
                             hovertemplate="%{x}<br>En Alto/Crítico: %{y:.1f}%<extra></extra>"))
    titulo_fig(fig, "Ventas e inventario en riesgo por mes", "Barras: ventas · línea: % del valor del inventario en Alto o Crítico", alto)
    fig.update_layout(margin=dict(l=10, r=10, t=70, b=10), bargap=.35,
                      legend=dict(orientation="h", y=-.12, x=0, font=dict(size=11)),
                      yaxis=dict(rangemode="tozero", gridcolor="#F0F2F5", zeroline=False, tickfont=dict(color="#8A96A3"), title=None, tickprefix="$"),
                      yaxis2=dict(overlaying="y", side="right", range=[0, 100], dtick=25, ticksuffix="%", showgrid=False,
                                  tickfont=dict(color=COL_NIVEL[2]), title=None))
    fig.update_xaxes(showgrid=False, tickfont=dict(color="#8A96A3"), tickangle=0, nticks=8)
    return fig


def grafica_acciones_region(plan: pd.DataFrame, alto: int = 420, col: str = "Región", titulo: str = "Inventario que requiere acción por región",
                            sub: str = "Valor en $ M por acción recomendada · clic en una barra para filtrar"):
    """Valor del inventario que requiere acción, por región (o subcategoría) y tipo de acción (barras apiladas)."""
    t = plan[plan["accion"] <= 2].groupby([col, "accion"])["valor_inv"].sum().unstack(fill_value=0).reindex(columns=[0, 1, 2], fill_value=0)
    t = t[t.sum(axis=1) > 0]
    t = t.loc[t.sum(axis=1).sort_values().index]
    fig = go.Figure()
    for k in range(3):
        fig.add_trace(go.Bar(y=t.index, x=t[k] / 1e6, orientation="h", name=ACCIONES[k], marker_color=COL_ACCION[k],
                             customdata=t.index, hovertemplate="%{y}<br>" + ACCIONES[k] + ": $%{x:,.1f} M<extra></extra>"))
    titulo_fig(fig, titulo, sub, alto)
    fig.update_layout(barmode="stack", margin=dict(l=10, r=10, t=70, b=10), bargap=.35,
                      legend=dict(orientation="h", y=-.1, x=0, font=dict(size=11)))
    fig.update_xaxes(gridcolor="#F0F2F5", zeroline=False, tickfont=dict(color="#8A96A3"), ticksuffix=" M", tickprefix="$")
    fig.update_yaxes(tickfont=dict(size=12, color=TINTA))
    return fig


def filtrar_por_clic(clave: str):
    """Callback de las gráficas del Resumen: el clic en una región la pone en el filtro de la barra lateral."""
    ev = st.session_state.get(clave)
    try:
        puntos = ev["selection"]["points"]
    except (TypeError, KeyError):
        return
    for p in puntos:
        cd = p.get("customdata")
        candidatos = (list(cd) if isinstance(cd, (list, tuple)) else [cd]) + [p.get("y"), p.get("text")]
        for v in candidatos:
            if isinstance(v, str) and v in REGIONES:
                st.session_state["f_reg"] = v
                return
            if isinstance(v, str) and v in SUB_A_CAT:               # subcategoría: se filtra y se baja a sus productos
                st.session_state["f_cat"], st.session_state["f_sub"], st.session_state["f_prod"] = SUB_A_CAT[v], v, "Todos"
                if clave == "reloj_mapa":
                    st.session_state["reloj_vista"] = "Producto–región"
                return


# ──────────────────────────────────────────────────────────────────────────────
# Navegación de la presentación (sin recargar la página: se conservan filtros y simulador)
# ──────────────────────────────────────────────────────────────────────────────
# (id, etiqueta del guion, pestaña, ancla destino, escena de la Historia de la que sale)
PASOS = [("situacion", "02 · Situación actual", "Diagnóstico", "sa-kpis", "hx-02"),
         ("tendencia", "03 · Tendencia", "Diagnóstico", "sa-tendencia", "hx-03"),
         ("donde", "04 · Dónde", "Diagnóstico", "sa-regional", "hx-04"),
         ("que", "05 · Qué", "Diagnóstico", "sa-categorias", "hx-05"),
         ("cumplimiento", "05 · Lo que se atora, se queda", "Diagnóstico", "sa-cumplimiento", "hx-05"),
         ("reloj", "06 · El reloj", "Plan de acción", "plan-reloj", "hx-06"),
         ("olympic", "07 · Olympic", "Plan de acción", "plan-olympic", "hx-07"),
         ("p107", "07 · Ejemplo Botas P107", "Explorar", "exp-producto", "hx-07"),
         ("simulacion", "07 · Simulación", "Plan de acción", "plan-simulador", "hx-07s"),
         ("impacto", "08 · Impacto", "Plan de acción", "plan-impacto", "hx-08"),
         ("cierre", "09 · Cierre", "Historia", "hx-09", "hx-09")]
PASO = {p_[0]: p_ for p_ in PASOS}
ESCENAS = {"hx-02": "02 · Situación actual", "hx-03": "03 · Tendencia", "hx-04": "04 · Dónde", "hx-05": "05 · Qué",
           "hx-06": "06 · El reloj", "hx-07": "07 · Olympic", "hx-07s": "07 · Simulación", "hx-08": "08 · Impacto", "hx-09": "09 · Cierre"}
# Controles que deben sobrevivir al cambio de pestaña (Streamlit borra el estado de los controles que no se dibujan)
PERSISTIR = ["reloj_vista", "reloj_orden", "reloj_mas", "p107_reg", "sim_red", "sim_tra", "sim_rea", "sim_red_pct", "sim_tra_pct", "mapa_vista", "rank_orden", "rank_mas", "plan_lista", "plan_todas",
             "diag_todas", "q_prod", "q_reg", "q_mes", "r_reg", "r_mes", "h03_reg", "h03_cat", "h04_cat", "h05_reg", "h06_cat",
             "h07_reg", "h07_cat", "h_esc", "h_red"]
for _k in PERSISTIR:
    if _k in st.session_state:
        st.session_state[_k] = st.session_state[_k]


# Modo presentación: cada paso del guion con lo que indican sus corchetes (pestaña, sección, filtros y simulador)
SIM_OFF = {"sim_red": False, "sim_tra": False, "sim_rea": False, "sim_red_pct": 30, "sim_tra_pct": 50, "mapa_vista": "Región"}
PRES = [   # recorrido lineal: solo 3 cambios de pestaña; dentro de cada pestaña se baja en orden
    dict(exp="Jaime", tit="01 · El iceberg", tab="Historia", ancla="hx-01"),
    dict(exp="Aldahir", tit="02 · Situación actual", tab="Diagnóstico", ancla="sa-kpis", filtros="reset"),
    dict(exp="Aldahir", tit="03 · Tendencia", tab="Diagnóstico", ancla="sa-tendencia"),
    dict(exp="Aldahir", tit="04 · ¿Dónde está el problema?", tab="Diagnóstico", ancla="sa-regional"),
    dict(exp="Aldahir", tit="05 · ¿Qué se está atorando? · Calzado", tab="Diagnóstico", ancla="sa-categorias", filtros={"f_cat": "Calzado"}),
    dict(exp="Aldahir", tit="05 · Lo que se atora, se queda", tab="Diagnóstico", ancla="sa-cumplimiento", filtros="reset"),
    dict(exp="Jaime", tit="06 · El reloj · pronóstico y matriz", tab="Plan de acción", ancla="plan-reloj", sim=SIM_OFF),
    dict(exp="Jaime", tit="06 · Compartimentos a 3 meses", tab="Plan de acción", ancla="plan-reloj-barco"),
    dict(exp="Samuel", tit="07 · Nuestra solución: Olympic", tab="Plan de acción", ancla="plan-olympic"),
    dict(exp="Samuel", tit="07 · Botas P107 · Sureste", tab="Plan de acción", ancla="plan-p107-danu", p107="Sureste"),
    dict(exp="Samuel", tit="07 · Botas P107 · Ciudad de México", tab="Plan de acción", ancla="plan-p107-danu", p107="Ciudad de México"),
    dict(exp="Samuel", tit="07 · Botas P107 · Bajío", tab="Plan de acción", ancla="plan-p107-danu", p107="Bajío"),
    dict(exp="Samuel", tit="07 · Es para ti, Danu", tab="Plan de acción", ancla="plan-p107-danu"),
    dict(exp="Samuel", tit="07 · Simulador de decisiones", tab="Plan de acción", ancla="plan-simulador", filtros="reset", sim=SIM_OFF),
    dict(exp="Samuel", tit="Escenario 1 · Transferir", tab="Plan de acción", ancla="plan-simulador",
         sim={**SIM_OFF, "sim_tra": True, "sim_tra_pct": 50}),
    dict(exp="Samuel", tit="Escenario 2 · Reducción al 30 %", tab="Plan de acción", ancla="plan-simulador",
         sim={**SIM_OFF, "sim_red": True, "sim_red_pct": 30}),
    dict(exp="Samuel", tit="Escenario 3 · Reducción al 50 %", tab="Plan de acción", ancla="plan-simulador",
         sim={**SIM_OFF, "sim_red": True, "sim_red_pct": 50}),
    dict(exp="Samuel", tit="Recomendaciones", tab="Plan de acción", ancla="plan-impacto"),
    dict(exp="Jaime", tit="08 · El impacto del plan", tab="Plan de acción", ancla="plan-impacto"),
    dict(exp="Jaime", tit="09 · Una nueva forma de navegar", tab="Historia", ancla="hx-09"),
]


def pres_ir(i: int):
    """Va al paso i del guion: aplica filtros/simulador indicados, cambia de pestaña y baja a la sección."""
    i = max(0, min(i, len(PRES) - 1))
    paso = PRES[i]
    st.session_state["pres_i"] = i
    st.session_state.pop("_nav", None)                  # en presentación se usa su propia barra
    if paso.get("filtros") == "reset":
        limpiar_filtros()
    elif isinstance(paso.get("filtros"), dict):
        limpiar_filtros()
        st.session_state.update(paso["filtros"])
    for k, v in paso.get("sim", {}).items():
        st.session_state[k] = v
    if paso.get("p107"):
        st.session_state["p107_reg"] = paso["p107"]
    st.session_state["pestana"] = paso["tab"]
    st.session_state["_scroll"] = paso["ancla"]
    st.session_state["_scroll_n"] = st.session_state.get("_scroll_n", 0) + 1


def pres_salir():
    st.session_state.pop("pres_i", None)


def barra_presentacion():
    """Barra fija de la presentación: anterior · expositor y escena · siguiente (también con ← → / PgUp PgDn)."""
    i = st.session_state.get("pres_i")
    if i is None:
        return
    paso = PRES[i]
    with st.container(key="presbar", horizontal=True, vertical_alignment="center", width="content"):
        st.button("◀", on_click=pres_ir, args=(i - 1,), key="pres_ant", disabled=i == 0)
        st.html(f'<span style="font-family:Segoe UI,Inter,sans-serif;font-size:11px;color:#8A96A3;white-space:nowrap;">{i + 1}/{len(PRES)}</span>')
        st.button("▶", on_click=pres_ir, args=(i + 1,), key="pres_sig", disabled=i + 1 >= len(PRES))
        st.button("✕", on_click=pres_salir, key="pres_salir")
    componentes.html("""<script>
      const w = window.parent;
      if (!w.__olympicTeclas) {
        w.__olympicTeclas = true;
        w.document.addEventListener('keydown', (e) => {
          const t = (e.target && e.target.tagName) || '';
          if (['INPUT', 'TEXTAREA', 'SELECT'].includes(t)) return;
          const sig = ['ArrowRight', 'PageDown'].includes(e.key), ant = ['ArrowLeft', 'PageUp'].includes(e.key);
          if (!sig && !ant) return;
          const b = w.document.querySelector(sig ? '.st-key-pres_sig button' : '.st-key-pres_ant button');
          if (b && !b.disabled) { e.preventDefault(); b.click(); }
        });
      }
    </script>""", height=0)


def ir_a(pid: str):
    """Cambia de pestaña y baja a la sección del paso (callback de botón: no recarga la página)."""
    _, _, pestana, ancla_, escena_ = PASO[pid]
    st.session_state["pestana"] = pestana
    st.session_state["_scroll"] = ancla_
    st.session_state["_scroll_n"] = st.session_state.get("_scroll_n", 0) + 1
    if pestana == "Historia":
        st.session_state.pop("_nav", None)
    else:
        st.session_state["_nav"] = pid
    if pid == "p107":                                   # el ejemplo del guion: el producto P107 (Botas) en el Sureste
        st.session_state["q_prod"], st.session_state["q_reg"] = nombre_p107(), "Sureste"


def nombre_p107() -> str:
    """Nombre con el que aparece el producto 107 en la base (en la data de Danu: 'Botas · P107')."""
    m = dp.loc[dp["product_id"] == 107, "Producto"]
    return m.iat[0] if len(m) else "Botas · P107"


def volver_historia():
    pid = st.session_state.pop("_nav", None)
    st.session_state["pestana"] = "Historia"
    st.session_state["_scroll"] = PASO[pid][4] if pid else "hx-01"
    st.session_state["_scroll_n"] = st.session_state.get("_scroll_n", 0) + 1


def siguiente_paso():
    pid = st.session_state.get("_nav")
    ids = [p_[0] for p_ in PASOS]
    if pid in ids and ids.index(pid) + 1 < len(ids):
        ir_a(ids[ids.index(pid) + 1])


def boton_paso(pid: str, texto: str | None = None, clave: str | None = None, principal: bool = True):
    """Botón de la Historia que lleva a la visualización que respalda la escena."""
    _, etq, pestana, _, _ = PASO[pid]
    st.button(texto or f"Ver en el tablero → {pestana} · {etq.split(' · ', 1)[-1]}", on_click=ir_a, args=(pid,),
              key=f"btnpaso_{clave or pid}", type="primary" if principal else "secondary")


def barra_navegacion():
    """Barra flotante: volver a la escena de la Historia de donde se vino, o avanzar al siguiente paso del guion."""
    pid = st.session_state.get("_nav")
    if not pid or st.session_state.get("pestana") == "Historia" or st.session_state.get("pres_i") is not None:
        return
    ids = [p_[0] for p_ in PASOS]
    sig = PASOS[ids.index(pid) + 1] if ids.index(pid) + 1 < len(ids) else None
    with st.container(key="navbar", horizontal=True, vertical_alignment="center", width="content"):
        st.button(f"← Volver a la Historia · {ESCENAS.get(PASO[pid][4], '')}", on_click=volver_historia, key="nav_volver")
        if sig:
            st.button(f"Siguiente · {sig[1]} →", on_click=siguiente_paso, key="nav_sig", type="primary")
        st.button("✕", on_click=lambda: st.session_state.pop("_nav", None), key="nav_cerrar", help="Ocultar esta barra")


def bajar_a_ancla():
    """Después de navegar, baja hasta la sección destino (el ancla es invisible)."""
    destino = st.session_state.pop("_scroll", None)
    if not destino:
        return
    componentes.html(f"""<script>
      // {st.session_state.get("_scroll_n", 0)}
      const id = {destino!r}; let n = 0;
      const ir = () => {{
        const d = window.parent.document;
        const el = d.querySelector('.st-key-ancla_' + id) || d.getElementById(id);
        if (el) {{ el.scrollIntoView({{behavior: 'smooth', block: 'start'}}); }}
        else if (n++ < 80) {{ setTimeout(ir, 150); }}
      }};
      setTimeout(ir, 350);
    </script>""", height=0)


# ──────────────────────────────────────────────────────────────────────────────
# Encabezado, filtros y carga
# ──────────────────────────────────────────────────────────────────────────────
if not ARCHIVO.exists():
    st.error(f"No se encontró {ARCHIVO.name}. Colócalo en la misma carpeta que app.py.")
    st.stop()

logo_danu = ""
if LOGO_DANU.exists():
    b64 = base64.b64encode(LOGO_DANU.read_bytes()).decode()
    logo_danu = (f'<span style="width:1px;height:36px;background:rgba(255,255,255,.22);"></span>'
                 f'<img src="data:image/png;base64,{b64}" alt="danu analítica" style="height:34px;">')

st.html(f"""
<div style="padding:10px 20px;border-radius:12px;background:{NAVY};color:#FFFFFF;display:flex;align-items:center;justify-content:space-between;font-family:'Segoe UI',Inter,sans-serif;">
  <div style="display:flex;align-items:center;gap:18px;">
    <div style="display:flex;align-items:center;gap:10px;">
      {svg_img(LOGO_NEXXUS, 30, 30)}
      <div style="display:flex;flex-direction:column;line-height:1;"><span style="font-size:17px;font-weight:700;">nexxus</span>
        <span style="font-size:8px;font-weight:600;letter-spacing:.32em;color:#A9C4E4;margin-top:3px;">CONSULTING</span></div>
    </div>
    <span style="width:1px;height:36px;background:rgba(255,255,255,.22);"></span>
    <div style="display:flex;flex-direction:column;gap:3px;">
      <span style="font-size:10px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:#A9C4E4;">Tablero de inventario</span>
      <span style="font-size:19px;font-weight:700;">Movimiento de Inventario - DanuStore</span>
    </div>
  </div>
  <div style="display:flex;align-items:center;gap:18px;">{logo_danu}</div>
</div>""")

datos = cargar_datos(ARCHIVO)
with st.spinner("Preparando el modelo de pronóstico…"):
    dp, CORTES, CORTES_DEM = entrenar_y_pronosticar(datos)
    ACIERTO = exactitud_modelo(dp)                          # % de aciertos en datos no vistos

REGIONES = sorted(dp["Región"].unique())


def orden_producto(nombre: str):
    sub, num = nombre.split(" · P")
    return sub, int(num)


# Enlaces ↗ de la Historia: ?pestana=…&reg=…&cat=…&prod=…&qreg=… (se aplican al abrir la sesión)
if "qp_ok" not in st.session_state:
    st.session_state["qp_ok"] = True
    _validos = {"reg": ("f_reg", REGIONES), "cat": ("f_cat", ORDEN_CATEGORIA),
                "prod": ("q_prod", list(dp["Producto"].unique())), "qreg": ("q_reg", REGIONES)}
    for _p, (_k, _ok) in _validos.items():
        if st.query_params.get(_p) in _ok:
            st.session_state[_k] = st.query_params.get(_p)


def limpiar_filtros():
    for k in ("f_reg", "f_prod", "f_cat", "f_sub"):
        st.session_state[k] = "Todas" if k != "f_prod" else "Todos"
    st.session_state["f_fechas"] = (date(2024, 1, 1), date(2025, 12, 31))


with st.sidebar:
    st.html(f'<div style="font-family:Segoe UI,Inter,sans-serif;font-size:16px;font-weight:700;color:{NAVY};margin-bottom:2px;">Filtros</div>'
            f'<div style="font-family:Segoe UI,Inter,sans-serif;font-size:12px;color:{GRIS};">Aplican a todas las pestañas, excepto Historia</div>')
    f_reg = st.selectbox("Región", ["Todas"] + REGIONES, key="f_reg")
    f_cat = st.selectbox("Categoría", ["Todas"] + ORDEN_CATEGORIA, key="f_cat")
    base_sub = dp if f_cat == "Todas" else dp[dp["Categoría"] == f_cat]
    f_sub = st.selectbox("Subcategoría", ["Todas"] + sorted(base_sub["Subcategoría"].unique()), key="f_sub")
    base_prod = base_sub if f_sub == "Todas" else base_sub[base_sub["Subcategoría"] == f_sub]
    f_prod = st.selectbox("Producto", ["Todos"] + sorted(base_prod["Producto"].unique(), key=orden_producto), key="f_prod")
    fechas = st.date_input("Rango de fechas", value=(date(2024, 1, 1), date(2025, 12, 31)), min_value=date(2024, 1, 1),
                           max_value=date(2025, 12, 31), format="DD/MM/YYYY", key="f_fechas")
    st.button("Limpiar filtros", on_click=limpiar_filtros, width="stretch")
    if st.session_state.get("pres_i") is None:
        st.button("▶ Iniciar presentación", on_click=pres_ir, args=(0,), key="pres_iniciar_lat", width="stretch")

ini, fin = fechas if isinstance(fechas, tuple) and len(fechas) == 2 else (date(2024, 1, 1), date(2025, 12, 31))
T0, T1 = (ini.year - 2024) * 12 + ini.month - 1, (fin.year - 2024) * 12 + fin.month - 1

mask = pd.Series(True, index=dp.index)
if f_reg != "Todas": mask &= dp["Región"] == f_reg
if f_cat != "Todas": mask &= dp["Categoría"] == f_cat
if f_sub != "Todas": mask &= dp["Subcategoría"] == f_sub
if f_prod != "Todos": mask &= dp["Producto"] == f_prod
dims = dp[mask]                                         # filtros de dimensión (sin fecha)
mask_sr = pd.Series(True, index=dp.index)               # mismos filtros sin la región (para comparar regiones)
if f_cat != "Todas": mask_sr &= dp["Categoría"] == f_cat
if f_sub != "Todas": mask_sr &= dp["Subcategoría"] == f_sub
if f_prod != "Todos": mask_sr &= dp["Producto"] == f_prod
dims_sin_reg = dp[mask_sr]
dims_sin_cat = dp[dp["Región"] == f_reg] if f_reg != "Todas" else dp   # solo región: para comparar todas las subcategorías
PRODUCTOS_OK = sorted(dims["Producto"].unique(), key=orden_producto)
REGIONES_OK = sorted(dims["Región"].unique())
MESES_OK = list(range(T0, T1 + 1))


@st.cache_data
def destinos(_d: pd.DataFrame, t: int) -> dict:
    """Destino de transferencia: misma pieza en otra región con nivel Bajo pronosticado,
    priorizando la que necesita reabastecer y luego la de menor cobertura."""
    m = _d[(_d["t"] == t) & (_d["nivel_pred"] == 0)].copy()
    m["prio"] = (m["accion"] != 2).astype(int)
    m = m.sort_values(["product_id", "prio", "Dias_Cobertura_Inventario"])
    return {pid: list(g["Región"]) for pid, g in m.groupby("product_id")}


def texto_accion(fila, dest_map) -> str:
    if fila["accion"] != 1:
        return ACCIONES[fila["accion"]]
    opciones = [r for r in dest_map.get(fila["product_id"], []) if r != fila["Región"]]
    return f"Transferir a {opciones[0]}" if opciones else "Liquidar (sin región destino)"


# ──────────────────────────────────────────────────────────────────────────────
# Historia: pestaña de presentación (scroll de arriba a abajo; usa sus propios filtros)
# ──────────────────────────────────────────────────────────────────────────────
T_HIST = 23                                                # Dic 2025: último mes con datos
ORDEN_BARCO = ["Ciudad de México", "ZM Monterrey", "ZM Guadalajara", "Bajío", "Noroeste", "Sur", "Sureste"]   # popa → proa
CORTO = {"Ciudad de México": "CDMX", "ZM Monterrey": "Monterrey", "ZM Guadalajara": "Guadalajara"}
AGUA = "#3B74B8"
FUENTE_SVG = "Segoe UI, Helvetica, Arial, sans-serif"


def img_svg(svg: str, max_w: str = "100%") -> str:
    """SVG como imagen que se ajusta al ancho del contenedor."""
    b64 = base64.b64encode(svg.encode()).decode()
    return f'<img src="data:image/svg+xml;base64,{b64}" alt="" style="display:block;width:100%;max-width:{max_w};height:auto;">'


def liga(pestana: str, ancla_: str, etiqueta: str, **filtros) -> str:
    """Antes: enlace que abría otra pestaña (perdía filtros y simulador). La navegación ahora es con botones (boton_paso)."""
    return ""


def en_riesgo(x: pd.DataFrame, col: str = "nivel_obs") -> float:
    """% del valor del inventario en nivel Alto o Crítico."""
    v = x["valor_inv"].sum()
    return x.loc[x[col] >= 2, "valor_inv"].sum() / v * 100 if v else 0.0


def sub_dp(reg: str = "Todas", cat: str = "Todas") -> pd.DataFrame:
    m = dp
    if reg != "Todas":
        m = m[m["Región"] == reg]
    if cat != "Todas":
        m = m[m["Categoría"] == cat]
    return m


def restablecer(*claves):
    for k in claves:
        st.session_state[k] = "Todas"


def barra_filtros(escena_: str, reg: bool = True, cat: bool = True):
    """Filtros propios de una escena de la Historia (arrancan en 'Todas' para que cuadren con el guion)."""
    claves = ([f"{escena_}_reg"] if reg else []) + ([f"{escena_}_cat"] if cat else [])
    cols = st.columns([1, 1, .55, 2.45] if reg and cat else [1, .55, 3.45], vertical_alignment="bottom")
    i, out = 0, {}
    if reg:
        out["reg"] = cols[i].selectbox("Región", ["Todas"] + REGIONES, key=f"{escena_}_reg"); i += 1
    if cat:
        out["cat"] = cols[i].selectbox("Categoría", ["Todas"] + ORDEN_CATEGORIA, key=f"{escena_}_cat"); i += 1
    cols[i].button("Restablecer", key=f"{escena_}_rst", on_click=restablecer, args=claves, width="stretch")
    return out.get("reg", "Todas"), out.get("cat", "Todas")


@st.cache_data(show_spinner=False)
def datos_historia(_d: pd.DataFrame, t: int) -> dict:
    """Cifras de la historia con todo DanuStore (sin filtros), calculadas de la base."""
    h = {}
    hoy, prev = _d[_d["t"] == t], _d[_d["t"] == t - 12]
    a_ant, a_act, dos = _d[_d["t"].between(t - 23, t - 12)], _d[_d["t"].between(t - 11, t)], _d[_d["t"].between(t - 23, t)]
    h["ventas_crec"] = (a_act["sales_amount"].sum() / a_ant["sales_amount"].sum() - 1) * 100
    h["cumpl"] = dos["units_sold"].sum() / dos["units_expected"].sum() * 100
    h["uds_crec"] = (a_act["units_sold"].sum() / a_ant["units_sold"].sum() - 1) * 100
    h["inv"] = hoy["valor_inv"].sum()
    h["inv_crec"] = (h["inv"] / prev["valor_inv"].sum() - 1) * 100
    h["alto_hoy"] = en_riesgo(hoy)
    h["acierto"] = ACIERTO
    h["riesgo_hoy"] = hoy.loc[hoy["nivel_obs"] >= 2, "valor_inv"].sum()
    h["riesgo_mar"] = hoy.loc[hoy["nivel_pred"] >= 2, "valor_inv"].sum()
    h["sano_hoy"], h["sano_mar"] = pct_sano(hoy), pct_sano_futuro(hoy, "meses_fut")
    h["n_total"] = len(hoy)
    h["acciones"] = [(int((hoy["accion"] == a).sum()), hoy.loc[hoy["accion"] == a, "valor_inv"].sum()) for a in range(4)]
    riesgo = hoy[hoy["nivel_pred"] >= 2].sort_values("valor_inv", ascending=False)
    h["n_mitad"] = int((riesgo["valor_inv"].cumsum() < riesgo["valor_inv"].sum() / 2).sum() + 1)
    dm = destinos(_d, t)
    bota = hoy[hoy["product_id"] == 107].set_index("Región")
    h["bota"] = [(r, int(bota.loc[r, "nivel_pred"]), bota.loc[r, f"p_{NIVELES[int(bota.loc[r, 'nivel_pred'])]}"],
                  texto_accion(dict(bota.loc[r]) | {"Región": r}, dm), int(bota.loc[r, "accion"]))
                 for r in ["Sureste", "Ciudad de México", "Bajío"] if r in bota.index]
    return h


@st.cache_data(show_spinner=False)
def escenario_historia(esc: str, red: float):
    """Escenario del simulador: siempre sobre todo DanuStore (las transferencias cruzan regiones); se filtra después."""
    base = dp[dp["t"] == T_HIST].copy()
    aplicar = {"Sin acciones": set(), "Transferir": {1}, "Reducir compras": {0}}[esc]
    con, val_tras, val_sin = simular(base, destinos(dp, T_HIST), aplicar, red, .50)
    base["meses_con"] = con
    base["nivel_con"] = base["nivel_pred"] if esc == "Sin acciones" else pd.cut(base["meses_con"], [-np.inf, *CORTES, np.inf], labels=False).astype(int)
    return base, val_tras, val_sin


def barco_svg(pcts: dict, previo: dict | None = None, resaltar: str | None = None, detalle: dict | None = None,
              info: dict | None = None, max_w: str = "100%") -> str:
    """El barco: un compartimento por región; el agua es el % del valor del inventario en Alto o Crítico."""
    top, bot, xa, xb = 78, 250, 30, 1090
    casco = f"M{xa},{top} L{xb},{top} L1005,{bot} L92,{bot} C58,{bot} 40,218 {xa},{top} Z"
    w = (xb - xa) / len(ORDEN_BARCO)
    alto_svg = 350 if detalle else 330
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 {alto_svg}" font-family="{FUENTE_SVG}">',
         f'<defs><clipPath id="c"><path d="{casco}"/></clipPath></defs>']
    for x in (395, 505, 615, 725):                                                          # chimeneas
        p.append(f'<path d="M{x},{top} L{x + 6},{top - 46} L{x + 40},{top - 46} L{x + 34},{top} Z" fill="#D5DCE4"/>'
                 f'<rect x="{x + 6}" y="{top - 46}" width="34" height="8" fill="{NAVY}" opacity=".85"/>')
    p.append(f'<path d="{casco}" fill="#F4F6F9"/><g clip-path="url(#c)">')
    for i, r in enumerate(ORDEN_BARCO):
        x0, v = xa + i * w, pcts.get(r, 0)
        y = bot - v / 100 * (bot - top)
        p.append(f'<rect x="{x0:.1f}" y="{y:.1f}" width="{w:.1f}" height="{bot - y + 2:.1f}" fill="{AGUA}" opacity=".88"/>')
        if previo is not None and abs(previo.get(r, 0) - v) > 1:
            yp = bot - previo.get(r, 0) / 100 * (bot - top)
            p.append(f'<line x1="{x0 + 8:.1f}" x2="{x0 + w - 8:.1f}" y1="{yp:.1f}" y2="{yp:.1f}" stroke="#FFFFFF" stroke-width="2" stroke-dasharray="6 5"/>')
        if r == resaltar:
            p.append(f'<rect x="{x0 + 2:.1f}" y="{top + 2}" width="{w - 4:.1f}" height="{bot - top - 4}" fill="none" stroke="{COL_NIVEL[2]}" stroke-width="5"/>')
    for i in range(1, len(ORDEN_BARCO)):                                                    # mamparos
        p.append(f'<line x1="{xa + i * w:.1f}" x2="{xa + i * w:.1f}" y1="{top}" y2="{bot}" stroke="{NAVY}" stroke-width="1.6" opacity=".55"/>')
    p.append(f'</g><path d="{casco}" fill="none" stroke="{NAVY}" stroke-width="3"/>')
    for i, r in enumerate(ORDEN_BARCO):                                                     # etiquetas
        cx, v = xa + (i + .5) * w, pcts.get(r, 0)
        color = COL_NIVEL[2] if r == resaltar else TINTA
        p.append(f'<text x="{cx:.1f}" y="284" text-anchor="middle" font-size="16" fill="{GRIS}">{esc(CORTO.get(r, r))}</text>'
                 f'<text x="{cx:.1f}" y="314" text-anchor="middle" font-size="24" font-weight="700" fill="{color}">{v:.0f}%</text>')
        if detalle and r in detalle:
            p.append(f'<text x="{cx:.1f}" y="340" text-anchor="middle" font-size="15" fill="#8A96A3">{esc(detalle[r])}</text>')
    p.append("</svg>")
    if not info:
        return img_svg("".join(p), max_w)
    zonas = "".join(                                                                         # una zona transparente por región
        f'<div class="bz{" bz-ini" if i == 0 else " bz-fin" if i == len(ORDEN_BARCO) - 1 else ""}" '
        f'style="left:{(xa + i * w) / 1120 * 100:.2f}%;width:{w / 1120 * 100:.2f}%;top:{top / alto_svg * 100:.1f}%;height:{(alto_svg - top) / alto_svg * 100:.1f}%;">'
        f'<div class="bz-tip">{info[r]}</div></div>' for i, r in enumerate(ORDEN_BARCO) if r in info)
    return f'<div class="bz-wrap" style="width:100%;max-width:{max_w};margin:0 auto;">{img_svg("".join(p))}{zonas}</div>'


def resumen_regiones(base: pd.DataFrame, con_acc: bool) -> pd.DataFrame:
    """Por región: % y $ en riesgo, cobertura (ponderada por valor) y nivel; hoy, en 3 meses sin acciones y con acciones.
    Usa las mismas columnas del modelo y del simulador (nivel_obs, nivel_pred, nivel_con, meses_inv, meses_fut, meses_con)."""
    filas = {}
    for r, g in base.groupby("Región"):
        v = g["valor_inv"]
        d = {}
        for k, (niv, cob) in enumerate([("nivel_obs", "meses_inv"), ("nivel_pred", "meses_fut"), ("nivel_con", "meses_con")]):
            if k == 2 and not con_acc:
                niv, cob = "nivel_pred", "meses_fut"
            d[f"pct{k}"] = en_riesgo(g, niv)
            d[f"val{k}"] = g.loc[g[niv] >= 2, "valor_inv"].sum()
            d[f"cob{k}"] = (g[cob] * v).sum() / v.sum() if v.sum() else 0.0
            d[f"niv{k}"] = int(pd.cut([d[f"cob{k}"]], [-np.inf, *CORTES, np.inf], labels=False)[0])
        filas[r] = d
    return pd.DataFrame.from_dict(filas, orient="index")


def tips_barco(res: pd.DataFrame, con_acc: bool) -> dict:
    """Texto del tooltip de cada compartimento: hoy, sin acciones, con acciones (si aplica) y su variación."""
    def var_txt(a, b, fmt):
        if abs(b - a) < 1e-9:
            return '<span style="color:#8A96A3;">sin cambio</span>'
        c = "#1E7A47" if b < a else "#B03A2E"
        rel = f" ({(b / a - 1) * 100:+.0f}%)" if a else ""
        return f'<b style="color:{c};">{fmt(b - a)}{rel}</b>'
    out = {}
    for r, x in res.iterrows():
        cols = ["Hoy", "Sin acciones"] + (["Con acciones"] if con_acc else [])
        ks = [0, 1] + ([2] if con_acc else [])
        fila = lambda nom, f: f'<tr><td>{nom}</td>' + "".join(f"<td>{f(k)}</td>" for k in ks) + "</tr>"
        ref, fin = (1, 2) if con_acc else (0, 1)
        etq_var = "Con acciones vs sin acciones" if con_acc else "Marzo vs hoy"
        out[r] = (f'<div style="font-size:13px;font-weight:800;color:{NAVY};">{esc(r)}</div>'
                  f'<div style="color:{GRIS};">Nivel de riesgo: <b style="color:{COL_NIVEL[int(x[f"niv{fin}"])]};">{NIVELES[int(x[f"niv{fin}"])]}</b></div>'
                  f'<table><tr><th></th>' + "".join(f"<th>{c}</th>" for c in cols) + "</tr>"
                  + fila("% en riesgo", lambda k: f'{x[f"pct{k}"]:.0f}%')
                  + fila("$ en riesgo", lambda k: dinero(x[f"val{k}"]))
                  + fila("Cobertura", lambda k: f'{x[f"cob{k}"]:.1f} m')
                  + fila("Nivel", lambda k: f'<span style="color:{COL_NIVEL[int(x[f"niv{k}"])]};font-weight:700;">{NIVELES[int(x[f"niv{k}"])]}</span>')
                  + '</table>'
                  f'<div style="margin-top:6px;padding-top:6px;border-top:1px solid #EEF1F4;color:{GRIS};">{etq_var}: '
                  f'{var_txt(x[f"pct{ref}"], x[f"pct{fin}"], lambda d: f"{d:+.0f} pts")} en riesgo · '
                  f'{var_txt(x[f"val{ref}"], x[f"val{fin}"], lambda d: ("+" if d >= 0 else "−") + dinero(abs(d)))}</div>')
    return out


def base_escenario(m: pd.DataFrame, meses_con: pd.Series | None) -> pd.DataFrame:
    """Agrega al corte de un mes la cobertura y el nivel con acciones (si no hay acciones, igual al pronóstico)."""
    b = m.copy()
    b["meses_con"] = meses_con.reindex(b.index) if meses_con is not None else b["meses_fut"]
    b["nivel_con"] = pd.cut(b["meses_con"], [-np.inf, *CORTES, np.inf], labels=False).astype(int)
    return b


def compartimentos(m: pd.DataFrame, col: str = "nivel_obs") -> dict:
    return {r: en_riesgo(g, col) for r, g in m.groupby("Región")}


def cobertura_region(m: pd.DataFrame) -> dict:
    return (m.groupby("Región")["Dias_Cobertura_Inventario"].median() / 30.4).to_dict()


ICEBERG_CLARO = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 400" font-family="{FUENTE_SVG}">'
                 '<rect x="0" y="120" width="440" height="280" fill="#EEF3F9"/>'
                 '<polygon points="96,120 344,120 392,206 316,330 150,318 62,214" fill="#D6E3F2" stroke="#9DB8D9" stroke-width="1.5"/>'
                 f'<polygon points="168,120 206,50 232,76 256,56 290,120" fill="#FFFFFF" stroke="{NAVY}" stroke-width="2"/>'
                 '<line x1="0" x2="440" y1="120" y2="120" stroke="#3B74B8" stroke-width="2" stroke-dasharray="8 6"/>'
                 f'<text x="304" y="62" font-size="17" font-weight="700" fill="{NAVY}">Ventas</text>'
                 '<text x="304" y="84" font-size="14" fill="#5B6673">lo que se ve</text>'
                 f'<text x="150" y="222" font-size="17" font-weight="700" fill="{NAVY}">Inventario</text>'
                 '<text x="150" y="244" font-size="14" fill="#5B6673">lo que no se ve</text></svg>')

TITANIC_LINEA = [("11:40 p.m.", "Choca con el iceberg", "#A9C4E4"),
                 ("12:45 a.m.", "Baja el primer bote, medio vacío", "#A9C4E4"),
                 ("2:20 a.m.", "Se hunde", "#FFFFFF")]


def escena(etiqueta: str, titulo: str, cuerpo: str, oscura: bool = False, alto: str = "84vh") -> str:
    return (f'<section class="hx{" hx-dark" if oscura else ""}" style="min-height:{alto};">'
            f'<span class="hx-et">{etiqueta}</span><h2 class="hx-h">{titulo}</h2>{cuerpo}</section>')


def cab_escena(etiqueta: str, titulo: str, sub: str = "") -> str:
    """Encabezado de una escena con controles (va dentro de un contenedor con su propio estilo)."""
    return (f'<span class="hx-et">{etiqueta}</span><h2 class="hx-h" style="margin-top:12px;">{titulo}</h2>'
            + (f'<span class="hx-sub" style="display:block;margin-top:10px;font-size:15px;">{sub}</span>' if sub else ""))


def dato(valor: str, texto: str, color: str = NAVY, tam: int = 56, link: str = "") -> str:
    return (f'<div class="hx-dato"><span class="hx-num" style="color:{color};font-size:{tam}px;">{valor}</span>'
            f'<span class="hx-sub">{texto}</span>{link}</div>')


def kpi_hist(titulo: str, valor: str, color: str, sub: str, link: str) -> str:
    return (f'<div class="hx-card" style="justify-content:space-between;"><span class="hx-card-t">{titulo}</span>'
            f'<span class="hx-num" style="font-size:48px;color:{color};">{valor}</span>'
            f'<span class="hx-sub">{sub}</span>{link}</div>')


def medidor_sano(hoy: float, mar: float) -> str:
    """Hoy → marzo (sin acciones) sobre una barra 0–100 % con la meta."""
    tick = lambda v, c: f'<div style="position:absolute;left:{v}%;top:16px;width:3px;height:24px;background:{c};transform:translateX(-50%);border-radius:2px;"></div>'
    etq = lambda v, c, txt, y: (f'<div style="position:absolute;left:{v}%;top:{y}px;transform:translateX(-50%);font-size:12px;font-weight:700;'
                                f'color:{c};white-space:nowrap;">{txt}</div>')
    c_mar = COL_NIVEL[3] if mar < hoy else "#1E7A47"
    return (f'<div style="display:flex;align-items:baseline;gap:12px;">'
            f'<span style="font-size:22px;font-weight:700;color:{GRIS};">{hoy:.1f}%</span><span style="font-size:22px;color:#B8C1CC;">→</span>'
            f'<span style="font-size:48px;font-weight:800;line-height:1;color:{c_mar};">{mar:.1f}%</span>'
            f'<span class="hx-sub">en marzo</span></div>'
            f'<div style="position:relative;height:62px;">'
            f'<div style="position:absolute;left:0;right:0;top:22px;height:12px;border-radius:6px;background:#EEF1F4;"></div>'
            f'<div style="position:absolute;left:0;width:{min(mar, 100)}%;top:22px;height:12px;border-radius:6px;background:{c_mar};"></div>'
            + tick(hoy, GRIS) + etq(hoy, GRIS, "Hoy", 0) + tick(META_SANO, "#1E7A47") + etq(META_SANO, "#1E7A47", f"Meta {META_SANO:.0f}%", 44)
            + '</div>')


def pendiente_svg(series: list, a_ant: int, a_act: int) -> str:
    """Pendiente año anterior → año actual, índice 100 = año anterior. series: [(nombre, v0, v1, texto0, texto1, color)]."""
    W, H, xa, xb, y0, y1 = 520, 300, 70, 300, 40, 250
    idx = [(n, 100.0, v1 / v0 * 100 if v0 else 100.0, t0, t1, c) for n, v0, v1, t0, t1, c in series]
    lo = min(min(i[2] for i in idx), 100) - 4
    hi = max(max(i[2] for i in idx), 100) + 4
    Y = lambda v: y1 - (v - lo) / (hi - lo) * (y1 - y0)
    f = "font-family=\"Segoe UI,Inter,Arial,sans-serif\""
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">',
         f'<line x1="{xa}" y1="{y0 - 14}" x2="{xa}" y2="{y1}" stroke="#E3E7ED" stroke-width="2"/>',
         f'<line x1="{xb}" y1="{y0 - 14}" x2="{xb}" y2="{y1}" stroke="#E3E7ED" stroke-width="2"/>',
         f'<line x1="{xa}" y1="{Y(100):.1f}" x2="{xb}" y2="{Y(100):.1f}" stroke="#C5CDD6" stroke-dasharray="4 5"/>',
         f'<text x="{xa}" y="{H - 14}" text-anchor="middle" font-size="16" font-weight="700" fill="#6B7785" {f}>{a_ant}</text>',
         f'<text x="{xb}" y="{H - 14}" text-anchor="middle" font-size="16" font-weight="700" fill="#6B7785" {f}>{a_act}</text>']
    ys = [Y(i[2]) for i in idx]
    if len(ys) == 2 and abs(ys[0] - ys[1]) < 46:             # separa etiquetas que se enciman
        m = (ys[0] + ys[1]) / 2; s_ = 1 if ys[0] >= ys[1] else -1
        ys = [m + 23 * s_, m - 23 * s_]
    for (n, a, b, t0, t1, c), yl in zip(idx, ys):
        d = b - 100
        p += [f'<line x1="{xa}" y1="{Y(a):.1f}" x2="{xb}" y2="{Y(b):.1f}" stroke="{c}" stroke-width="5" stroke-linecap="round"/>',
              f'<circle cx="{xa}" cy="{Y(a):.1f}" r="7" fill="{c}"/><circle cx="{xb}" cy="{Y(b):.1f}" r="7" fill="{c}"/>',
              f'<text x="{xb + 18}" y="{yl - 2:.1f}" font-size="26" font-weight="800" fill="{c}" {f}>{d:+.1f}%</text>',
              f'<text x="{xb + 18}" y="{yl + 18:.1f}" font-size="14" font-weight="600" fill="#3D4752" {f}>{html.escape(n)}</text>']
    return img_svg("".join(p) + "</svg>")


def tendencia_svg(s_ant: list, s_act: list, a_ant: int, a_act: int) -> str:
    """% del valor del inventario en Alto o Crítico por mes: año anterior (gris) contra año actual (rojo)."""
    W, H, x0, x1, y0, y1 = 1120, 360, 72, 930, 24, 296
    mx = max(s_ant + s_act)
    mn = min(s_ant + s_act)
    lo = max(0, int(mn // 10) * 10) if mx > 0 else 0
    hi = min(100, int(mx // 10) * 10 + 10) if mx > 0 else 10
    paso = 20 if hi - lo >= 60 else 10 if hi - lo >= 30 else 5
    X = lambda i: x0 + i * (x1 - x0) / 11
    Y = lambda v: y1 - (v - lo) / (hi - lo) * (y1 - y0)
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="{FUENTE_SVG}">']
    for v in range(lo, hi + 1, paso):
        p.append(f'<line x1="{x0}" x2="{x1}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="#EEF1F4" stroke-width="1"/>'
                 f'<text x="{x0 - 14}" y="{Y(v) + 6:.1f}" text-anchor="end" font-size="19" fill="#8A96A3">{v}%</text>')
    area = " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(s_act)) + " " + \
           " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in reversed(list(enumerate(s_ant))))
    p.append(f'<polygon points="{area}" fill="{COL_NIVEL[3]}" opacity=".10"/>')
    for s, c, w in ((s_ant, "#A3ADB8", 2.5), (s_act, COL_NIVEL[3], 3.5)):
        p.append(f'<polyline points="{" ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(s))}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>')
        p += [f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="4" fill="{c}"/>' for i, v in enumerate(s)]
    for i, m in enumerate(MESES):
        p.append(f'<text x="{X(i):.1f}" y="{y1 + 40}" text-anchor="middle" font-size="19" fill="#8A96A3">{m}</text>')
    sep = 0 if abs(Y(s_act[-1]) - Y(s_ant[-1])) > 26 else 14
    if mx <= 0:                                             # selección "seca": una sola etiqueta
        p.append(f'<text x="{X(11) + 14:.1f}" y="{Y(0) - 10:.1f}" font-size="22" font-weight="700" fill="#1E7A47">0%</text></svg>')
        return img_svg("".join(p))
    p.append(f'<text x="{X(11) + 14:.1f}" y="{Y(s_act[-1]) - 6 - sep:.1f}" font-size="22" font-weight="700" fill="{COL_NIVEL[3]}">{a_act}: {s_act[-1]:.0f}%</text>'
             f'<text x="{X(11) + 14:.1f}" y="{Y(s_ant[-1]) + 26 + sep:.1f}" font-size="22" font-weight="700" fill="#8A96A3">{a_ant}: {s_ant[-1]:.0f}%</text>')
    p.append("</svg>")
    return img_svg("".join(p))


@st.cache_data(show_spinner=False)
def serie_riesgo(reg: str, cat: str, t: int):
    """% en Alto/Crítico por mes, año anterior y año actual, para la región/categoría elegida."""
    m = sub_dp(reg, cat)
    s = m.groupby("t").apply(en_riesgo, include_groups=False)
    return s.loc[t - 23:t - 12].tolist(), s.loc[t - 11:t].tolist()


def impacto_html(hoy: tuple, mar: tuple, con: tuple, mes_hoy: str, mes_fut: str, tam: int = 40) -> str:
    """Hoy, sin actuar y con el plan: (inventario sano %, dinero en riesgo)."""
    cols = [("Hoy", mes_hoy, NAVY, False), ("Sin actuar", mes_fut, COL_NIVEL[3], False), ("Con el plan", mes_fut, "#1E7A47", True)]
    filas = [("Inventario sano", [f"{hoy[0]:.1f}%", f"{mar[0]:.1f}%", f"{con[0]:.1f}%"], f"meta {META_SANO:.0f}%"),
             ("Dinero en riesgo", [dinero(hoy[1]), dinero(mar[1]), dinero(con[1])], "Alto o Crítico")]
    cab = '<div></div>' + "".join(
        f'<div style="padding:14px 18px;border-radius:14px 14px 0 0;{"background:#EAF6EF;" if dest else ""}">'
        f'<div style="font-size:17px;font-weight:700;color:{c};">{t}</div><div class="hx-sub">{s}</div></div>' for t, s, c, dest in cols)
    cuerpo = ""
    for nom, vals, nota in filas:
        cuerpo += (f'<div style="padding:18px 0;border-top:1px solid #E3E7ED;"><div style="font-size:16px;font-weight:700;color:{TINTA};">{nom}</div>'
                   f'<div class="hx-sub">{nota}</div></div>')
        cuerpo += "".join(f'<div style="padding:18px;border-top:1px solid #E3E7ED;{"background:#EAF6EF;" if cols[k][3] else ""}">'
                          f'<span class="hx-num" style="font-size:{tam}px;color:{cols[k][2]};">{v}</span></div>' for k, v in enumerate(vals))
    return f'<div style="display:grid;grid-template-columns:1.1fr 1fr 1fr 1fr;font-family:\'Segoe UI\',Inter,sans-serif;">{cab}{cuerpo}</div>'


def impacto_plan(base_hoy: pd.DataFrame, t: int):
    """(sano, riesgo) hoy, en 3 meses sin actuar y con el plan (reducir 50 % las compras de los casos con exceso)."""
    todo = dp[dp["t"] == t].copy()
    todo["meses_con"], _, _ = simular(todo, destinos(dp, t), {0}, .50, .50)
    b = base_hoy.join(todo["meses_con"])
    nivel_con = pd.cut(b["meses_con"], [-np.inf, *CORTES, np.inf], labels=False)
    return ((pct_sano(b), b.loc[b["nivel_obs"] >= 2, "valor_inv"].sum()),
            (pct_sano_futuro(b, "meses_fut"), b.loc[b["nivel_pred"] >= 2, "valor_inv"].sum()),
            (pct_sano_futuro(b, "meses_con"), b.loc[nivel_con >= 2, "valor_inv"].sum()))


def resultado_simulador(esc_: str, base: pd.DataFrame, val_tras: float, val_sin: float, reg: str, cat: str) -> str:
    sano_hoy, sano_sin = pct_sano(base), pct_sano_futuro(base, "meses_fut")
    sano = sano_sin if esc_ == "Sin acciones" else pct_sano_futuro(base, "meses_con")
    riesgo_sin = base.loc[base["nivel_pred"] >= 2, "valor_inv"].sum()
    riesgo = base.loc[base["nivel_con"] >= 2, "valor_inv"].sum()
    ok = sano >= META_SANO
    c_sano = "#1E7A47" if ok else (COL_NIVEL[3] if sano < sano_hoy else NAVY)
    ref = "sin acciones" if esc_ == "Sin acciones" else f"sin acciones: {dinero(riesgo_sin)}"
    extra = ""
    if esc_ == "Transferir":
        extra = (f'<div class="hx-nota" style="border-left-color:{COL_ACCION[1]};">Se logran mover <b>{dinero(val_tras)}</b>; '
                 f'<b style="color:{COL_NIVEL[3]};">{dinero(val_sin)}</b> no tienen región con espacio (todo DanuStore).</div>')
    elif esc_ == "Reducir compras":
        extra = (f'<div class="hx-nota" style="border-left-color:{"#1E7A47" if ok else COL_ACCION[0]};">'
                 + ("<b>Meta alcanzada.</b>" if ok else "Aún no alcanza la meta: ese inventario sigue tardando más de 6 meses.") + '</div>')
    return (f'<div class="hx-card" style="min-height:520px;gap:6px;">'
            f'<span class="hx-et">Marzo 2026 · {esc(esc_.lower())}</span>'
            f'<span class="hx-sub" style="margin-top:10px;font-size:14px;">Inventario sano</span>'
            f'<span class="hx-num" style="font-size:60px;color:{c_sano};">{sano:.1f}%</span>'
            f'<span class="hx-sub" style="margin-bottom:10px;">Meta {META_SANO:.0f}% · hoy {sano_hoy:.1f}%</span>'
            f'<div style="padding:12px 0;border-top:1px solid #EEF1F4;display:flex;flex-direction:column;gap:3px;">'
            f'<span class="hx-sub">Dinero en riesgo</span><span><b style="font-size:24px;color:{TINTA};">{dinero(riesgo)}</b>'
            f'<span class="hx-sub">&nbsp; {ref}</span></span></div>{extra}'
            f'<div style="margin-top:auto;padding-top:12px;">{liga("Plan de acción", "plan-mapa", "Simulador", reg=reg, cat=cat)}</div></div>')


# ── Escenas con filtros (fragmentos: al mover un filtro solo se recalcula su escena) ──────────────────
@st.fragment
def escena_03():
    reg, cat = barra_filtros("h03")
    s_ant, s_act = serie_riesgo(reg, cat, T_HIST)
    peor = int(sum(b > a + .05 for a, b in zip(s_ant, s_act)))
    seco = max(s_ant + s_act) < .5
    lado = (f'<div class="hx-dato"><span class="hx-num" style="font-size:56px;color:{"#1E7A47" if seco else COL_NIVEL[3]};">{peor} de 12</span>'
            f'<span class="hx-sub">meses de 2025 con más inventario en riesgo que el mismo mes de 2024</span></div>'
            + (f'<span class="hx-sub" style="font-size:15px;">Esta selección no tiene inventario en riesgo: está seca.</span>' if seco else
               f'<span class="hx-sub" style="font-size:15px;">Promedio: <b>{np.mean(s_ant):.1f}%</b> en 2024 → <b style="color:{COL_NIVEL[3]};">{np.mean(s_act):.1f}%</b> en 2025</span>')
            + liga("Diagnóstico", "diag-anual", "Riesgo 2025 contra 2024", reg=reg, cat=cat))
    st.html(f'<div style="display:grid;grid-template-columns:2.4fr 1fr;gap:36px;align-items:center;">'
            f'<div>{tendencia_svg(s_ant, s_act, 2024, 2025)}<p class="hx-sub" style="margin:4px 0 0;">% del valor del inventario en nivel Alto o Crítico, por mes · '
            f'{esc(reg if reg != "Todas" else "todas las regiones")} · {esc(cat if cat != "Todas" else "todas las categorías").lower()}</p></div>'
            f'<div style="display:flex;flex-direction:column;gap:18px;">{lado}</div></div>')


@st.fragment
def escena_04():
    _, cat = barra_filtros("h04", reg=False)
    m = sub_dp("Todas", cat)
    hoy = m[m["t"] == T_HIST]
    cob = cobertura_region(hoy)
    riesgo_3 = hoy.loc[(hoy["nivel_obs"] >= 2) & hoy["Región"].isin(["Sureste", "Sur", "Noroeste"]), "valor_inv"].sum()
    st.html(f'<div>{barco_svg(compartimentos(hoy), detalle={r: f"{v:.0f} meses" for r, v in cob.items()})}'
            f'<p class="hx-sub" style="margin-top:6px;">Agua = % del valor del inventario de cada región en nivel Alto o Crítico · debajo, meses que le dura el inventario · Dic 2025 · '
            f'{esc(cat if cat != "Todas" else "todas las categorías").lower()}</p>'
            f'<div style="margin-top:6px;">{liga("Diagnóstico", "diag-compartimentos", "Compartimentos", cat=cat)}</div></div>'
            + '<div class="hx-fila">'
            + dato(f"{cob.get('Ciudad de México', 0):.0f}–{cob.get('ZM Monterrey', 0):.0f} meses", "le dura el inventario a CDMX y Monterrey, las que más venden", "#1E7A47", 44)
            + dato(f"{cob.get('Sureste', 0):.0f} meses", "le dura al Sureste", COL_NIVEL[3], 44)
            + dato(dinero(riesgo_3), "en riesgo entre Sureste, Sur y Noroeste", NAVY, 44,
                   liga("Diagnóstico", "diag-regiones", "Riesgo por región", cat=cat)) + '</div>'
            + '<p class="hx-frase">DanuStore no tiene un problema de demanda. <b>Tiene un problema de distribución.</b></p>')


@st.fragment
def escena_05():
    reg, _ = barra_filtros("h05", cat=False)
    m = sub_dp(reg, "Todas")
    hoy, act = m[m["t"] == T_HIST], m[m["t"].between(T_HIST - 11, T_HIST)]
    ventas = act.groupby("Subcategoría")["sales_amount"].sum().sort_values(ascending=False)
    riesgo = hoy.groupby("Subcategoría")["nivel_obs"].apply(lambda s: (s >= 2).mean() * 100)
    tarj = "".join(f'<div class="hx-card"><span class="hx-card-t">{esc(s)}</span>'
                   f'{dato(f"{riesgo.get(s, 0):.0f}%", "de sus combinaciones por región, en Alto o Crítico", COL_NIVEL[3] if riesgo.get(s, 0) >= 50 else NAVY, 52)}'
                   f'<span class="hx-sub">{dinero(ventas[s])} en ventas en 2025 · {"2.ª" if i else "1.ª"} que más vende</span>'
                   f'{liga("Diagnóstico", "diag-regiones", "Ventas por subcategoría", reg=reg)}</div>' for i, s in enumerate(ventas.index[:2]))
    cum = {k: g["units_sold"].sum() / g["units_expected"].sum() * 100 for k, g in hoy.groupby("nivel_obs") if g["units_expected"].sum()}
    barra = lambda k, n: (f'<div class="hx-barra" style="grid-template-columns:110px 1fr 56px;"><span>Nivel {n}</span><div>'
                          f'<i style="width:{cum.get(k, 0) / max(cum.values()) * 100:.0f}%;background:{COL_NIVEL[k]};"></i></div>'
                          f'<b style="color:{COL_NIVEL[k] if k == 3 else TINTA};">{f"{cum[k]:.0f}%" if k in cum else "—"}</b></div>')
    st.html(f'<div style="display:grid;grid-template-columns:1fr 1fr 1.3fr;gap:20px;">{tarj}'
            f'<div class="hx-card"><span class="hx-card-t">De lo esperado, se vende…</span>{barra(0, "Bajo")}{barra(3, "Crítico")}'
            f'<span class="hx-sub">según el nivel de sobrestock · Dic 2025</span>'
            f'<div style="margin-top:auto;">{liga("Diagnóstico", "diag-niveles", "Inventario por nivel", reg=reg)}</div></div></div>')


@st.fragment
def escena_06(h: dict):
    _, cat = barra_filtros("h06", reg=False)
    m = sub_dp("Todas", cat)
    hoy = m[m["t"] == T_HIST]
    b_hoy, b_mar = compartimentos(hoy), compartimentos(hoy, "nivel_pred")
    cambio = {r: b_mar.get(r, 0) - b_hoy.get(r, 0) for r in ORDEN_BARCO}
    peor = max(cambio, key=cambio.get)
    sube = cambio[peor] > 5
    chips = "".join(f'<span class="hx-chip" style="padding:6px 12px;font-size:13px;">{c}</span>' for c in ["Demanda esperada", "Precio", "Temporada", "Región", "Tipo de producto"])
    r_hoy, r_mar = hoy.loc[hoy["nivel_obs"] >= 2, "valor_inv"].sum(), hoy.loc[hoy["nivel_pred"] >= 2, "valor_inv"].sum()
    frase = (f'El siguiente compartimento en inundarse es <b style="color:{COL_NIVEL[2]};">{esc(CORTO.get(peor, peor))}</b>: '
             f'de {b_hoy.get(peor, 0):.0f}% hoy a {b_mar.get(peor, 0):.0f}% en marzo.') if sube else "Ningún compartimento empeora de forma importante en esta selección."
    st.html(f'<div style="display:flex;flex-wrap:wrap;align-items:center;gap:14px;padding:14px 18px;border-radius:12px;background:#F4F6F9;">'
            f'<span style="font-size:14px;font-weight:700;color:{NAVY};">Modelo de pronóstico</span><span class="hx-sub">considera</span>{chips}'
            f'<span style="flex-basis:100%;">{liga("Explorar", "exp-producto", "Pronóstico y probabilidad por producto")}</span></div>'
            f'<div style="display:grid;grid-template-columns:1.4fr 1fr;gap:22px;align-items:stretch;">'
            f'<div class="hx-card"><span class="hx-card-t">Inventario sano</span><span class="hx-sub">De cada $100 en inventario, cuántos se venden en 6 meses o menos</span>'
            f'{medidor_sano(pct_sano(hoy), pct_sano_futuro(hoy, "meses_fut"))}{liga("Resumen", "res-sano", "Inventario sano")}</div>'
            f'<div class="hx-card"><span class="hx-card-t">Dinero en riesgo</span>'
            f'{dato(dinero(r_mar), f"en marzo · hoy {dinero(r_hoy)}", COL_NIVEL[3], 52)}'
            f'<div style="margin-top:auto;">{liga("Resumen", "res-kpis", "En riesgo en 3 meses")}</div></div></div>'
            f'<div>{barco_svg(b_mar, b_hoy, peor if sube else None)}'
            f'<p class="hx-sub" style="margin-top:6px;">Pronóstico a marzo 2026 · línea punteada = nivel de hoy · {esc(cat if cat != "Todas" else "todas las categorías").lower()}</p>'
            f'{liga("Plan de acción", "plan-compartimentos", "Compartimentos en 3 meses", cat=cat)}</div>'
            f'<p class="hx-frase">{frase}</p>')


@st.fragment
def escena_07_simulador():
    reg, cat = barra_filtros("h07")
    a, b = st.columns([1.3, 1], vertical_alignment="bottom")
    esc_sel = a.segmented_control("Escenario", ["Sin acciones", "Transferir", "Reducir compras"], default="Sin acciones", key="h_esc") or "Sin acciones"
    red = b.slider("¿Cuánto comprar menos?", 0, 80, 30, 10, format="%d%%", key="h_red", disabled=esc_sel != "Reducir compras",
                   help="Baja el inventario esperado de los casos con acción 'Reducir compras'.") / 100
    base, val_tras, val_sin = escenario_historia(esc_sel, red)
    if reg != "Todas":
        base = base[base["Región"] == reg]
    if cat != "Todas":
        base = base[base["Categoría"] == cat]
    if base.empty:
        st.info("No hay datos para esta selección.")
        return
    con_acc = esc_sel != "Sin acciones"
    col = "Región" if reg == "Todas" else "Subcategoría"
    pts = puntos_agrupados(base, col, etiqueta_mes(T_HIST + 3), con_acc)
    fig, filas = grafica_movimiento(pts, etiqueta_mes(T_HIST), etiqueta_mes(T_HIST + 3), con_acc, alto=520)
    izq, der = st.columns([2.2, 1])
    if filas:
        izq.html(leyenda_movimiento(etiqueta_mes(T_HIST), etiqueta_mes(T_HIST + 3), con_acc))
    izq.plotly_chart(fig, width="stretch", key="h_mapa", config={"displayModeBar": False})
    der.html(resultado_simulador(esc_sel, base, val_tras, val_sin, reg, cat))


def ver_region_desde_historia():
    reg = st.session_state.get("hx_region")
    if reg:
        st.session_state["f_reg"] = reg
        ir_a("situacion")
        st.session_state["hx_region"] = None


def nav_escena(clave: str, pasos: list):
    """Fila de botones al pie de una escena: lleva a la sección del tablero que respalda lo que se cuenta."""
    with st.container(key=f"hxnav_{clave}", horizontal=True):
        for k, pid in enumerate(pasos):
            boton_paso(pid, clave=f"{clave}_{pid}", principal=k == 0)


def pestaña_historia():
    h = datos_historia(dp, T_HIST)
    st.html('<div class="hx-aviso">Presentación · DanuStore al cierre de Dic 2025 · cada escena tiene sus propios filtros · '
            '«Ver en el tablero» lleva a la gráfica que respalda la escena, sin perder filtros ni simulador</div>')

    if st.session_state.get("pres_i") is None:
        st.button("▶  Iniciar presentación · OLYMPIC, una nueva forma de navegar", on_click=pres_ir, args=(0,), key="pres_iniciar")
    # 01 · El iceberg (apertura)
    ancla("hx-01")
    linea = "".join(f'<div style="display:grid;grid-template-columns:18px 1fr;gap:16px;align-items:start;">'
                    f'<span style="width:14px;height:14px;border-radius:50%;margin-top:6px;background:{c};"></span>'
                    f'<div style="display:flex;flex-direction:column;gap:2px;"><span style="font-size:24px;font-weight:700;color:{c};">{hora}</span>'
                    f'<span style="font-size:16px;color:#C9D6E6;">{txt}</span></div></div>' for hora, txt, c in TITANIC_LINEA)
    st.html(f"""<section class="hx hx-dark" style="min-height:86vh;">
      <div style="display:grid;grid-template-columns:1.3fr 1fr;gap:56px;align-items:center;">
        <div style="display:flex;flex-direction:column;gap:22px;">
          <span class="hx-et">01 · El iceberg</span>
          <span style="font-size:15px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:#A9C4E4;">14 de abril de 1912</span>
          <h1 class="hx-h" style="font-size:50px;">Después del golpe, todo parecía estar bien.</h1>
          <p class="hx-p" style="color:#FFFFFF;font-weight:600;font-size:22px;">DanuStore ya chocó con su iceberg.</p>
        </div>
        <div style="display:flex;flex-direction:column;gap:30px;padding-left:28px;border-left:2px solid rgba(169,196,228,.35);">{linea}</div>
      </div>
      <span class="hx-baja">↓ Desliza para continuar</span></section>""")

    # 02 · Situación actual: el iceberg de DanuStore (2 × 2 KPIs + iceberg)
    ancla("hx-02")
    kpis = [kpi_hist("Ventas 2025", f"+{h['ventas_crec']:.1f}%", "#1E7A47", "contra 2024 · lo que se ve",
                     liga("Diagnóstico", "diag-kpis", "Ventas")),
            kpi_hist("Se vende", "1 de 6", COL_NIVEL[3], f"de lo que esperaba vender ({h['cumpl']:.0f}%) · piezas vendidas +{h['uds_crec']:.1f}% vs 2024",
                     liga("Diagnóstico", "diag-kpis", "Cumplimiento de venta")),
            kpi_hist("Inventario al cierre", dinero(h["inv"]), NAVY, f"▲ +{h['inv_crec']:.1f}% contra 2024",
                     liga("Diagnóstico", "diag-kpis", "Valor del inventario")),
            kpi_hist("En Alto o Crítico", f"{h['alto_hoy']:.0f}%", COL_NIVEL[3], f"del valor tardaría más de {CORTES[1]:.1f} meses en venderse",
                     liga("Diagnóstico", "diag-kpis", "Inventario en Alto y Crítico"))]
    st.html(escena("02 · Situación actual",
                   f"DanuStore tiene {dinero(h['inv'])} en bodega, y {h['alto_hoy']:.0f} de cada 100 pesos no se venderán pronto.",
                   f'<span class="hx-sub" style="font-size:20px;margin-top:-12px;">El iceberg: <b style="color:{COL_NIVEL[3]};">compra más de lo que vende.</b></span>'
                   f'<div style="display:grid;grid-template-columns:1.5fr 1fr;gap:36px;align-items:center;">'
                   f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px;">{"".join(kpis)}</div>'
                   f'<div>{img_svg(ICEBERG_CLARO, "440px")}</div></div>'
                   f'<p class="hx-frase">Y esto <b>no es algo de ahorita.</b></p>'))
    nav_escena("02", ["situacion"])

    # 03 · No es un caso aislado (filtros: región + categoría)
    ancla("hx-03")
    with st.container(key="hx_03"):
        st.html(cab_escena("03 · Situación actual · No es un caso aislado",
                           "Se repite mes tras mes, y región tras región.",
                           "Cambia la región o la categoría: en casi todas, 2025 estuvo peor que 2024"))
        escena_03()
        nav_escena("03", ["tendencia"])

    # 04 · Dónde: los compartimentos (filtro: categoría)
    ancla("hx-04")
    with st.container(key="hx_04"):
        st.html(cab_escena("04 · Situación actual · Dónde", "Cada región es un compartimento, y el agua no entra igual en todos."))
        escena_04()
        nav_escena("04", ["donde"])

    # 05 · Qué se atora (filtro: región) + puente al tablero
    ancla("hx-05")
    with st.container(key="hx_05"):
        st.html(cab_escena("05 · Situación actual · Qué", "Lo que se atora es lo que más vende. Y lo que se atora, se queda."))
        escena_05()
        nav_escena("05", ["que", "cumplimiento"])
        st.pills("Es para ti, Danu · ver la situación de una región", REGIONES, key="hx_region", on_change=ver_region_desde_historia,
                 help="Cambia el filtro de región del tablero y abre la Situación actual de esa región")

    # 06 · Qué va a pasar (filtro: categoría)
    ancla("hx-06")
    with st.container(key="hx_06"):
        st.html(cab_escena("06 · Qué va a pasar", "Si no hacemos nada, en tres meses el agua sube."))
        escena_06(h)
        nav_escena("06", ["reloj"])

    # 07 · Qué hacer: acciones + bota P107
    ancla("hx-07")
    n_acc = sum(n for n, _ in h["acciones"][:3])
    tarjetas = "".join(f'<div class="hx-card" style="border-top:4px solid {COL_ACCION[a]};padding:16px 18px;"><span class="hx-card-t" style="display:flex;align-items:center;gap:8px;">{punto(COL_ACCION[a], 11)}{ACCIONES[a]}</span>'
                       f'<span class="hx-num" style="font-size:36px;color:{NAVY};">{n:,}</span>'
                       f'<span class="hx-sub">producto–región · {dinero(v)}</span>{liga("Plan de acción", "plan-acciones", "Acciones")}</div>'
                       for a, (n, v) in enumerate(h["acciones"]))
    botas = "".join(f'<div class="hx-card" style="border-top:4px solid {COL_NIVEL[k]};"><span class="hx-card-t">{esc(r)}</span>'
                    f'<div style="display:flex;align-items:center;gap:10px;">{pill(k)}<span class="hx-sub">{p:.0%} de probabilidad</span></div>'
                    f'<span style="display:flex;align-items:center;gap:8px;font-size:20px;font-weight:700;color:{TINTA};">{punto(COL_ACCION[a], 12)}{esc(txt)}</span>'
                    f'{liga("Explorar", "exp-producto", "Consulta por producto", prod="Botas · P107", qreg=r)}</div>'
                    for r, k, p, txt, a in h["bota"])
    st.html(escena("07 · Qué hacer", f"El modelo dice qué hacer en cada caso: {n_acc:,} de {h['n_total']:,} necesitan actuar.",
                   f'<div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;">{tarjetas}</div>'
                   f'<div style="display:flex;flex-direction:column;gap:14px;"><span class="hx-card-t" style="font-size:20px;">Ejemplo · Botas P107: mismo producto, tres decisiones</span>'
                   f'<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;">{botas}</div></div>'))
    nav_escena("07", ["olympic", "p107"])

    # 07 · Simulador con la matriz (filtros: región + categoría)
    ancla("hx-07s")
    with st.container(key="hx_07"):
        st.html(cab_escena("07 · Qué hacer · Simulador", "Mover inventario ayuda. Comprar menos es lo que resuelve.",
                           "Cada punto es una región (o una subcategoría, si eliges región): círculo hueco = hoy · círculo de color = marzo 2026"))
        escena_07_simulador()
        nav_escena("07s", ["simulacion"])

    # 08 · El impacto del plan
    ancla("hx-08")
    hoy_t = dp[dp["t"] == T_HIST]
    i_hoy, i_mar, i_con = impacto_plan(hoy_t, T_HIST)
    rec = [("Comprar con base en lo que se vende", f"Reducir a la mitad las compras de los {h['acciones'][0][0]} casos con exceso."),
           ("Actuar por región", "Bajío, Noroeste y Sur: comprar menos · Sureste: transferir y liquidar · CDMX y Monterrey: asegurar abasto."),
           ("Empezar por lo que más pesa", f"{h['n_mitad']} casos concentran la mitad del dinero en riesgo."),
           ("Revisar un solo número cada mes", f"El inventario sano, contra la meta de {META_SANO:.0f}%.")]
    ligas_rec = [liga("Plan de acción", "plan-acciones", "Acciones"), liga("Plan de acción", "plan-regional", "Distribución regional"),
                 liga("Plan de acción", "plan-acciones", "Lista de prioridades"), liga("Resumen", "res-sano", "Inventario sano")]
    recs = "".join(f'<div style="display:grid;grid-template-columns:40px 1fr;gap:12px;align-items:start;">'
                   f'<span style="font-size:28px;font-weight:800;color:#C5CDD6;line-height:1;">{i}</span>'
                   f'<div style="display:flex;flex-direction:column;gap:4px;"><span style="font-size:17px;font-weight:700;color:{NAVY};">{t}</span>'
                   f'<span class="hx-sub">{d}</span>{lg}</div></div>' for i, ((t, d), lg) in enumerate(zip(rec, ligas_rec), 1))
    st.html(escena("08 · El impacto del plan", (f"Con el plan, el inventario sano pasa la meta y el dinero en riesgo baja a {dinero(i_con[1])}." if i_con[0] >= META_SANO
                    else f"Con el plan, el inventario sano sube a {i_con[0]:.1f}% y el dinero en riesgo baja a {dinero(i_con[1])}."),
                   impacto_html(i_hoy, i_mar, i_con, etiqueta_mes(T_HIST), etiqueta_mes(T_HIST + 3))
                   + f'<div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px;"><span class="hx-sub">Plan = reducir 50% las compras de los casos con exceso · pronóstico a marzo 2026</span>'
                   + liga("Resumen", "res-impacto", "Impacto del plan") + '</div>'
                   + f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:22px 40px;padding-top:22px;border-top:1px solid #E3E7ED;">{recs}</div>',
                   alto="90vh"))
    nav_escena("08", ["impacto"])

    # 09 · Cierre
    ancla("hx-09")
    st.html(f"""<section class="hx hx-dark" style="min-height:80vh;align-items:flex-start;">
      <span class="hx-et">09 · Una nueva forma de navegar</span>
      <p class="hx-p" style="font-size:20px;">Cuando el Titanic chocó, la orquesta siguió tocando. Hoy, en DanuStore, las ventas siguen creciendo
        mientras {dinero(h['riesgo_hoy'])} permanecen atrapados en el inventario.</p>
      <p class="hx-p" style="font-size:20px;">El Titanic tuvo un barco hermano, el <b style="color:#FFFFFF;">Olympic</b>: aprendió de aquella tragedia y siguió navegando durante años.
        Por eso nuestra solución se llama <b style="color:#FFFFFF;">Olympic</b>.</p>
      <h1 class="hx-h" style="font-size:52px;">La pregunta ya no es si hay un iceberg.<br><span style="color:#A9C4E4;">Es cuánto tiempo más queremos seguir escuchando a la orquesta.</span></h1>
      <span class="hx-sub" style="color:#A9C4E4;">Fuente: data_DanuStore_Equipo6_Mensual (24 meses · 130 productos · 7 regiones)</span>
    </section>""")


# ──────────────────────────────────────────────────────────────────────────────
# Cálculos compartidos por todas las pestañas
# ──────────────────────────────────────────────────────────────────────────────
mes_hoy, mes_fut = etiqueta_mes(T1), etiqueta_mes(T1 + 3)
plan = dims[dims["t"] == T1].copy()                      # un renglón por producto–región del mes base
dest_map = destinos(dp, T1)
SUB_A_CAT = dp.groupby("Subcategoría")["Categoría"].first().to_dict()
plan["Acción"] = [texto_accion(f, dest_map) for _, f in plan.iterrows()]
rango = dims[dims["t"].between(T0, T1)]                  # flujos: se acumulan en el rango
cierre = dims[dims["t"] == T1]                           # inventario: solo el último mes del rango
cur_t = [t for t in MESES_OK if t >= 12]
cur, prev = dims[dims["t"].isin(cur_t)], dims[dims["t"].isin([t - 12 for t in cur_t])]
cierre_prev = dims[dims["t"] == T1 - 12] if T1 >= 12 else dims.iloc[0:0]


def var(a, b):
    return (a / b - 1) * 100 if cur_t and b else None


alto = lambda x: x.loc[x["nivel_obs"] >= 2, "valor_inv"].sum() / x["valor_inv"].sum() * 100 if x["valor_inv"].sum() else 0
cumpl = lambda x: x["units_sold"].sum() / x["units_expected"].sum() if x["units_expected"].sum() else np.nan
por_mes = pd.DataFrame(columns=["t", "ventas", "alto", "Mes"])
if not rango.empty:
    por_mes = rango.groupby("t").apply(lambda x: pd.Series({
        "ventas": x["sales_amount"].sum(),
        "alto": x.loc[x["nivel_obs"] >= 2, "valor_inv"].sum() / x["valor_inv"].sum() * 100 if x["valor_inv"].sum() else 0}),
        include_groups=False).reset_index()
    por_mes["Mes"] = por_mes["t"].map(etiqueta_mes)

with st.sidebar:
    st.html(f'<div style="font-family:Segoe UI,Inter,sans-serif;font-size:12px;color:{GRIS};line-height:1.6;padding:10px 12px;margin-top:6px;'
            f'background:#F4F6F9;border-radius:10px;">Mes base: <b style="color:{TINTA};">{mes_hoy}</b><br>'
            f'Pronóstico: <b style="color:{TINTA};">trimestre a {mes_fut}</b><br>{len(plan):,} producto–región</div>')

PESTANAS = ["Historia", "Diagnóstico", "Plan de acción", "Explorar", "Resumen"]
try:   # la pestaña abierta vive en la URL (?pestana=…): los enlaces ↗ abren la pestaña correcta y solo se calcula esa
    tab_hist, tab_diag, tab_plan, tab_exp, tab_res = st.tabs(PESTANAS, key="pestana", bind="query-params")
except TypeError:   # versiones anteriores de Streamlit: todas las pestañas se calculan
    tab_hist, tab_diag, tab_plan, tab_exp, tab_res = st.tabs(PESTANAS)


def abierta(t) -> bool:
    return getattr(t, "open", None) is not False

# ──────────────────────────────────────────────────────────────────────────────
# Historia (presentación)
# ──────────────────────────────────────────────────────────────────────────────
with tab_hist:
    if abierta(tab_hist):
        pestaña_historia()

# ──────────────────────────────────────────────────────────────────────────────
# Página 0 · Resumen (todo en una pantalla)
# ──────────────────────────────────────────────────────────────────────────────
with tab_res:
    if abierta(tab_res):
        if plan.empty or rango.empty:
            st.info("No hay datos para los filtros seleccionados.")
        else:
            sin_u = lambda v: dinero(v).replace(" M", "").replace(" K", "")
            unidad = lambda v: "M" if v >= 1e6 else "K"
            ventas_r, inv_r = rango["sales_amount"].sum(), cierre["valor_inv"].sum()
            riesgo_hoy = cierre.loc[cierre["nivel_obs"] >= 2, "valor_inv"].sum()
            riesgo_fut = plan.loc[plan["nivel_pred"] >= 2, "valor_inv"].sum()
            req = plan[plan["accion"] <= 2]
            todo_ns = dp[dp["t"] == T1].copy()                 # escenario con las 3 acciones y supuestos por defecto
            todo_ns["meses_con"], _, _ = simular(todo_ns, dest_map, {0}, .50, .50)   # el plan: reducir 50 % las compras con exceso
            plan_ns = plan.join(todo_ns["meses_con"])
            serie_ns = [pct_sano(g) for _, g in rango.groupby("t")][-12:]
            ancla("res-sano")
            st.html(north_star_html(pct_sano(cierre), pct_sano_futuro(plan, "meses_fut"), pct_sano_futuro(plan_ns, "meses_con"), serie_ns, mes_hoy, mes_fut))
            ancla("res-kpis")
            st.html(grid([
                kpi_html("Ventas del periodo", sin_u(ventas_r), unidad(ventas_r), var(cur["sales_amount"].sum(), prev["sales_amount"].sum()), True),
                kpi_html("Inventario al cierre", sin_u(inv_r), unidad(inv_r),
                         (inv_r / cierre_prev["valor_inv"].sum() - 1) * 100 if len(cierre_prev) and cierre_prev["valor_inv"].sum() else None, False),
                kpi_html("En Alto y Crítico hoy", f"{alto(cierre):.1f}", "% del valor",
                         alto(cierre) - alto(cierre_prev) if len(cierre_prev) else None, False, sufijo=" pp"),
                kpi_html(f"En riesgo en {mes_fut}", sin_u(riesgo_fut), unidad(riesgo_fut),
                         (riesgo_fut / riesgo_hoy - 1) * 100 if riesgo_hoy else None, False, vs="vs hoy"),
                kpi_html("Requieren acción", f"{len(req):,}", "casos", None, True,
                         nota=f"<b style='color:{TINTA};'>{dinero(req['valor_inv'].sum())}</b> de inventario · {int((plan['accion'] == 1).sum())} a transferir"),
            ], 5))

            ancla("res-impacto")
            i_hoy, i_mar, i_con = impacto_plan(cierre, T1)
            st.html(tarjeta("Escenario: reducir 50% compras", f"Reducir 50% las compras de los casos con exceso · pronóstico a {mes_fut}",
                            impacto_html(i_hoy, i_mar, i_con, mes_hoy, mes_fut)))

            izq, der = st.columns(2)
            una_region = f_reg != "Todas"                      # con una región elegida, se baja a sus subcategorías
            dim_res = "Subcategoría" if una_region else "Región"
            pts_r = puntos_agrupados(plan.assign(meses_con=plan["meses_fut"]), dim_res, mes_fut, False)
            fig, filas_r = grafica_movimiento(pts_r, mes_hoy, mes_fut, False, alto=400)
            titulo_fig(fig, (f"Movimiento de subcategorías · {f_reg}" if una_region else f"Movimiento por región · {mes_hoy} → {mes_fut}"),
                       "○ hoy → ● en 3 meses (color = nivel)" + ("" if una_region else " · clic en una región para filtrar"),
                       max(400, fig.layout.height + 40) if filas_r else 400)
            fig.update_layout(margin=dict(l=4, r=170, t=70, b=40) if filas_r else dict(l=10, r=10, t=66, b=10), showlegend=False)
            if not filas_r:
                fig.update_xaxes(title=None)
            else:
                izq.html(leyenda_movimiento(mes_hoy, mes_fut, False))
            izq.plotly_chart(fig, width="stretch", key="res_mapa", on_select=lambda: filtrar_por_clic("res_mapa"),
                             selection_mode="points", config={"displayModeBar": False})
            der.plotly_chart(grafica_acciones_region(plan, alto=400, col=dim_res,
                                                     titulo=f"Inventario que requiere acción por {dim_res.lower()}" + (f" en {f_reg}" if una_region else ""),
                                                     sub="Valor en $ M por acción recomendada" + ("" if una_region else " · clic en una barra para filtrar")),
                             width="stretch", key="res_acc",
                             on_select=lambda: filtrar_por_clic("res_acc"), selection_mode="points", config={"displayModeBar": False})

            izq, der = st.columns(2)
            izq.plotly_chart(grafica_tendencia(por_mes, alto=330), width="stretch", key="res_tend", config={"displayModeBar": False})
            top = plan[plan["accion"] <= 1].nlargest(5, "valor_inv")
            filas_top = [[f"<b>{esc(f['Producto'])}</b> {pill(int(f['nivel_pred']), chico=True)}<br><span style='color:{GRIS};font-size:11px;'>{esc(f['Región'])}</span>",
                          f'<span style="display:inline-flex;align-items:center;gap:6px;white-space:normal;">{punto(COL_ACCION[f["accion"]])}{esc(f["Acción"])}</span>',
                          f"<b>{dinero(f['valor_inv'])}</b>"] for _, f in top.iterrows()]
            der.html(tarjeta("Top 5 a atender", "Mayor valor de inventario por reducir compras o transferir · lista completa en Plan de acción",
                             tabla([("Producto", "l"), ("Acción", "l"), ("Inventario", "r")], filas_top, fuente=12), alto=344))

# ──────────────────────────────────────────────────────────────────────────────
# Página 1 · Plan de acción (predictivo)
# ──────────────────────────────────────────────────────────────────────────────
with tab_plan:
    if abierta(tab_plan):
        cortes_niv = [-np.inf, *CORTES, np.inf]
        hoy_sr = dims_sin_reg[dims_sin_reg["t"] == T1]                 # todas las regiones (con los demás filtros), para el barco
        una_region = f_reg != "Todas"
        dim_mapa = "Subcategoría" if una_region else "Región"

        def flecha_kpi(titulo, a, b, fmt, mas_es_mejor=False, nota="", fmt_d=None):
            """KPI hoy → marzo con su variación absoluta y porcentual."""
            d = b - a
            bueno = (d > 0) == mas_es_mejor
            c = GRIS if abs(d) < 1e-9 else ("#1E7A47" if bueno else "#B03A2E")
            rel = f" ({d / a * 100:+.0f}%)" if a else ""
            return (f'<div style="padding:7px 0;border-bottom:1px solid #EEF1F4;display:flex;flex-direction:column;gap:2px;">'
                    f'<span style="font-size:12px;font-weight:600;color:{GRIS};">{titulo}</span>'
                    f'<span style="display:flex;align-items:baseline;gap:10px;flex-wrap:wrap;"><span style="font-size:18px;font-weight:700;color:{GRIS};">{fmt(a)}</span>'
                    f'<span style="color:#B8C1CC;">→</span><span style="font-size:24px;font-weight:800;color:{c};line-height:1;">{fmt(b)}</span></span>'
                    f'<span style="font-size:12px;color:{c};font-weight:600;">{fmt_dif(d, fmt_d or fmt)}{rel}</span>'
                    + (f'<span style="font-size:11.5px;color:#8A96A3;">{nota}</span>' if nota else "") + '</div>')

        def fmt_dif(d, fmt):
            txt = fmt(abs(d))
            return ("+" if d >= 0 else "−") + txt

        # ══════════════════════════════════════════════════════════════════════════════
        # A · El reloj: qué va a pasar en 3 meses si no hacemos nada
        # ══════════════════════════════════════════════════════════════════════════════
        encabezado_seccion("A", "clock", "Pronóstico de sobrestock a 3 meses",
                           f"{mes_hoy} → {mes_fut} · escenario sin acciones", "plan-reloj")
        chips = "".join(f'<span class="hx-chip" style="padding:5px 11px;font-size:12px;">{c_}</span>' for c_ in ["Demanda esperada", "Precio", "Temporada", "Región", "Tipo de producto"])
        st.html(f'<div style="display:flex;flex-wrap:wrap;align-items:center;gap:10px;padding:8px 14px;border-radius:12px;background:#FFFFFF;border:1px solid #E3E7ED;font-family:Segoe UI,Inter,sans-serif;">'
                f'<span style="font-size:14px;font-weight:800;color:{NAVY};">Modelo de pronóstico</span><span style="font-size:12px;color:{GRIS};">considera</span>{chips}'
                '</div>')
        if plan.empty:
            st.info("No hay datos para los filtros seleccionados.")
        else:
            b_hoy_a = base_escenario(hoy_sr, None)
            res_a = resumen_regiones(b_hoy_a, False)
            pct_hoy_r, pct_mar_r = compartimentos(b_hoy_a), compartimentos(b_hoy_a, "nivel_pred")
            cambio_r = {r: pct_mar_r.get(r, 0) - pct_hoy_r.get(r, 0) for r in ORDEN_BARCO}
            peor_r = max(cambio_r, key=cambio_r.get) if cambio_r else None
            r_hoy, r_mar = cierre.loc[cierre["nivel_obs"] >= 2, "valor_inv"].sum(), plan.loc[plan["nivel_pred"] >= 2, "valor_inv"].sum()
            n_hoy, n_mar = int((cierre["nivel_obs"] >= 2).sum()), int((plan["nivel_pred"] >= 2).sum())
            ancla("plan-reloj-barco")
            izq, der = st.columns([2.05, 1])
            with izq.container(border=True, key="reloj_box"):
                a_, b_, c_ = st.columns([3, 1.3, .6], vertical_alignment="bottom")
                vista_a = a_.segmented_control("Ver por", ["Región", "Subcategoría", "Producto–región", "P107"],
                                               default=dim_mapa, key="reloj_vista") or dim_mapa
                base_a = base_escenario(plan, None)
                base_a["nivel_sin"] = base_a["nivel_pred"].astype(int)
                if vista_a == "P107":
                    sel_a = base_a[base_a["product_id"] == 107].sort_values("meses_fut", ascending=False)
                    if sel_a.empty:
                        st.info(f"{nombre_p107()} no está en los filtros actuales.")
                    else:
                        pts_a = pd.DataFrame({"nombre": sel_a["Producto"] + " · " + sel_a["Región"],
                                              "producto": sel_a["Región"].map(lambda r: CORTO.get(r, r)),
                                              "region": [f"{NIVELES[int(k)]} · {a}" for k, a in zip(sel_a["nivel_pred"], sel_a["Acción"])],
                                              "dem": sel_a["units_expected"], "c0": sel_a["meses_inv"], "c1": sel_a["meses_fut"], "c2": sel_a["meses_con"],
                                              "valor": sel_a["valor_inv"], "nivel0": sel_a["nivel_obs"].astype(int), "nivel1": sel_a["nivel_sin"], "nivel2": sel_a["nivel_con"]})
                        pts_a = agregar_detalle(pts_a, mes_fut, False)
                        st.html(f'<div style="font-family:Segoe UI,Inter,sans-serif;font-size:15px;color:{TINTA};margin:2px 0 4px;">'
                                f'<b style="color:{NAVY};">{esc(nombre_p107())}</b> · el mismo producto en cada región: nivel pronosticado y acción recomendada</div>')
                        st.html(leyenda_movimiento(mes_hoy, mes_fut, False))
                        st.plotly_chart(ranking_movimiento(pts_a, mes_hoy, mes_fut, False), width="stretch", key="reloj_p107", config={"displayModeBar": False})
                elif vista_a == "Producto–región":
                    orden_a = b_.selectbox("Ordenar por", ["Valor del inventario", "Mayor deterioro", "Mayor mejora"], key="reloj_orden")
                    mas_a = c_.toggle("Ver 40", key="reloj_mas")
                    d_a = base_a["meses_fut"] - base_a["meses_inv"]
                    col_a, asc_a = {"Valor del inventario": (base_a["valor_inv"], False), "Mayor deterioro": (d_a, False), "Mayor mejora": (d_a, True)}[orden_a]
                    sel_a = base_a.assign(_o=col_a).sort_values("_o", ascending=asc_a)
                    es_107 = sel_a["product_id"] == 107                       # el ejemplo del guion va primero cuando está en el filtro
                    sel_a = pd.concat([sel_a[es_107], sel_a[~es_107]]).head(40 if mas_a else 15)
                    pts_a = pd.DataFrame({"nombre": sel_a["Producto"] + " · " + sel_a["Región"],
                                          "producto": sel_a["Producto"], "region": sel_a["Región"],
                                          "dem": sel_a["units_expected"], "c0": sel_a["meses_inv"], "c1": sel_a["meses_fut"], "c2": sel_a["meses_con"],
                                          "valor": sel_a["valor_inv"], "nivel0": sel_a["nivel_obs"].astype(int), "nivel1": sel_a["nivel_sin"], "nivel2": sel_a["nivel_con"]})
                    pts_a = agregar_detalle(pts_a, mes_fut, False)
                    st.html(leyenda_movimiento(mes_hoy, mes_fut, False))
                    st.plotly_chart(ranking_movimiento(pts_a, mes_hoy, mes_fut, False), width="stretch", key="reloj_rank", config={"displayModeBar": False})
                else:
                    pts_a = puntos_agrupados(base_a, vista_a, mes_fut, False)
                    fig_a, filas_a = grafica_movimiento(pts_a, mes_hoy, mes_fut, False, alto=500)
                    if filas_a:
                        st.html(leyenda_movimiento(mes_hoy, mes_fut, False))
                    if vista_a == "Subcategoría":
                        st.caption("Clic en una subcategoría: se filtra el tablero y se muestran sus productos por región.")
                    st.plotly_chart(fig_a, width="stretch", key="reloj_mapa", on_select=lambda: filtrar_por_clic("reloj_mapa"),
                                    selection_mode="points", config={"displayModeBar": False})
            kpis_a = (flecha_kpi("Dinero en riesgo (Alto o Crítico)", r_hoy, r_mar, dinero)
                             + flecha_kpi("Combinaciones en Alto o Crítico", n_hoy, n_mar, lambda x: f"{int(x):,}")
                             + flecha_kpi("Inventario sano · de cada $100", pct_sano(cierre), pct_sano_futuro(plan, "meses_fut"),
                                          lambda x: f"{x:.1f}%", mas_es_mejor=True, nota=f"Meta: {META_SANO:.0f}%", fmt_d=lambda x: f"{x:.1f} pts"))
            aumento = ((f'<div style="padding-top:4px;font-size:13px;color:{TINTA};line-height:1.5;">Mayor aumento de riesgo: '
                                f'<b style="color:{COL_NIVEL[2]};">{esc(CORTO.get(peor_r, peor_r))}</b>, de {pct_hoy_r.get(peor_r, 0):.0f}% a '
                                f'<b>{pct_mar_r.get(peor_r, 0):.0f}%</b> de su inventario en riesgo.</div>' if peor_r and cambio_r[peor_r] > 5 else ""))
            der.html(tarjeta(f"Riesgo por región · {mes_fut} · sin acciones",
                            f"Línea punteada = {mes_hoy}",
                            barco_svg(pct_mar_r, pct_hoy_r, peor_r if peor_r and cambio_r[peor_r] > 5 else (f_reg if una_region else None),
                                      info=tips_barco(res_a, False))))
            der.html(tarjeta(f"Sin acciones · {mes_hoy} → {mes_fut}", "Indicadores pronosticados",
                             kpis_a + aumento))

        # ══════════════════════════════════════════════════════════════════════════════
        # B · Olympic: anticipar, recomendar, simular
        # ══════════════════════════════════════════════════════════════════════════════
        encabezado_seccion("B", "star", "Olympic · una acción para cada producto en cada región",
                           f"Pronostica → recomienda → simula · {mes_hoy} → {mes_fut}"
                           + "".join(f" · {v}" for v in (f_reg, f_cat, f_sub, f_prod) if v not in ("Todas", "Todos")), "plan-olympic")
        req = plan[plan["accion"] <= 2]
        _t_ol = dp[dp["t"] == T1].copy()
        _t_ol["meses_con"], _, _ = simular(_t_ol, dest_map, {0}, .50, .50)
        base_ol = base_escenario(plan, _t_ol["meses_con"])
        sano0, sano_plan = pct_sano_futuro(base_ol, "meses_fut"), pct_sano_futuro(base_ol, "meses_con")   # sin acciones → con el plan, ambos a 3 meses
        n_fut = int((plan["nivel_pred"] >= 2).sum())
        paso = lambda n, ic, verbo, grande, txt, sub: (
            f'<div style="flex:1;display:flex;flex-direction:column;gap:6px;padding:18px 20px;background:#FFFFFF;border-radius:12px;min-width:0;">'
            f'<span style="display:flex;align-items:center;gap:10px;"><span style="width:34px;height:34px;border-radius:9px;background:#EEF3F9;display:flex;'
            f'align-items:center;justify-content:center;flex:none;">{icono(ic)}</span>'
            f'<span style="font-size:12px;font-weight:800;letter-spacing:.12em;color:#8A96A3;">{n} · {verbo}</span></span>'
            f'<span style="font-size:38px;font-weight:800;color:{NAVY};line-height:1.05;">{grande}</span>'
            f'<span style="font-size:14px;font-weight:700;color:{TINTA};">{txt}</span>'
            f'<span style="font-size:12.5px;color:{GRIS};line-height:1.4;">{sub}</span></div>')
        flecha = f'<span style="align-self:center;font-size:30px;color:#A9C4E4;font-weight:300;flex:none;">→</span>'
        st.html(f'<div style="display:flex;gap:14px;align-items:stretch;padding:16px;border-radius:16px;background:{NAVY};font-family:Segoe UI,Inter,sans-serif;">'
                f'<div style="display:flex;flex-direction:column;justify-content:center;gap:6px;padding:4px 10px;width:210px;flex:none;">'
                f'<span style="font-size:30px;font-weight:800;color:#FFFFFF;letter-spacing:.02em;">Olympic</span>'
                f'<span style="font-size:13px;color:#C9D6E6;line-height:1.45;">Modelo predictivo de Nexxus para decidir qué hacer con cada producto en cada región.</span></div>'
                + paso(1, "clock", "PRONOSTICA", f"{n_fut:,}", f"producto–región en Alto o Crítico en {mes_fut}",
                       f"De {len(plan):,} combinaciones, con 3 meses de anticipación.")
                + flecha
                + paso(2, "check", "RECOMIENDA", f"{len(req):,}", "necesitan una acción",
                       f"{dinero(req['valor_inv'].sum())} de inventario · reducir, transferir o reabastecer.")
                + flecha
                + paso(3, "sliders", "SIMULA", f'{sano0:.0f}% <span style="font-size:22px;color:#A9B8CB;">→</span> '
                                              f'<span style="color:{"#1E7A47" if sano_plan > sano0 else NAVY};">{sano_plan:.0f}%</span>',
                       f"inventario sano en {mes_fut}: sin acciones → con el plan", f"Meta: {META_SANO:.0f}% · antes de mover una sola pieza.")
                + '</div>')
        tarjetas = []
        for k, nombre in enumerate(ACCIONES):
            g = plan[plan["accion"] == k]
            top = ", ".join(g["Región"].value_counts().head(2).index) or "—"
            niveles = "".join(pill(l, chico=True) for l in NIVELES_ACCION[k])
            tarjetas.append(f"""
            <div style="min-height:200px;height:100%;padding:16px 18px;background:#FFFFFF;border:1px solid #E3E7ED;border-top:4px solid {COL_ACCION[k]};border-radius:12px;display:flex;flex-direction:column;justify-content:space-between;box-sizing:border-box;font-family:'Segoe UI',Inter,sans-serif;color:{TINTA};">
              <span style="display:flex;align-items:center;justify-content:space-between;gap:8px;"><span style="display:flex;align-items:center;gap:8px;font-size:16px;font-weight:800;">{punto(COL_ACCION[k], 11)}{nombre}</span><span style="display:flex;gap:4px;">{niveles}</span></span>
              <span><span style="font-size:32px;font-weight:800;color:{NAVY};">{len(g):,}</span> <span style="font-size:12px;color:{GRIS};">producto–región</span></span>
              <span style="font-size:12px;color:{GRIS};"><b style="color:{TINTA};">{dinero(g['valor_inv'].sum())}</b> valor del inventario</span>
              <span style="display:flex;flex-direction:column;gap:4px;border-top:1px solid #EEF1F4;padding-top:10px;font-size:12px;">
                <span>{QUE_HACER[k]}</span><span style="color:{GRIS};">Regiones principales: <b style="color:{TINTA};">{esc(top)}</b></span></span>
            </div>""")
        st.html(grid(tarjetas, 4))

        ancla("plan-p107-danu")
        with st.container(border=True, key="olympic_p107"):
            bota = plan[plan["product_id"] == 107].set_index("Región")
            st.html(f'<div style="font-family:Segoe UI,Inter,sans-serif;display:flex;flex-direction:column;gap:2px;">'
                    f'<span style="font-size:12px;font-weight:800;letter-spacing:.12em;color:#8A96A3;">ASÍ SE VE EN UN PRODUCTO</span>'
                    f'<b style="font-size:20px;color:{NAVY};">{esc(nombre_p107())}: el mismo producto, una decisión distinta en cada región</b>'
                    f'<span style="font-size:12.5px;color:{GRIS};">Pronóstico a {mes_fut} · elige una región para ver el detalle</span></div>')
            if bota.empty:
                st.html(f'<span style="font-size:13px;color:{GRIS};">{esc(nombre_p107())} no está en los filtros actuales.</span>')
            else:
                orden_b = [r for r in ["Sureste", "Ciudad de México", "Bajío"] if r in bota.index] + [r for r in ORDEN_BARCO if r in bota.index and r not in ("Sureste", "Ciudad de México", "Bajío")]
                if st.session_state.get("p107_reg") not in orden_b:
                    st.session_state["p107_reg"] = orden_b[0]
                sel_b = st.session_state["p107_reg"]
                tiles = []
                for r in orden_b:
                    f = bota.loc[r]
                    k, acc = int(f["nivel_pred"]), int(f["accion"])
                    on = r == sel_b
                    tiles.append(f'<div style="padding:12px 12px 14px;border-radius:10px;background:{"#FFFFFF" if on else "#F7F8FA"};'
                                 f'border:{"2px solid " + NAVY if on else "1px solid #E3E7ED"};border-top:5px solid {COL_ACCION[acc]};display:flex;flex-direction:column;gap:6px;'
                                 f'font-family:Segoe UI,Inter,sans-serif;box-sizing:border-box;height:100%;">'
                                 f'<b style="font-size:14px;color:{NAVY};">{esc(CORTO.get(r, r))}</b>'
                                 f'<span style="font-size:11.5px;color:{GRIS};">{f["meses_inv"]:.1f} → <b style="color:{COL_NIVEL[k]};">{f["meses_fut"]:.1f} meses</b></span>'
                                 f'<span>{pill(k, chico=True)}</span>'
                                 f'<span style="display:flex;align-items:center;gap:6px;font-size:14px;font-weight:800;color:{TINTA};margin-top:4px;">'
                                 f'{punto(COL_ACCION[acc], 10)}{esc(f["Acción"])}</span></div>')
                st.html(grid(tiles, len(tiles), 10))
                reg_b = st.segmented_control("Detalle de la región", orden_b, key="p107_reg", format_func=lambda r: CORTO.get(r, r)) or orden_b[0]
                f = bota.loc[reg_b]
                k, acc = int(f["nivel_pred"]), int(f["accion"])
                probs = [f[f"p_{n}"] for n in NIVELES]
                segs = "".join(f'<div style="width:{p_ * 100:.2f}%;background:{COL_NIVEL[q]};color:#FFFFFF;font-size:11px;font-weight:700;display:flex;'
                               f'align-items:center;justify-content:center;">{f"{p_:.0%}" if p_ >= .08 else ""}</div>' for q, p_ in enumerate(probs))
                st.html(f'<div style="font-family:Segoe UI,Inter,sans-serif;display:grid;grid-template-columns:1.2fr 1fr;gap:18px;align-items:start;">'
                        f'<div style="display:flex;flex-direction:column;gap:8px;">'
                        f'<span style="font-size:13px;color:{GRIS};">{esc(CORTO.get(reg_b, reg_b))}: el modelo pronostica <b style="font-size:22px;color:{COL_NIVEL[k]};">{NIVELES[k]}</b> '
                        f'con <b style="font-size:22px;color:{TINTA};">{probs[k]:.0%}</b> de probabilidad</span>'
                        f'<div style="display:flex;height:22px;border-radius:6px;overflow:hidden;background:#F0F2F5;">{segs}</div>'
                        f'<span style="font-size:12px;color:{GRIS};">Cobertura hoy: <b style="color:{TINTA};">{f["meses_inv"]:.1f} meses</b> · '
                        f'demanda esperada: <b style="color:{TINTA};">{int(f["units_expected"]):,} uds/mes</b></span></div>'
                        f'<div style="padding:12px 14px;border-radius:10px;background:#F4F6F9;border-left:5px solid {COL_ACCION[acc]};display:flex;flex-direction:column;gap:4px;">'
                        f'<span style="display:flex;align-items:center;gap:8px;font-size:18px;font-weight:800;color:{TINTA};">{punto(COL_ACCION[acc], 12)}{esc(f["Acción"])}</span>'
                        f'<span style="font-size:12.5px;color:#3D4752;">{QUE_HACER[acc]}</span></div></div>')
            st.button("Ver todo el detalle en Explorar →", on_click=ir_a, args=("p107",), key="btn_p107")
        with st.container(border=True, key="danu"):
            st.session_state["danu_reg"] = f_reg
            st.session_state["danu_cat"] = f_cat

            def _danu_reg():
                st.session_state["f_reg"] = st.session_state.get("danu_reg") or "Todas"

            def _danu_cat():
                st.session_state["f_cat"] = st.session_state.get("danu_cat") or "Todas"
                st.session_state["f_sub"], st.session_state["f_prod"] = "Todas", "Todos"
            t_, r_, c_, b_ = st.columns([1.6, 1, 1, .7], vertical_alignment="bottom")
            t_.html(f'<div style="font-family:Segoe UI,Inter,sans-serif;display:flex;flex-direction:column;gap:2px;padding-bottom:6px;">'
                    f'<b style="font-size:16px;color:{NAVY};">Vista por región y categoría</b>'
                    f'<span style="font-size:12px;color:{GRIS};">Cada director ve su parte: filtra todo el tablero.</span></div>')
            r_.selectbox("Mi región", ["Todas"] + REGIONES, key="danu_reg", on_change=_danu_reg)
            c_.selectbox("Mi categoría", ["Todas"] + ORDEN_CATEGORIA, key="danu_cat", on_change=_danu_cat)
            b_.button("Restablecer filtros", on_click=limpiar_filtros, key="danu_rst", width="stretch")

        with st.expander("Lista de prioridades y transferencias recomendadas"):
            a, b = st.columns([3, 1], vertical_alignment="center")
            ver = a.segmented_control("Lista de prioridades", ["Prioridades"] + ACCIONES, default="Prioridades", key="plan_lista")
            todas = b.toggle("Ver todas", key="plan_todas")
            ver = ver or "Prioridades"
            if ver == "Prioridades":
                lista = plan[plan["accion"] <= 1].sort_values("valor_inv", ascending=False)
                sub = "Reducir compras y transferir, ordenada por valor del inventario"
            elif ver == "Reabastecer":
                lista = plan[plan["accion"] == 2].sort_values("Dias_Cobertura_Inventario")
                sub = "Ordenada de menor a mayor cobertura de inventario"
            else:
                lista = plan[plan["accion"] == ACCIONES.index(ver)].sort_values("valor_inv", ascending=False)
                sub = "Ordenada por valor del inventario"
            filas_vista = lista if todas else lista.head(8)
            filas = [[f'<span style="color:#8A96A3;">{i}</span>', f"<b>{esc(f['Producto'])}</b>", esc(f["Región"]), pill(int(f["nivel_pred"])),
                      f'<span style="display:inline-flex;align-items:center;gap:7px;font-weight:600;">{punto(COL_ACCION[f["accion"]])}{esc(f["Acción"])}</span>',
                      f"<b>{dinero(f['valor_inv'])}</b>", meses(f["Dias_Cobertura_Inventario"])]
                     for i, (_, f) in enumerate(filas_vista.iterrows(), 1)]
            st.html(f'<div style="font-family:Segoe UI,Inter,sans-serif;font-size:12px;color:{GRIS};margin-bottom:8px;">{sub} · {len(lista):,} producto–región</div>' +
                    tabla([("#", "l"), ("Producto", "l"), ("Región", "l"), ("Sobrestock", "l"), ("Acción recomendada", "l"),
                           ("Valor del inventario", "r"), ("Cobertura", "r")], filas, alto_max=560 if todas else None, fuente=13))
            trans = plan[plan["accion"] == 1].sort_values("valor_inv", ascending=False)
            filas_t = []
            for _, f in trans.iterrows():
                destino = f["Acción"].replace("Transferir a ", "") if f["Acción"].startswith("Transferir a") else "Sin destino: liquidar"
                cob_dest = dp[(dp["t"] == T1) & (dp["product_id"] == f["product_id"]) & (dp["Región"] == destino)]["Dias_Cobertura_Inventario"]
                cob = f"{f['meses_inv']:.1f} → {cob_dest.iloc[0] / 30.4:.1f} meses" if len(cob_dest) else meses(f["Dias_Cobertura_Inventario"])
                filas_t.append([f"<b>{esc(f['Producto'])}</b>", esc(f["Región"]), f'<b style="color:#1E6B41;">{esc(destino)}</b>', dinero(f["valor_inv"]), cob])
            st.html(tarjeta("Transferencias recomendadas", f"Producto–región en nivel Crítico y región destino con mayor rotación · {len(trans)} casos",
                            tabla([("Producto", "l"), ("Origen", "l"), ("Destino", "l"), ("Inventario", "r"), ("Cobertura (origen → destino)", "r")],
                                  filas_t, alto_max=300)))

        # ══════════════════════════════════════════════════════════════════════════════
        # C · Simulador: controles, KPIs, matriz y barco a la vista al mismo tiempo
        # ══════════════════════════════════════════════════════════════════════════════
        encabezado_seccion("C", "sliders", "Simulador de escenarios",
                           f"Acciones e intensidad · resultado a {mes_fut}", "plan-simulador")
        with st.container(border=True, key="simbox"):
            c_ctrl, c_graf, c_kpi = st.columns([1.05, 2.45, 1.2])

            def cuenta(k):
                g = plan[plan["accion"] == k]
                return (f'<div style="font-family:Segoe UI,Inter,sans-serif;font-size:11.5px;color:{GRIS};margin:-6px 0 0;">'
                        f'{len(g):,} casos · <b style="color:{TINTA};">{dinero(g["valor_inv"].sum())}</b></div>')
            def _plan_olympic():
                st.session_state.update(sim_red=True, sim_tra=False, sim_rea=False, sim_red_pct=50)   # mismo plan que el bloque D: reducir 50 %

            def _sin_acciones():
                st.session_state.update(sim_red=False, sim_tra=False, sim_rea=False)
            with c_ctrl:
                st.button("▶ Aplicar plan Olympic", on_click=_plan_olympic, key="sim_plan", type="primary", width="stretch")
                st.button("Quitar acciones", on_click=_sin_acciones, key="sim_quitar", width="stretch")
                st.html(f'<div style="font-family:Segoe UI,Inter,sans-serif;font-size:13px;font-weight:800;color:{TINTA};">Acciones</div>')
                with st.container(border=True, key="simcard_red"):
                    ap_red = st.checkbox(":red[●] **Reducir compras**", key="sim_red")
                    st.html(cuenta(0))
                    red = st.slider("Reducción de inventario", 0, 80, 30, 10, format="%d%%", key="sim_red_pct", disabled=not ap_red,
                                    help="El inventario esperado en 3 meses de los casos con exceso baja este porcentaje (comprando menos y promocionando).") / 100
                with st.container(border=True, key="simcard_tra"):
                    ap_tra = st.checkbox(":orange[●] **Transferir**", key="sim_tra")
                    st.html(cuenta(1))
                    tras = st.slider("% a transferir", 0, 100, 50, 10, format="%d%%", key="sim_tra_pct", disabled=not ap_tra,
                                     help=f"Cada región destino solo recibe lo que puede vender en {LIMITE_SANO:.0f} meses o menos (inventario sano). "
                                          "Lo que no cabe va a otra región o se queda en el origen.") / 100
                with st.container(border=True, key="simcard_rea"):
                    ap_rea = st.checkbox(":green[●] **Reabastecer**", key="sim_rea")
                    st.html(cuenta(2) + f'<div style="font-family:Segoe UI,Inter,sans-serif;font-size:11.5px;color:{GRIS};margin-top:4px;">'
                                        f'Se compra para tener al menos <b>{CORTES[0]:.1f} meses</b>.</div>')
            aplicar = {k for k, v in [(0, ap_red), (1, ap_tra), (2, ap_rea)] if v}
            con_acc = bool(aplicar)

            todo_t = dp[dp["t"] == T1].copy()                  # todas las regiones: las transferencias pueden salir del filtro
            todo_t["meses_con"], val_trans, val_sin_dest = simular(todo_t, dest_map, aplicar, red, tras)
            base = base_escenario(plan, todo_t["meses_con"])
            base["nivel_sin"] = base["nivel_pred"].astype(int)

            with c_graf:
                a, b, c = st.columns([3, 1.2, .6], vertical_alignment="bottom")
                vista = a.segmented_control("Ver por", ["Región", "Subcategoría", "Producto–región"], default="Región", key="mapa_vista") or "Región"
                es_rank = vista == "Producto–región"
                if es_rank:
                    orden_r = b.selectbox("Ordenar por", ["Valor del inventario", "Mayor mejora", "Mayor deterioro", "Impacto de las acciones"], key="rank_orden")
                    mas = c.toggle("Ver 40", key="rank_mas", help="Por defecto se muestran 15 producto–región")
                if es_rank:
                    orden_col = {"Valor del inventario": (base["valor_inv"], False), "Mayor mejora": (base["meses_con"] - base["meses_inv"], True),
                                 "Mayor deterioro": (base["meses_con"] - base["meses_inv"], False),
                                 "Impacto de las acciones": (base["meses_con"] - base["meses_fut"], True)}[orden_r]
                    sel = base.assign(_o=orden_col[0]).sort_values("_o", ascending=orden_col[1]).head(40 if mas else 15)
                    pts = pd.DataFrame({"nombre": sel["Producto"] + " · " + sel["Región"], "producto": sel["Producto"], "region": sel["Región"],
                                        "dem": sel["units_expected"], "c0": sel["meses_inv"], "c1": sel["meses_fut"], "c2": sel["meses_con"],
                                        "valor": sel["valor_inv"], "nivel0": sel["nivel_obs"].astype(int), "nivel1": sel["nivel_sin"], "nivel2": sel["nivel_con"]})
                    pts = agregar_detalle(pts, mes_fut, con_acc)
                else:
                    pts = puntos_agrupados(base, "Subcategoría" if vista == "Subcategoría" else "Región", mes_fut, con_acc)
                if pts.empty:
                    st.info("No hay datos para los filtros seleccionados.")
                else:
                    if es_rank or len(pts) > 8:
                        st.html(leyenda_movimiento(mes_hoy, mes_fut, con_acc))
                    fig = (ranking_movimiento(pts, mes_hoy, mes_fut, con_acc) if es_rank else grafica_movimiento(pts, mes_hoy, mes_fut, con_acc, alto=400)[0])
                    st.plotly_chart(fig, width="stretch", key="mapa_fig", config={"displayModeBar": False})
                # Barco dinámico: agua = escenario elegido · línea punteada = hoy
                b_sim = base_escenario(hoy_sr, todo_t["meses_con"] if con_acc else None)
                res_c = resumen_regiones(b_sim, con_acc)
                b_fin = compartimentos(b_sim, "nivel_con" if con_acc else "nivel_pred")
                st.html(tarjeta(f"Riesgo por región · {mes_fut} · " + ("con acciones" if con_acc else "sin acciones"),
                                "Agua = escenario elegido · línea punteada = hoy · pasa el mouse para ver hoy, sin acciones y con acciones",
                                barco_svg(b_fin, compartimentos(b_sim), f_reg if una_region else None, info=tips_barco(res_c, con_acc))))

            with c_kpi:
                v = base["valor_inv"]
                cob = lambda col_: (base[col_] * v).sum() / v.sum() if v.sum() else 0
                ac0, ac1, ac2 = base["nivel_obs"] >= 2, base["nivel_sin"] >= 2, base["nivel_con"] >= 2
                indic = [("Inventario sano", "meta " + f"{META_SANO:.0f}%", pct_sano(cierre), pct_sano_futuro(base, "meses_fut"),
                          pct_sano_futuro(base, "meses_con"), lambda x: f"{x:.1f}%", True),       # su diferencia va en puntos (ver abajo)
                         ("Dinero en riesgo", "Alto o Crítico", v[ac0].sum(), v[ac1].sum(), v[ac2].sum(), dinero, False),
                         ("Casos en riesgo", "producto–región", ac0.sum(), ac1.sum(), ac2.sum(), lambda x: f"{int(x):,}", False),
                         ("Cobertura promedio", "meses", cob("meses_inv"), cob("meses_fut"), cob("meses_con"), lambda x: f"{x:.1f} m", False)]
                bloques = ""
                for nom, nota, x0, x1, x2, fmt, mas_mejor in indic:
                    d = x2 - x1
                    mejor = (d > 0) == mas_mejor
                    c_ = GRIS if abs(d) < 1e-9 else ("#1E7A47" if mejor else "#B03A2E")
                    rel = f" ({d / x1 * 100:+.0f}%)" if x1 else ""
                    bloques += (f'<div style="padding:9px 0;border-bottom:1px solid #EEF1F4;">'
                                f'<div style="font-size:12.5px;font-weight:700;color:{TINTA};">{nom} <span style="font-weight:400;color:#8A96A3;font-size:11px;">· {nota}</span></div>'
                                f'<div style="display:grid;grid-template-columns:1fr 1fr 1.2fr;gap:4px;margin-top:4px;font-variant-numeric:tabular-nums;">'
                                f'<span style="font-size:13px;color:{GRIS};">{fmt(x0)}</span><span style="font-size:13px;color:{GRIS};">{fmt(x1)}</span>'
                                f'<b style="font-size:17px;color:{c_ if con_acc else NAVY};">{fmt(x2) if con_acc else "—"}</b></div>'
                                + (f'<div style="font-size:11.5px;color:{c_};font-weight:600;">{fmt_dif(d, (lambda x: f"{x:.1f} pts") if nom == "Inventario sano" else fmt)}{rel} vs sin acciones</div>' if con_acc else "")
                                + '</div>')
                cab_k = (f'<div style="display:grid;grid-template-columns:1fr 1fr 1.2fr;gap:4px;font-size:10.5px;font-weight:700;letter-spacing:.05em;'
                         f'text-transform:uppercase;color:#8A96A3;padding-bottom:4px;border-bottom:1px solid #E3E7ED;"><span>Hoy</span><span>Sin acciones</span><span>Con acciones</span></div>')
                extra = ""
                if 1 in aplicar:
                    extra = (f'<div style="font-size:12px;color:{GRIS};line-height:1.5;padding-top:8px;">Transferido: <b style="color:{TINTA};">{dinero(val_trans)}</b>'
                             f' · sin región con espacio: <b style="color:#B03A2E;">{dinero(val_sin_dest)}</b></div>')
                nota = ("" if con_acc else f'<div style="font-size:12px;color:{GRIS};padding-top:8px;">Marca una acción para ver el resultado con acciones.</div>')
                s0, s1, s2 = pct_sano(cierre), pct_sano_futuro(base, "meses_fut"), pct_sano_futuro(base, "meses_con")
                s_fin = s2 if con_acc else s1
                esc_ = lambda x: min(max(x, 0), 100)
                falta = META_SANO - s_fin
                st.html(f'<div style="padding:16px 18px;border-radius:12px;background:{NAVY};color:#FFFFFF;font-family:Segoe UI,Inter,sans-serif;display:flex;flex-direction:column;gap:8px;">'
                        f'<span style="font-size:11.5px;font-weight:800;letter-spacing:.12em;color:#A9C4E4;">INVENTARIO SANO · {mes_fut.upper()}</span>'
                        f'<span style="display:flex;align-items:baseline;gap:10px;"><span style="font-size:46px;font-weight:800;line-height:1;'
                        f'color:{"#7FD6A0" if con_acc and s2 > s1 else "#FFFFFF"};">{s_fin:.1f}%</span>'
                        f'<span style="font-size:13px;color:#C9D6E6;">{"con acciones" if con_acc else "sin acciones"}'
                        + (f' · <b style="color:#7FD6A0;">+{s2 - s1:.1f} pts</b>' if con_acc and s2 > s1 else "") + '</span></span>'
                        f'<div style="position:relative;height:14px;border-radius:7px;background:#34507A;">'
                        f'<div style="position:absolute;left:0;top:0;height:14px;border-radius:7px;width:{esc_(s_fin):.1f}%;background:{"#3DBE73" if con_acc and s2 > s1 else "#A9C4E4"};"></div>'
                        f'<div style="position:absolute;left:{esc_(s1):.1f}%;top:-4px;width:2px;height:22px;background:#FFFFFF;opacity:.6;"></div>'
                        f'<div style="position:absolute;left:{esc_(META_SANO):.1f}%;top:-6px;width:3px;height:26px;background:#F2C14E;"></div></div>'
                        f'<span style="font-size:12px;color:#C9D6E6;">Hoy {s0:.1f}% · sin acciones {s1:.1f}% · '
                        f'<b style="color:#F2C14E;">meta {META_SANO:.0f}%</b>'
                        + (f' · faltan <b>{falta:.1f} pts</b>' if falta > 0 else ' · <b style="color:#7FD6A0;">¡meta alcanzada!</b>') + '</span></div>')
                st.html(tarjeta(f"Escenario {mes_fut}", f"{len(base):,} producto–región con los filtros actuales",
                                f'<div style="font-family:Segoe UI,Inter,sans-serif;">{cab_k}{bloques}{extra}{nota}</div>'))

        # ══════════════════════════════════════════════════════════════════════════════
        # D · Impacto y recomendaciones
        # ══════════════════════════════════════════════════════════════════════════════
        if con_acc:
            esc_d, base_d, todo_d = "con las acciones del simulador: " + " + ".join(ACCIONES[k].lower() for k in sorted(aplicar)), base, todo_t
        else:                                                   # sin acciones marcadas: el plan recomendado (reducir 50 % las compras con exceso)
            todo_d = dp[dp["t"] == T1].copy()
            todo_d["meses_con"], _, _ = simular(todo_d, dest_map, {0}, .50, .50)
            base_d = base_escenario(plan, todo_d["meses_con"])
            esc_d = "con el plan Olympic: reducir 50% el inventario de los casos con exceso"
        encabezado_seccion("D", "box", "Impacto por escenario",
                           f"Hoy vs sin acciones vs {esc_d} · {mes_fut}", "plan-impacto")
        if plan.empty:
            st.info("No hay datos para los filtros seleccionados.")
        else:
            vd = base_d["valor_inv"]
            i_hoy = (pct_sano(cierre), vd[base_d["nivel_obs"] >= 2].sum())
            i_mar = (pct_sano_futuro(base_d, "meses_fut"), vd[base_d["nivel_pred"] >= 2].sum())
            i_con = (pct_sano_futuro(base_d, "meses_con"), vd[base_d["nivel_con"] >= 2].sum())
            fila1_izq, fila1_der = st.columns([1.35, 1])
            fila1_izq.html(tarjeta("Comparativa del plan", esc_d.capitalize(), impacto_html(i_hoy, i_mar, i_con, mes_hoy, mes_fut, tam=30)))
            dif = lambda a, b: f"{'+' if b - a >= 0 else '−'}{abs(b - a):.1f} pts" + (f" ({(b / a - 1) * 100:+.0f}%)" if a else "")
            difm = lambda a, b: f"{'+' if b - a >= 0 else '−'}{dinero(abs(b - a))}" + (f" ({(b / a - 1) * 100:+.0f}%)" if a else "")
            dif_html = (tarjeta("Diferencias", "Absolutas y porcentuales",
                             flecha_kpi("Inventario sano · plan vs sin actuar", i_mar[0], i_con[0], lambda x: f"{x:.1f}%", mas_es_mejor=True, nota=f"Contra hoy: {dif(i_hoy[0], i_con[0])}", fmt_d=lambda x: f"{x:.1f} pts")
                             + flecha_kpi("Dinero en riesgo · plan vs sin actuar", i_mar[1], i_con[1], dinero, nota=f"Contra hoy: {difm(i_hoy[1], i_con[1])}")
                             + f'<div style="padding-top:10px;font-size:13px;color:{TINTA};">Meta de inventario sano ({META_SANO:.0f}%): '
                             + (f'<b style="color:#1E7A47;">se alcanza</b>.' if i_con[0] >= META_SANO else f'<b style="color:{COL_NIVEL[2]};">faltan {META_SANO - i_con[0]:.1f} pts</b>.') + '</div>'))
            # Cambios por región: cobertura y nivel (hoy → sin acciones → con el plan)
            res_d = resumen_regiones(base_escenario(hoy_sr, todo_d["meses_con"]), True)
            filas = []
            for r in [x for x in ORDEN_BARCO if x in res_d.index]:
                x = res_d.loc[r]
                d_m = x["cob2"] - x["cob1"]
                c_ = "#1E7A47" if d_m < -.05 else ("#B03A2E" if d_m > .05 else GRIS)
                filas.append([f"<b>{esc(r)}</b>" if r != f_reg else f'<b style="color:{COL_NIVEL[2]};">{esc(r)}</b>',
                              f"{x['cob0']:.1f} m", f"{x['cob1']:.1f} m", f"<b>{x['cob2']:.1f} m</b>",
                              f'<span style="color:{c_};font-weight:700;">{d_m:+.1f} m' + (f" ({d_m / x['cob1'] * 100:+.0f}%)" if x["cob1"] else "") + '</span>',
                              pill(int(x["niv0"]), True) + " → " + pill(int(x["niv1"]), True) + " → " + pill(int(x["niv2"]), True),
                              f"{x['pct1']:.0f}% → <b>{x['pct2']:.0f}%</b>"])
            fila2_izq, fila2_der = st.columns([1, 2.1])
            fila2_izq.html(dif_html)
            fila2_der.html(tarjeta("Cambios por región", "Cobertura (meses) y nivel de riesgo: hoy → sin acciones → con el plan · % del valor en Alto o Crítico",
                            tabla([("Región", "l"), ("Cobertura hoy", "r"), ("Sin acciones", "r"), ("Con el plan", "r"), ("Cambio vs sin acciones", "r"),
                                   ("Nivel: hoy → sin → con", "l"), ("% en riesgo", "r")], filas, fuente=13)))
            riesgo_p = plan[plan["nivel_pred"] >= 2].sort_values("valor_inv", ascending=False)
            n_mitad = int((riesgo_p["valor_inv"].cumsum() < riesgo_p["valor_inv"].sum() / 2).sum() + 1) if len(riesgo_p) else 0
            rec = [("Comprar con base en lo que se vende", f"Bajar a la mitad el inventario de los {int((plan['accion'] == 0).sum()):,} casos con exceso: comprar menos y promocionar."),
                   ("Actuar según cada región", "Bajío, Noroeste y Sur: comprar menos · Sureste: transferir lo que quepa y liquidar el resto · CDMX y Monterrey: asegurar abasto."),
                   ("Empezar por lo que más pesa", f"{n_mitad:,} casos concentran la mitad del dinero en riesgo (lista de prioridades, bloque B)."),
                   ("Revisar un solo número cada mes", f"El inventario sano, contra la meta de {META_SANO:.0f}%, y comparar cada trimestre el pronóstico contra lo que pasó.")]
            fila1_der.html(tarjeta("Recomendaciones", "Con base en el pronóstico",
                            f'<div style="display:grid;grid-template-columns:1fr;gap:14px;">' + "".join(
                                f'<div style="display:grid;grid-template-columns:36px 1fr;gap:10px;align-items:start;"><span style="font-size:26px;font-weight:800;color:#C5CDD6;line-height:1;">{i}</span>'
                                f'<div style="display:flex;flex-direction:column;gap:3px;"><span style="font-size:16px;font-weight:800;color:{NAVY};">{t}</span>'
                                f'<span style="font-size:13px;color:{GRIS};line-height:1.45;">{d}</span></div></div>' for i, (t, d) in enumerate(rec, 1)) + '</div>'))


# ──────────────────────────────────────────────────────────────────────────────
# Página 2 · Diagnóstico (descriptivo)
# ──────────────────────────────────────────────────────────────────────────────
with tab_diag:
    if abierta(tab_diag):
        if rango.empty:
            st.warning("No hay datos para los filtros seleccionados.")
        else:
            ventas, uds, esp = rango["sales_amount"].sum(), rango["units_sold"].sum(), rango["units_expected"].sum()
            inv = cierre["valor_inv"].sum()
            div_u, suf_u = (1e6, "M uds") if uds >= 1e6 else (1e3, "K uds") if uds >= 1e3 else (1, "uds")
            crec_uds = var(cur["units_sold"].sum(), prev["units_sold"].sum())
            crec_inv = (inv / cierre_prev["valor_inv"].sum() - 1) * 100 if len(cierre_prev) and cierre_prev["valor_inv"].sum() else None

            # 01 · KPIs generales ─────────────────────────────────────────────────────────────
            ancla("sa-kpis")
            st.html(grid([
                kpi_html("Ventas", dinero(ventas).replace(" M", "").replace(" K", ""), "M" if ventas >= 1e6 else "K",
                         var(cur["sales_amount"].sum(), prev["sales_amount"].sum()), True),
                kpi_html("Unidades vendidas", f"{uds / div_u:,.2f}" if div_u > 1 else f"{uds:,}", suf_u, crec_uds, True),
                kpi_html("Cumplimiento de venta", f"{uds / esp * 100:.1f}", "%",
                         var(cumpl(cur), cumpl(prev)) if cur_t else None, True),
                kpi_html("Valor del inventario al cierre", dinero(inv).replace(" M", "").replace(" K", ""), "M" if inv >= 1e6 else "K",
                         crec_inv, False),
                kpi_html("Inventario en Alto y Crítico", f"{alto(cierre):.1f}", "% del valor",
                         alto(cierre) - alto(cierre_prev) if len(cierre_prev) else None, False, sufijo=" pp"),
            ], 5))

            # 02 · Tendencia histórica ───────────────────────────────────────────────────────
            encabezado_seccion("02", "trend", "Inventario en riesgo · 2025 vs 2024",
                               "% del valor del inventario en Alto o Crítico, mes por mes", "sa-tendencia")
            s_dims = dims.groupby("t").apply(en_riesgo, include_groups=False).reindex(range(24), fill_value=0)
            s_ant, s_act = s_dims.loc[0:11].tolist(), s_dims.loc[12:23].tolist()
            n_peor = int(sum(b_ > a_ + .05 for a_, b_ in zip(s_ant, s_act)))
            st.html(tarjeta("% del inventario en riesgo por mes", "Rojo = 2025 · gris = 2024",
                            tendencia_svg(s_ant, s_act, 2024, 2025)))
            with st.expander("Ver evolución mensual de ventas y del inventario en riesgo"):
                st.plotly_chart(grafica_tendencia(por_mes, alto=320), width="stretch", key="diag_tend", config={"displayModeBar": False})

            # 03 · Análisis regional ─────────────────────────────────────────────────────────
            encabezado_seccion("03", "box", "Inventario en riesgo por región",
                               "% del valor en Alto o Crítico · pasa el mouse para ver detalle", "sa-regional")
            base_b = base_escenario(dims_sin_reg[dims_sin_reg["t"] == T1], None)
            res_b = resumen_regiones(base_b, False)
            izq, der = st.columns([1.55, 1])
            izq.html(tarjeta("Inventario en Alto o Crítico por región", f"Agua = % del valor del inventario en riesgo al cierre de {mes_hoy} · debajo, meses que le dura el inventario",
                            barco_svg(compartimentos(base_b), resaltar=None if f_reg == "Todas" else f_reg,
                                      detalle={r_: f"{v_:.0f} meses" for r_, v_ in cobertura_region(base_b).items()},
                                      info=tips_barco(res_b, False)), alto=420))
            alto_reg = cierre_sr = base_b[base_b["nivel_obs"] >= 2].groupby("Región")["valor_inv"].sum()
            alto_reg = alto_reg[alto_reg > 0].sort_values(ascending=False)
            der.html(tarjeta("Dinero en riesgo por región", "Valor del inventario en Alto o Crítico al cierre del periodo",
                             barras_h([(r, v, dinero(v)) for r, v in alto_reg.items()], color=COL_NIVEL[3]) if len(alto_reg)
                             else f'<span style="font-size:13px;color:{GRIS};">Ninguna región tiene inventario en Alto o Crítico.</span>', alto=420))
            rango_sr = dims_sin_reg[dims_sin_reg["t"].between(T0, T1)]
            res = rango_sr.groupby("Región").agg(v=("sales_amount", "sum"), u=("units_sold", "sum"), e=("units_expected", "sum")).sort_values("v", ascending=False)
            filas = []
            for r, x in res.iterrows():
                c = base_b[base_b["Región"] == r]
                filas.append([f"<b>{esc(r)}</b>" if r != f_reg else f'<b style="color:{COL_NIVEL[2]};">{esc(r)}</b>', dinero(x["v"]), pct(x["u"], x["e"]),
                              dinero(c["valor_inv"].sum()), f"<b>{dinero(res_b.loc[r, 'val0'])}</b>" if r in res_b.index else "—",
                              f"{res_b.loc[r, 'pct0']:.0f}%" if r in res_b.index else "—",
                              meses(c["Dias_Cobertura_Inventario"].median()) if len(c) else "—", pill(int(res_b.loc[r, "niv0"])) if r in res_b.index else ""])
            st.html(tarjeta("Comparativa por región", "Ordenada por ventas del periodo · cobertura mediana y nivel al cierre",
                             tabla([("Región", "l"), ("Ventas", "r"), ("Cumpl.", "r"), ("Inventario", "r"), ("$ en riesgo", "r"), ("% en riesgo", "r"),
                                    ("Cobertura", "r"), ("Nivel", "l")], filas)))

            # 04 · Categorías y subcategorías ────────────────────────────────────────────────
            encabezado_seccion("04", "layers", "Ventas y riesgo por subcategoría",
                               "% de combinaciones producto–región en Alto o Crítico", "sa-categorias")
            rango_c = dims_sin_cat[dims_sin_cat["t"].between(T0, T1)]
            cierre_c = dims_sin_cat[dims_sin_cat["t"] == T1]
            sub_v = rango_c.groupby("Subcategoría")["sales_amount"].sum().sort_values(ascending=False)
            sub_r = cierre_c.groupby("Subcategoría")["nivel_obs"].apply(lambda x: (x >= 2).mean() * 100)
            cat_de = rango_c.groupby("Subcategoría")["Categoría"].first()
            filtrado = f_cat != "Todas" or f_sub != "Todas" or f_prod != "Todos"
            sel = set(dims["Subcategoría"].unique()) if filtrado else set(sub_v.index[:2])
            mx_v = max(sub_v.max(), 1e-9) if len(sub_v) else 1
            filas_s = "".join(
                f'<div style="display:grid;grid-template-columns:110px 1fr 84px 78px;gap:12px;align-items:center;font-size:13px;padding:4px 6px;border-radius:8px;'
                f'{"background:#FBF1EE;" if s_ in sel else ""}"><span style="color:#3D4752;{"font-weight:800;color:" + NAVY + ";" if s_ in sel else ""}">{esc(s_)}</span>'
                f'<div style="height:12px;background:#F0F2F5;border-radius:6px;"><div style="height:12px;border-radius:6px;background:{NAVY if s_ in sel or not filtrado else "#B8C4D3"};width:{v / mx_v * 100:.1f}%;"></div></div>'
                f'<span style="text-align:right;font-weight:700;">{dinero(v)}</span>'
                f'<span style="text-align:right;font-weight:800;color:{COL_NIVEL[3] if sub_r.get(s_, 0) >= 50 else GRIS};">{sub_r.get(s_, 0):.0f}%</span></div>'
                for i, (s_, v) in enumerate(sub_v.items()))
            cab_s = (f'<div style="display:grid;grid-template-columns:110px 1fr 84px 78px;gap:12px;font-size:11px;font-weight:600;letter-spacing:.06em;'
                     f'text-transform:uppercase;color:#8A96A3;padding:0 6px;"><span>Subcategoría</span><span>Ventas del periodo</span><span></span>'
                     f'<span style="text-align:right;">En riesgo</span></div>')
            izq, der = st.columns([1.5, 1])
            izq.html(tarjeta("Ventas y riesgo por subcategoría", ("Todas las subcategorías · resaltado: " + esc(f_sub if f_sub != "Todas" else f_cat if f_cat != "Todas" else f_prod)
                                                                  if filtrado else "Resaltadas: las dos que más venden") + " · en riesgo = % de combinaciones producto–región en Alto o Crítico",
                             f'<div style="display:flex;flex-direction:column;gap:6px;">{cab_s}{filas_s}</div>'))
            cat_p = cierre_c.groupby("Categoría")["nivel_obs"].apply(lambda x: (x >= 2).mean() * 100).sort_values(ascending=False)
            cat_d = cierre_c[cierre_c["nivel_obs"] >= 2].groupby("Categoría")["valor_inv"].sum()
            cat_cob = cierre_c.groupby("Categoría")["Dias_Cobertura_Inventario"].median() / 30.4
            tot_r = cat_d.sum()
            filas_c = ""
            for pos, (c_, p_) in enumerate(cat_p.items(), 1):
                on = c_ == f_cat
                filas_c += (f'<div style="display:grid;grid-template-columns:22px 170px 1fr 46px;gap:10px;align-items:center;padding:6px 8px;border-radius:8px;'
                            f'{"background:#FBF1EE;" if on else ""}"><b style="color:{"#B03A2E" if pos == 1 else "#8A96A3"};font-size:15px;">{pos}</b>'
                            f'<span style="display:flex;flex-direction:column;font-size:13px;{"font-weight:800;color:" + NAVY + ";" if on else "color:#3D4752;"}">{esc(c_)}'
                            f'<span style="font-size:11px;font-weight:400;color:#8A96A3;">{dinero(cat_d.get(c_, 0))} · {cat_cob.get(c_, 0):.1f} meses</span></span>'
                            f'<div style="height:12px;background:#F0F2F5;border-radius:6px;"><div style="height:12px;border-radius:6px;width:{p_:.0f}%;'
                            f'background:{COL_NIVEL[3] if on or (f_cat == "Todas" and pos == 1) else "#D9A79F"};"></div></div>'
                            f'<b style="text-align:right;font-size:15px;color:{TINTA};">{p_:.0f}%</b></div>')
            sub_cat = (f"{esc(f_cat)} es la #{list(cat_p.index).index(f_cat) + 1} de {len(cat_p)} categorías más atoradas"
                       if f_cat in cat_p.index else "Ordenadas de más a menos atorada")
            der.html(tarjeta("¿Qué categoría está más atorada?", sub_cat + " · % de sus producto–región en Alto o Crítico · $ en riesgo · cobertura mediana",
                             f'<div style="display:flex;flex-direction:column;gap:4px;">{filas_c}</div>' if len(cat_p)
                             else f'<span style="font-size:13px;color:{GRIS};">Sin datos con estos filtros.</span>'))
            top_r = sub_r.sort_values(ascending=False).head(6)
            if len(top_r):
                der.html(tarjeta("Subcategorías con mayor % en riesgo", "% de sus combinaciones producto–región en Alto o Crítico",
                                 barras_h([(s_, v, f"{v:.0f}%") for s_, v in top_r.items()], color=COL_NIVEL[2])))
            with st.expander("Ver detalle por subcategoría"):
                filas = []
                for (cat, s_), x in rango.groupby(["Categoría", "Subcategoría"]).agg(v=("sales_amount", "sum"), u=("units_sold", "sum"),
                                                                                     e=("units_expected", "sum")).iterrows():
                    c = cierre[cierre["Subcategoría"] == s_]
                    filas.append((ORDEN_CATEGORIA.index(cat), -x["v"], [f'<span style="color:{GRIS};">{esc(cat)}</span>', f"<b>{esc(s_)}</b>", dinero(x["v"]),
                                  pct(x["u"], x["e"]), meses(c["Dias_Cobertura_Inventario"].median()) if len(c) else "—",
                                  f"<b>{int((c['nivel_obs'] >= 2).sum())} de {len(c)}</b>"]))
                filas = [f for *_, f in sorted(filas, key=lambda z: (z[0], z[1]))]
                st.html(tabla([("Categoría", "l"), ("Subcategoría", "l"), ("Ventas", "r"), ("Cumpl.", "r"), ("Cobertura", "r"), ("Alto + Crít.", "r")], filas))

            # 05 · Cumplimiento por nivel de riesgo ──────────────────────────────────────────
            encabezado_seccion("05", "alert", "Cumplimiento de venta por nivel de sobrestock",
                               "Unidades vendidas vs esperadas", "sa-cumplimiento")
            rangos = [f"≤ {CORTES[0]:.1f} meses", f"{CORTES[0]:.1f}–{CORTES[1]:.1f} meses", f"{CORTES[1]:.1f}–{CORTES[2]:.1f} meses", f"> {CORTES[2]:.1f} meses"]
            total_inv = cierre["valor_inv"].sum()
            cum_niv = {k: g["units_sold"].sum() / g["units_expected"].sum() * 100 for k, g in cierre.groupby("nivel_obs") if g["units_expected"].sum()}
            mx_c = max(cum_niv.values()) if cum_niv else 1
            barras_c = "".join(f'<div class="hx-barra" style="grid-template-columns:120px 1fr 70px;"><span style="font-weight:700;color:{COL_NIVEL[k]};">Nivel {n}</span><div>'
                               f'<i style="width:{cum_niv.get(k, 0) / mx_c * 100:.0f}%;background:{COL_NIVEL[k]};"></i></div>'
                               f'<b style="color:{COL_NIVEL[k] if k == 3 else TINTA};">{f"{cum_niv[k]:.0f}%" if k in cum_niv else "—"}</b></div>' for k, n in enumerate(NIVELES))
            izq, der = st.columns([1, 1.9])
            izq.html(tarjeta("Cumplimiento de venta", f"Cumplimiento de venta según el nivel al cierre de {mes_hoy}",
                             f'<div style="display:flex;flex-direction:column;gap:14px;">{barras_c}</div>', alto=236))
            tarjetas = []
            for k, n in enumerate(NIVELES):
                g = cierre[cierre["nivel_obs"] == k]
                cob = meses(g["Dias_Cobertura_Inventario"].median()) if len(g) else "—"
                tarjetas.append(f"""
                <div style="min-height:236px;height:100%;padding:14px 16px;background:#FFFFFF;border:1px solid #E3E7ED;border-top:4px solid {COL_NIVEL[k]};border-radius:12px;display:flex;flex-direction:column;justify-content:space-between;box-sizing:border-box;font-family:'Segoe UI',Inter,sans-serif;color:{TINTA};">
                  <span style="display:flex;flex-direction:column;gap:2px;"><b style="font-size:14px;">Nivel {n}</b><span style="font-size:11px;font-weight:600;color:{PILL[k][1]};">{rangos[k]}</span></span>
                  <span><span style="font-size:28px;font-weight:700;color:{NAVY};">{len(g):,}</span> <span style="font-size:12px;color:{GRIS};">producto–región</span></span>
                  <span style="font-size:12px;color:{GRIS};"><b style="color:{TINTA};">{dinero(g['valor_inv'].sum())}</b> · {pct(g['valor_inv'].sum(), total_inv)} del inventario</span>
                  <span style="display:flex;flex-direction:column;gap:4px;border-top:1px solid #EEF1F4;padding-top:10px;font-size:12px;color:{GRIS};">
                    <span>Cobertura mediana: <b style="color:{TINTA};">{cob}</b></span><span>Cumplimiento: <b style="color:{COL_NIVEL[k] if k == 3 else TINTA};">{pct(g['units_sold'].sum(), g['units_expected'].sum())}</b></span></span>
                </div>""")
            der.html(grid(tarjetas, 4, gap=10))

            # 06 · Lista prioritaria (consulta, al final de la hoja) ─────────────────────────────
            encabezado_seccion("06", "alert", "Producto–región con mayor sobrestock", "Meses de cobertura al ritmo actual de venta", "diag-sobrestock")
            with st.container(border=True):
                todas_d = st.toggle("Ver todas", key="diag_todas")
                peor = cierre.sort_values("Dias_Cobertura_Inventario", ascending=False)
                peor_v = peor if todas_d else peor.head(8)
                ant = dp.set_index(["region", "product_id", "t"])["Dias_Cobertura_Inventario"]
                filas = []
                for i, (_, f) in enumerate(peor_v.iterrows(), 1):
                    previo = ant.get((f["region"], f["product_id"], T1 - 1)) if T1 > 0 else None
                    if previo is None:
                        var_txt = '<span style="color:#8A96A3;">—</span>'
                    else:
                        dm_ = (f["Dias_Cobertura_Inventario"] - previo) / 30.4
                        var_txt = f'<span style="font-size:12px;font-weight:600;color:{"#B03A2E" if dm_ > 0 else "#1E7A47"};">{"▲ +" if dm_ >= 0 else "▼ "}{dm_:.1f} meses</span>'
                    filas.append([f'<span style="color:#8A96A3;">{i}</span>', f"<b>{esc(f['Producto'])}</b>", esc(f["Región"]), pill(int(f["nivel_obs"])),
                                  f"<b>{meses(f['Dias_Cobertura_Inventario'])}</b>", var_txt, dinero(f["valor_inv"]), pct(f["units_sold"], f["units_expected"])])
                st.html(f'<div style="font-family:Segoe UI,Inter,sans-serif;font-size:12px;color:{GRIS};margin-bottom:8px;">Ordenada de mayor a menor cobertura; la variación compara contra el mes anterior · {len(peor):,} producto–región</div>' +
                        tabla([("#", "l"), ("Producto", "l"), ("Región", "l"), ("Sobrestock", "l"), ("Cobertura", "r"), ("Variación", "r"),
                               ("Valor del inventario", "r"), ("Cumplimiento de venta", "r")], filas, alto_max=560 if todas_d else None, fuente=13))


# ──────────────────────────────────────────────────────────────────────────────
# Página 3 · Explorar (consulta puntual del modelo)
# ──────────────────────────────────────────────────────────────────────────────
with tab_exp:
    if abierta(tab_exp):
        encabezado_seccion("01", "search", "Consulta de pronósticos", "Por producto o región: nivel pronosticado, probabilidad y acción")
        if not PRODUCTOS_OK:
            st.info("No hay productos para los filtros seleccionados.")
        else:
            ancla("exp-producto")
            st.markdown("##### Consulta por producto")
            a, b, c = st.columns(3)
            prod_def = "Botas · P113" if "Botas · P113" in PRODUCTOS_OK else PRODUCTOS_OK[0]
            for _k, _ok in (("q_prod", PRODUCTOS_OK), ("q_reg", REGIONES_OK)):     # valor de un enlace ↗ que ya no aplica
                if _k in st.session_state and st.session_state[_k] not in _ok:
                    del st.session_state[_k]
            kw_p = {} if "q_prod" in st.session_state else {"index": PRODUCTOS_OK.index(prod_def)}
            kw_r = {} if "q_reg" in st.session_state else {"index": REGIONES_OK.index("Sureste") if "Sureste" in REGIONES_OK else 0}
            q_prod = a.selectbox("Producto", PRODUCTOS_OK, key="q_prod", **kw_p)
            q_reg = b.selectbox("Región", REGIONES_OK, key="q_reg", **kw_r)
            q_mes = c.selectbox("Mes base", MESES_OK, index=len(MESES_OK) - 1, format_func=etiqueta_mes, key="q_mes")
            fila = dp[(dp["Producto"] == q_prod) & (dp["Región"] == q_reg) & (dp["t"] == q_mes)].iloc[0]
            k, acc = int(fila["nivel_pred"]), int(fila["accion"])
            texto = texto_accion(fila, destinos(dp, q_mes))
            real = fila["nivel_real"]
            porque = [f"Cobertura del inventario en el mes base: {meses(fila['Dias_Cobertura_Inventario'])} al ritmo de venta vigente.",
                      f"Demanda esperada {DEMANDA[int(fila['demanda'])].lower()}: {int(fila['units_expected']):,} unidades mensuales.",
                      f"Nivel observado en el trimestre pronosticado: {NIVELES[int(real)]}." if pd.notna(real)
                      else "El trimestre pronosticado aún no tiene datos observados."]
            cuerpo = (f'<div style="display:flex;align-items:center;gap:12px;"><span style="font-size:13px;color:{GRIS};">Sobrestock pronosticado</span>{pill(k)}</div>'
                      f'<div style="display:flex;align-items:center;gap:12px;padding:12px 14px;border-radius:10px;background:#F4F6F9;border-left:4px solid {COL_ACCION[acc]};">'
                      f'{punto(COL_ACCION[acc], 12)}<span style="display:flex;flex-direction:column;gap:2px;"><span style="font-size:16px;font-weight:700;">{esc(texto)}</span>'
                      f'<span style="font-size:12px;color:#3D4752;">{QUE_HACER[acc]}</span></span></div>'
                      '<ul style="margin:0;padding-left:18px;font-size:13px;color:#3D4752;display:flex;flex-direction:column;gap:6px;">' +
                      "".join(f"<li>{esc(w)}</li>" for w in porque) + "</ul>")
            izq, der = st.columns(2)
            izq.html(tarjeta("Resultado del pronóstico", f"{q_prod} · {q_reg}", cuerpo, alto=320))
            probs = [fila[f"p_{n}"] for n in NIVELES]
            segmentos = "".join(f'<div title="{NIVELES[i]}: {p:.0%}" style="width:{p * 100:.2f}%;background:{COL_NIVEL[i]};display:flex;align-items:center;'
                                f'justify-content:center;color:#FFFFFF;font-size:12px;font-weight:700;">{f"{p:.0%}" if p >= .08 else ""}</div>'
                                for i, p in enumerate(probs))
            leyenda = "".join(f'<span style="display:inline-flex;align-items:center;gap:6px;">{punto(COL_NIVEL[i])}{NIVELES[i]} {p:.0%}</span>'
                              for i, p in enumerate(probs))
            der.html(tarjeta("Probabilidad por nivel", "Probabilidad del pronóstico",
                             f'<div style="font-size:15px;color:{GRIS};">El modelo pronostica <b style="font-size:24px;color:{COL_NIVEL[k]};">{NIVELES[k]}</b> '
                             f'con <b style="font-size:24px;color:{TINTA};">{probs[k]:.0%}</b> de probabilidad</div>'
                             f'<div style="display:flex;height:30px;border-radius:8px;overflow:hidden;background:#F0F2F5;">{segmentos}</div>'
                             f'<div style="display:flex;gap:18px;flex-wrap:wrap;font-size:12px;color:#3D4752;">{leyenda}</div>', alto=320))

            st.markdown("##### Consulta por región")
            a, b = st.columns(2)
            r_reg = a.selectbox("Región", REGIONES_OK, index=REGIONES_OK.index("Noroeste") if "Noroeste" in REGIONES_OK else 0, key="r_reg")
            r_mes = b.selectbox("Mes base", MESES_OK, index=len(MESES_OK) - 1, format_func=etiqueta_mes, key="r_mes")
            reg = dims[(dims["Región"] == r_reg) & (dims["t"] == r_mes)].sort_values(["nivel_pred", "Dias_Cobertura_Inventario"], ascending=False)
            dm = destinos(dp, r_mes)
            conteo = [int((reg["nivel_pred"] == i).sum()) for i in range(4)]
            izq, der = st.columns(2)
            total_r = max(sum(conteo), 1)
            mini = [f'<div style="padding:12px 14px;border:1px solid #E3E7ED;border-top:3px solid {COL_NIVEL[i]};border-radius:10px;display:flex;flex-direction:column;gap:4px;">'
                    f'<span style="font-size:12px;font-weight:700;color:{PILL[i][1]};">{NIVELES[i]}</span>'
                    f'<span style="font-size:26px;font-weight:700;color:{NAVY};">{n}</span>'
                    f'<span style="font-size:11px;color:{GRIS};">{n / total_r:.0%} de los productos</span></div>' for i, n in enumerate(conteo)]
            izq.html(tarjeta("Productos por nivel de sobrestock", f"Número de productos por nivel pronosticado en {r_reg}",
                             grid(mini, 2, gap=10), alto=400))
            filas_r = [[f"<b>{esc(f['Producto'])}</b>", pill(int(f["nivel_pred"])),
                        f'<span style="display:inline-flex;align-items:center;gap:7px;">{punto(COL_ACCION[f["accion"]])}{esc(texto_accion(f, dm))}</span>']
                       for _, f in reg.iterrows()]
            der.html(tarjeta("Productos de la región", "Ordenados de mayor a menor nivel de sobrestock",
                             tabla([("Producto", "l"), ("Sobrestock", "l"), ("Acción recomendada", "l")], filas_r, alto_max=290), alto=400))


# ──────────────────────────────────────────────────────────────────────────────
# Pie de página
# ──────────────────────────────────────────────────────────────────────────────
with st.expander("Metodología y definiciones"):
    st.html(f"""
<div style="padding:2px;font-family:'Segoe UI',Inter,sans-serif;font-size:12px;color:{GRIS};line-height:1.7;">
  <div><b style="color:{TINTA};">Niveles de sobrestock</b> (meses que tardaría en venderse el inventario): Bajo ≤ {CORTES[0]:.1f} · Medio {CORTES[0]:.1f}–{CORTES[1]:.1f} · Alto {CORTES[1]:.1f}–{CORTES[2]:.1f} · Crítico &gt; {CORTES[2]:.1f}. En el Plan de acción es el nivel pronosticado para el trimestre siguiente; en el Diagnóstico, el nivel observado.</div>
  <div><b style="color:{TINTA};">Acciones:</b> Reducir compras = Alto, o Crítico con demanda esperada baja · Transferir = Crítico con demanda media o alta · Reabastecer = Bajo con demanda alta · Mantener = el resto.</div>
  <div><b style="color:{TINTA};">Cálculos:</b> ventas, unidades y cumplimiento se acumulan en el rango de fechas; el inventario (restante × precio de lista) se toma solo del último mes del rango, sin acumular meses. El plan corresponde al trimestre siguiente al último mes del rango.</div>
  <div><b style="color:{TINTA};">Fuente:</b> data_DanuStore_Equipo6_Mensual.csv. Pronóstico: red neuronal de la Etapa 5.1. Elaborado por Nexxus Consulting.</div>
</div>""")


# ── Navegación de la presentación: barra flotante y bajada a la sección destino ──
barra_navegacion()
barra_presentacion()
bajar_a_ancla()
