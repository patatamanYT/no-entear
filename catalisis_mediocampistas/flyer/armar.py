exec(open('piezas.py').read())
P=PIEZAS
INK='#16151a'
def foot(color, last=False):
    return (f'<div class="foot" style="color:{color}"><span>Liga MX · Apertura 2026</span>'
            f'<b class="logo">catálisis</b><span>{"" if last else "Desliza →"}</span></div>')
tick=lambda c:f'<div class="tk" style="border-color:{c}"><svg viewBox="0 0 40 40"><path d="M8,21 L17,30 L33,10" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="square"/></svg></div>'

slides=[
('01-se-busca','Portada', '#e0603c', INK, f'''
<h1 class="d" style="top:90px;left:60px;width:960px;font-size:100px">Se busca: mediocampista con cuatro piernas.</h1>
<p style="top:530px;left:60px;width:900px;font-size:46px">En la Liga MX, casi nadie recupera y crea a la vez.</p>
<div class="art" style="left:40px;top:690px;width:1000px;height:540px">{P['jugador']}</div>'''),
('02-once-de-61','Dato', '#2f6fd0', '#ffffff', f'''
<div class="d" style="top:80px;left:52px;font-size:400px;line-height:1">11</div>
<p class="d" style="top:230px;left:610px;width:420px;font-size:72px;line-height:1.05">de 61 medio&shy;campistas</p>
<p style="top:530px;left:60px;width:940px;font-size:46px">con 600+ minutos están arriba del típico en recuperar y también en crear.</p>
<p style="top:710px;left:60px;font-size:30px;font-weight:700">Cada punto es un mediocampista.</p>
<div class="art" style="left:60px;top:770px;width:960px;height:460px">{P['puntos']}</div>'''),
('03-sanabria','Recupera', '#1f9d55', INK, f'''
<div class="d" style="top:75px;left:52px;font-size:300px;line-height:1">5.5</div>
<h2 class="d" style="top:430px;left:60px;width:500px;font-size:68px">Sergio Sanabria, la aspiradora</h2>
<p style="top:690px;left:60px;width:480px;font-size:40px">Recupera 5.5 balones por partido, más que nadie. Solo 5 pases suyos terminaron en tiro.</p>
<p style="top:1080px;left:60px;font-size:28px;font-weight:700">Puebla · 708 minutos</p>
<div class="art" style="left:560px;top:380px;width:520px;height:840px">{P['aspiradora']}</div>'''),
('04-brunetta','Crea', '#d99a1e', INK, f'''
<div class="d" style="top:75px;left:52px;font-size:300px;line-height:1">54</div>
<h2 class="d" style="top:430px;left:540px;width:480px;font-size:68px">Juan Brunetta, la llave abierta</h2>
<p style="top:690px;left:540px;width:480px;font-size:40px">54 pases suyos terminaron en tiro: nadie en la liga dio más. Recuperó 11 balones en todo el torneo.</p>
<p style="top:1080px;left:540px;font-size:28px;font-weight:700">Tigres · 1,388 minutos</p>
<div class="art" style="left:0;top:360px;width:520px;height:860px">{P['llave']}</div>'''),
('05-torres','Completo', '#7c4ddb', '#ffffff', f'''
<h2 class="d" style="top:80px;left:60px;width:960px;font-size:96px">Óliver Torres, la navaja suiza</h2>
<p style="top:320px;left:60px;font-size:30px;font-weight:700">Monterrey · 1,096 minutos</p>
<ul style="top:420px;left:60px;width:560px">
<li>{tick('#fff')}40 balones recuperados</li><li>{tick('#fff')}32 pases que terminaron en tiro</li><li>{tick('#fff')}6 asistencias</li></ul>
<p style="top:930px;left:60px;width:540px;font-size:36px">Le siguen: Homenchenko, Gorriarán, Márquez, Palavecino y Padilla.</p>
<div class="art" style="left:540px;top:360px;width:540px;height:800px">{P['navaja']}</div>'''),
('06-tigres','Tigres', INK, '#ffffff', f'''
<h2 class="d" style="top:80px;left:60px;width:960px;font-size:96px">En Tigres, el 54 se repite</h2>
<div class="card" style="top:400px;left:60px;width:960px;height:600px">
 <div class="row" style="top:50px"><div class="d n">54</div><div><p class="big">balones recuperados</p><p class="who">Fernando Gorriarán</p></div></div>
 <div class="rule" style="top:298px"></div>
 <div class="row" style="top:340px"><div class="d n">54</div><div><p class="big">pases que terminaron en tiro</p><p class="who">Juan Brunetta</p></div></div>
</div>
<p style="top:1050px;left:60px;width:960px;font-size:38px">Gorriarán recupera y crea. Brunetta crea, pero casi no recupera.</p>'''),
('07-cierre','Cierre', '#5b2fc0', '#ffffff', f'''
<h2 class="d" style="top:90px;left:60px;width:960px;font-size:104px">¿Qué medio&shy;campista te llevas a tu equipo?</h2>
<p style="top:640px;left:60px;width:900px;font-size:44px">Coméntalo y comparte el carrusel con quien siempre defiende a su contención.</p>
<div class="logo" style="position:absolute;top:870px;left:60px;font-size:150px;line-height:1">catálisis</div>
<p style="top:1080px;left:60px;width:960px;font-size:26px">Datos: FotMob / FootyMetrics · fase regular J1–17 · mediocampistas con 600+ minutos</p>'''),
]
board=''.join(f'''
  <figure style="margin:0">
    <div class="cell"><div class="slide" data-name="{n}" style="background:{bg};color:{fg}">{body}{foot(fg, i==len(slides)-1)}</div></div>
    <figcaption class="cap">{i+1}. {cap}</figcaption>
  </figure>''' for i,(n,cap,bg,fg,body) in enumerate(slides))

html=open('plantilla.html').read().replace('<!--BOARD-->',board)
open('carousel.html','w').write(html)
print('ok', len(html))
