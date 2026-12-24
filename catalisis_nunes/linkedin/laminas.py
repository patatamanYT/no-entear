"""PDF para LinkedIn: "¿Y ese quién es?". Correr desde catalisis_nunes/: python linkedin/laminas.py"""
import sys
sys.argv = [sys.argv[0], '0']
exec(open('valiente/laminas.py').read().split('# 1 y 9: videos.py')[0])
import numpy as np
from PIL import ImageFilter
v_ = open('valiente/videos.py').read(); exec(v_[v_.index('def recorte(an'):v_.index('def armar(')]); nunes = recorte
SOLO, OUT, N, ENC = [], 'linkedin', 6, 'DATOS DEL FUTBOL PARA TODOS'

# 1. La pregunta
s = V(1)
s.t(X0 - 6, 236, '“¿Y ese', 142, 'heavy'); s.t(X0 - 6, 388, 'quién es?”', 142, 'heavy')
s.t(X0, 600, 'Me lo preguntó', 40, 'bold'); s.t(X0, 652, 'mi papá.', 40, 'bold')
s.t(X0, 740, 'Le contesté', 40, 'bold'); s.t(X0, 792, 'con datos.', 40, 'bold')
s.t(X0, 1317, 'Foto: Club Tigres', 19, c='#7a756c', family=MONO)
an, y = 740, 470; s.img(nunes(an, 1342 - y), 332, y, an, 1342 - y); s.fin()

# 2. Quién es
s = V(2)
s.tit('Es Tiago Nunes,', 'nuevo técnico de Tigres', 172, 76)
s.sub('Brasileño, 46 años. Casi nadie lo conocía aquí.', 'Esto encontré de sus ocho clubes:')
for i, (n, a, b) in enumerate((('8', 'clubes', 'en ocho años'), ('210', 'partidos', 'de liga revisados'), ('2', 'títulos grandes', 'con Athletico'))):
    x = X0 + i * 324; s.caja_px(x, 410, 304, 230); s.t(x + 152, 520, n, 104, 'heavy', AZUL, 'center'); s.t(x + 152, 572, a, 30, 'bold', ha='center'); s.t(x + 152, 608, b, 24, c=TXT, ha='center')
s.caja_px(X0, 664, W, 380)
for i, c in enumerate(('Athletico', 'Corinthians', 'Grêmio', 'Ceará', 'Sporting Cristal', 'Botafogo', 'U. Católica', 'LDU Quito')):
    x, y = X0 + 119 + (i % 4) * 238, 734 + (i // 4) * 180; s.esc(c, x, y, 44); s.t(x, y + 78, c, 24, 'medium', ha='center')
s.cierre('Su patrón: con tiempo, funciona.', ['En las cuatro etapas donde duró sacó 1.7 puntos por partido.', 'En las cuatro cortas, 1.0.'], 'azul', 1072)
s.notas('Datos: FotMob, solo liga. Títulos: Wikipedia.'); s.fin()

# 3. El mismo dato
s = V(3)
s.tit('El mismo dato,', 'dicho de dos formas', 172, 80)
s.sub('Los números son para quien los estudia.', 'Las ideas son para todos.')
s.caja_px(X0, 420, W, 250, borde=GRIS, lw=2.2); s.t(X0 + 34, 472, 'COMO LO DICE LA TABLA', 23, 'heavy', TXT)
s.t(X0 + 34, 540, '0.49 pases clave por 90 minutos,', 37, 'medium', TXT); s.t(X0 + 34, 592, 'último lugar entre 18 equipos.', 37, 'medium', TXT)
s.t(540, 748, '↓', 64, 'heavy', ha='center')
s.caja_px(X0, 784, W, 262, borde=AZUL, relleno='#e3ecfb', lw=2.6); s.t(X0 + 34, 838, 'COMO LO PLATICAS EN LA COMIDA', 23, 'heavy', AZUL)
s.t(X0 + 34, 916, 'Los laterales de Tigres', 50, 'heavy'); s.t(X0 + 34, 980, 'casi no generan peligro.', 50, 'heavy')
s.t(X0, 1140, 'Ese es el objetivo: que lo entienda', 38, 'bold'); s.t(X0, 1190, 'hasta quien nunca ve una tabla.', 38, 'bold')
s.notas('Datos: FotMob, Apertura 2026, fase regular.'); s.fin()

# 4. Primer scouting
s = V(4)
s.tit('Mi primer intento', 'de scouting', 172, 82)
s.sub('¿Qué lateral le serviría a Tigres con Nunes?', 'Califiqué a cinco del 1 al 10.')
for i, (k, nom, club, e, no) in enumerate((('loor', 'Layan Loor', 'Independiente del Valle', None, 8.0), ('nevarez', 'Francisco Nevárez', 'Juárez', 'FC Juárez', 7.0), ('duarte', 'Anderson Duarte', 'San Luis', '', 6.5), ('eche', 'Emmanuel Echeverría', 'Santos', '', 6.5), ('eder', 'Éder López', 'Juárez', '', 6.3))):
    y = 404 + i * 126; s.caja_px(X0, y, W, 112, borde=AZUL if i == 0 else C.PANEL_EDGE, lw=2.6 if i == 0 else 1.4)
    s.cara(k, X0 + 16, y + 12, 88); s.t(X0 + 126, y + 52, nom, 32, 'heavy'); s.t(X0 + 126, y + 86, club, 24, c=TXT)
    s.barra(560, y + 41, 300, no / 10, AZUL if i == 0 else GRIS, 28); s.t(986, y + 72, f'{no:.1f}', 46, 'heavy', AZUL if i == 0 else C.INK, 'right')
s.cierre('Encontrar buenos números es lo fácil.', ['Lo difícil es preguntarte si de verdad podría llegar,', 'y aceptar lo que los datos no te dicen.'], 'azul', 1058)
s.notas('Generar vale 40%, llegar 20% y defender 40%: pesos míos.', 'Loor juega en Ecuador. Son propuestas, no rumores. Datos: FotMob.'); s.fin()

# 5. La pizarra
s = V(5)
s.tit('Y cómo juegan', 'sus equipos', 172, 82)
s.sub('Una pizarra animada de un minuto, con mi voz.', 'Suben los laterales y los extremos se meten por dentro.')
s.img(Image.open('linkedin/pizarra.png').convert('RGB').crop((40, 405, 1040, 1490)), X0 + 126, 392, 700, 760, 22)
s.t(540, 1218, 'Sin palabras raras: qué hacen y para qué sirve.', 34, 'bold', ha='center')
s.notas('Movimientos ilustrativos, basados en datos y prensa.'); s.fin()

# 6. Cierre
s = V(6)
lg = Image.open('parte4/rec/logo_catalisis.png').convert('RGBA'); s.img(lg, 300, 130, 480, 480)
s.t(540, 716, 'Datos del futbol', 92, 'heavy', ha='center'); s.t(540, 818, 'para todos', 92, 'heavy', ha='center')
s.t(540, 912, 'Junté dos cosas que me apasionan:', 36, 'medium', TXT, 'center'); s.t(540, 960, 'los deportes y los datos.', 36, 'medium', TXT, 'center')
s.caja_px(270, 1030, 540, 100, borde=AZUL, relleno='#e3ecfb', lw=2.6); s.t(540, 1094, '@catalisisft', 42, 'heavy', ha='center')
s.t(540, 1230, 'Papá, ya te puedo contestar quién es.', 34, 'bold', ha='center'); s.fin()

P = [Image.open(f'linkedin/{i:02d}.png').convert('RGB') for i in range(1, 7)]
P[0].save('linkedin/Y_ese_quien_es.pdf', save_all=True, append_images=P[1:], resolution=144, quality=95)
g = Image.new('RGB', (2160, 1800))
for i, p in enumerate(P): g.paste(p.resize((720, 900)), (i % 3 * 720, i // 3 * 900))
g.save('/tmp/claude-0/s/646438261014/scratchpad/li.png')
