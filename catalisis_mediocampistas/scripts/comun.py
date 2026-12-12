"""
Piezas compartidas: paleta, tipografía y escudos de Wikipedia.
Lo importan grafico.py y portada.py.
"""
import io
import os
import re
import glob
import json
import time
import subprocess
import urllib.request
import urllib.parse

import numpy as np
from matplotlib import font_manager
from PIL import Image

# ── Paleta (estilo ballity.com: crema cálido, tinta casi negra, acentos saturados) ──
BG, CARD_EDGE = '#f4f1ec', '#e6e1d8'
PANEL, PANEL_EDGE = '#fcfbf8', '#e8e3da'
GRID = '#ece8e0'
INK, INK_SUB, INK_MUTED = '#16151a', '#6a655d', '#9a958c'
NEUTRO_TXT = '#55514b'
VS_GRIS = '#aaa498'

# Colores de grupo: (borde/píldora, relleno). Se piden por nombre en la configuración.
COLORES = {
    'morado':  ('#7c4ddb', '#efe9fb'),
    'ambar':   ('#d99a1e', '#fbf1dc'),
    'naranja': ('#e0603c', '#fbe6de'),
    'verde':   ('#1f9d55', '#e3f3e8'),
    'azul':    ('#2f6fd0', '#e3ecfa'),
    'gris':    ('#6b7280', '#eceef1'),
    'rosa':    ('#c2417a', '#f8e3ec'),
    'cafe':    ('#8a6d3b', '#f1eadf'),
}


def espaciado(txt):
    """Simula letter-spacing (matplotlib no lo soporta) con espacios finos."""
    return ' '.join(txt)


def preparar_fuentes():
    """Inter + JetBrains Mono si existen; en Colab intenta instalarlas. Si no, DejaVu."""
    nombres = {f.name for f in font_manager.fontManager.ttflist}
    if 'Inter' not in nombres and os.path.exists('/content'):  # Colab
        subprocess.run('apt-get -qq install -y fonts-inter fonts-jetbrains-mono > /dev/null 2>&1', shell=True)
        for ruta in glob.glob('/usr/share/fonts/**/*.[ot]tf', recursive=True):
            if 'Inter' in ruta or 'JetBrains' in ruta:
                font_manager.fontManager.addfont(ruta)
        nombres = {f.name for f in font_manager.fontManager.ttflist}
    return ('Inter' if 'Inter' in nombres else 'DejaVu Sans',
            'JetBrains Mono' if 'JetBrains Mono' in nombres else 'DejaVu Sans Mono')


# ── Escudos ─────────────────────────────────────────────────────────────────────
# Nombre del equipo en el CSV -> artículo en en.wikipedia.org (Liga MX).
# Para otra liga, agrega sus equipos aquí o pásalos en la configuración ("wiki_articulos").
WIKI_ARTICULOS = {
    'América': 'Club América', 'Atlante': 'Atlante F.C.', 'Atlas': 'Atlas F.C.',
    'Atlético San Luis': 'Atlético San Luis', 'Cruz Azul': 'Cruz Azul', 'FC Juárez': 'FC Juárez',
    'Guadalajara': 'C.D. Guadalajara', 'León': 'Club León', 'Monterrey': 'C.F. Monterrey',
    'Necaxa': 'Club Necaxa', 'Pachuca': 'C.F. Pachuca', 'Puebla': 'Club Puebla',
    'Querétaro': 'Querétaro F.C.', 'Santos Laguna': 'Club Santos Laguna', 'Tijuana': 'Club Tijuana',
    'Toluca': 'Deportivo Toluca F.C.', 'UANL': 'Tigres UANL', 'UNAM': 'Club Universidad Nacional',
}
ALIAS_EQUIPO = {'Pumas UNAM': 'UNAM', 'Pumas': 'UNAM', 'Tigres': 'UANL', 'Chivas': 'Guadalajara',
                'Rayados': 'Monterrey'}

UA = {'User-Agent': 'LigaMXChartBot/1.0 (data visualization script)'}
WIKI_API = 'https://en.wikipedia.org/w/api.php'


def equipo_actual(team, manual=None):
    """'A / B' significa que jugó en A y luego se fue a B: se usa el último, salvo ajuste manual."""
    manual = manual or {}
    if team in manual:
        return manual[team]
    ultimo = str(team).split(' / ')[-1].strip()
    return ALIAS_EQUIPO.get(ultimo, ultimo)


def _http(url, data=None, intentos=6):
    for i in range(intentos):
        try:
            req = urllib.request.Request(url, data=data, headers=UA)
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read()
        except urllib.error.HTTPError as e:  # Wikipedia limita con 429
            if e.code in (429, 503) and i < intentos - 1:
                time.sleep(min(int(e.headers.get('retry-after') or 0) or 5 * (i + 1), 60))
                continue
            raise


def _wiki_api(**params):
    params.update(format='json', formatversion=2)
    return json.loads(_http(WIKI_API, data=urllib.parse.urlencode(params).encode()))


def descargar_escudos(equipos, carpeta='escudos', articulos=None):
    """Escudo del infobox de cada club, en PNG. Se guarda en `carpeta` para no repetir descargas."""
    articulos = {**WIKI_ARTICULOS, **(articulos or {})}
    os.makedirs(carpeta, exist_ok=True)
    faltan = [e for e in equipos if e in articulos and not os.path.exists(os.path.join(carpeta, f'{e}.png'))]
    sin_articulo = [e for e in equipos if e not in articulos]
    if sin_articulo:
        print(f'AVISO: sin artículo de Wikipedia para {sin_articulo} (se dibujarán círculos)')
    if not faltan:
        return
    print(f'Descargando {len(faltan)} escudos de Wikipedia…')
    d = _wiki_api(action='query', titles='|'.join(articulos[e] for e in faltan), prop='revisions',
                  rvprop='content', rvslots='main', redirects=1)
    mapa = {r['from']: r['to'] for r in d['query'].get('normalized', []) + d['query'].get('redirects', [])}
    paginas = {p['title']: p for p in d['query']['pages']}
    archivo = {}
    for e in faltan:
        t = articulos[e]
        t = mapa.get(mapa.get(t, t), mapa.get(t, t))
        pag = paginas.get(t, {})
        if 'revisions' not in pag:
            print(f'  · sin artículo para {e}')
            continue
        m = re.search(r'\|\s*(?:image|logo|crest)\s*=\s*(?:\[\[)?(?:File:|Image:)?\s*'
                      r'([^|\]\n{}]+?\.(?:svg|png|jpg|gif))', pag['revisions'][0]['slots']['main']['content'], re.I)
        if m:
            archivo[e] = 'File:' + m.group(1).strip().replace('_', ' ')
    if not archivo:
        return
    d2 = _wiki_api(action='query', titles='|'.join(archivo.values()), prop='imageinfo', iiprop='url', iiurlwidth=256)
    mapa2 = {n['from']: n['to'] for n in d2['query'].get('normalized', [])}
    urls = {p['title']: (p.get('imageinfo') or [{}])[0].get('thumburl') for p in d2['query']['pages']}
    for e, f in archivo.items():
        url = urls.get(mapa2.get(f, f))
        if not url:
            continue
        # Mismo archivo desde upload.wikimedia.org (algunos proxies bloquean thumb.wikimedia.org)
        url = url.split('?')[0].replace('://thumb.wikimedia.org/', '://upload.wikimedia.org/')
        Image.open(io.BytesIO(_http(url))).convert('RGBA').save(os.path.join(carpeta, f'{e}.png'))
        time.sleep(1.0)


def cargar_escudo(equipo, carpeta='escudos', alto_px=160):
    ruta = os.path.join(carpeta, f'{equipo}.png')
    if not os.path.exists(ruta):
        return None
    img = Image.open(ruta).convert('RGBA')
    img = img.crop(img.getbbox())
    w, h = img.size
    s = alto_px / max(w, h)
    return np.asarray(img.resize((max(1, round(w * s)), max(1, round(h * s))), Image.LANCZOS))


def guardar_1080(ruta_png):
    """Copia exacta 1080×1350 para Instagram (IG reescala todo a 1080 de ancho)."""
    salida = ruta_png.replace('.png', '_1080.png')
    Image.open(ruta_png).convert('RGB').resize((1080, 1350), Image.LANCZOS).save(salida)
    return salida
