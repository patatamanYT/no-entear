# === Celda: genera Tablero_Olympic.html (tablero Streamlit en un solo archivo, corre con stlite) ===
# Pégala DESPUÉS de la celda %%writefile app.py y ejecútala.
import json, os
from pathlib import Path

# --- Ajustables (PLACEHOLDER: confirmar versión de stlite y librerías) ---
STLITE_VER = "1.13.0"                       # PLACEHOLDER: versión de @stlite/browser
REQUIREMENTS = ["scikit-learn", "plotly"]   # PLACEHOLDER: librerías que usa app.py (sin streamlit/pandas/numpy)

APP = Path("app.py")
CSV_NOMBRE = "data_DanuStore_Equipo6_Mensual.csv"
SALIDA = Path("Tablero_Olympic.html")

# --- Buscar app.py y el CSV ---
if not APP.exists():
    raise FileNotFoundError("No encontré app.py. Ejecuta primero la celda %%writefile app.py.")

def buscar_csv(nombre):
    if Path(nombre).exists():                          # 1) carpeta actual
        return Path(nombre)
    for raiz, saltar in (("/content", {"drive"}), ("/content/drive", set())):
        if not os.path.isdir(raiz):
            continue
        for carpeta, subs, archivos in os.walk(raiz):  # 2) /content, 3) /content/drive
            if carpeta == raiz:
                subs[:] = [s for s in subs if s not in saltar]
            if nombre in archivos:
                return Path(carpeta) / nombre
    return None

csv = buscar_csv(CSV_NOMBRE)
if csv is None:
    raise FileNotFoundError(f"No encontré {CSV_NOMBRE} en la carpeta actual, /content ni /content/drive. "
                            "Súbelo a Colab o monta tu Drive.")
print("CSV:", csv)

# --- Configuración de Streamlit (.streamlit/config.toml si existe) ---
config = {"theme.base": "light"}
toml_path = Path(".streamlit/config.toml")
if toml_path.exists():
    try:
        import tomllib
        def aplanar(d, pre=""):
            for k, v in d.items():
                if isinstance(v, dict):
                    yield from aplanar(v, f"{pre}{k}.")
                else:
                    yield f"{pre}{k}", v
        config = dict(aplanar(tomllib.loads(toml_path.read_text(encoding="utf-8"))))
        print("Config:", config)
    except Exception as e:
        print("No pude leer config.toml, uso tema claro:", e)

def js(texto):  # cadena JS segura dentro de <script>
    return json.dumps(texto, ensure_ascii=False).replace("</", "<\\/")

cfg_js = json.dumps(config, ensure_ascii=False).replace("</", "<\\/")

html = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Movimiento de Inventario - DanuStore</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@stlite/browser@{STLITE_VER}/build/stlite.css">
<style>#carga{{position:fixed;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;
font-family:'Segoe UI',Inter,sans-serif;color:#1F3A5F;background:#F7F8FA;z-index:0}}#carga b{{font-size:22px}}#carga span{{color:#6B7785;font-size:14px}}</style>
</head><body>
<div id="carga"><b>Cargando tablero…</b><span>La primera vez tarda 1–2 minutos (descarga Python en el navegador y entrena el modelo).</span></div>
<div id="root"></div>
<script type="module">
import {{ mount }} from "https://cdn.jsdelivr.net/npm/@stlite/browser@{STLITE_VER}/build/stlite.js";
mount({{
  requirements: {json.dumps(REQUIREMENTS)},
  entrypoint: "app.py",
  streamlitConfig: {cfg_js},
  files: {{
    "app.py": {js(APP.read_text(encoding="utf-8"))},
    "{csv.name}": {js(csv.read_text(encoding="utf-8"))},
  }},
}}, document.getElementById("root"));
</script></body></html>"""

SALIDA.write_text(html, encoding="utf-8")
print(f"Listo: {SALIDA.resolve()} ({SALIDA.stat().st_size / 1e6:.1f} MB)")

try:
    from google.colab import files
    files.download(str(SALIDA))
except Exception:
    print("(Fuera de Colab: descarga el archivo manualmente)")
