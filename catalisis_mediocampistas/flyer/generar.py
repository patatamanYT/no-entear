import math
INK='#16151a'; W='#ffffff'
def ball(cx,cy,r):
    pts=[(cx+r*.4*math.cos(math.radians(-90+72*i)),cy+r*.4*math.sin(math.radians(-90+72*i))) for i in range(5)]
    poly=' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)
    lines=''.join(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{cx+(x-cx)*2.4:.1f}" y2="{cy+(y-cy)*2.4:.1f}" stroke="{INK}" stroke-width="{r*.08:.1f}"/>' for x,y in pts)
    return f'<g><circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="{r*.1:.1f}"/>{lines}<polygon points="{poly}" fill="{INK}"/></g>'
def speed(x,y,n=3,dx=-70,gap=22,sw=8):
    return ''.join(f'<line x1="{x}" y1="{y+i*gap}" x2="{x+dx}" y2="{y+i*gap}" stroke="{INK}" stroke-width="{sw}" stroke-linecap="round"/>' for i in range(n))
def leg(pts,skin='#b8774a'):
    d='M'+' L'.join(f'{x},{y}' for x,y in pts)
    (x1,y1),(x2,y2)=pts[-2],pts[-1]
    # calcetín: último tramo en blanco, bota al final
    t=0.55; sx,sy=x1+(x2-x1)*t,y1+(y2-y1)*t
    return (f'<path d="{d}" fill="none" stroke="{skin}" stroke-width="40" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M{sx:.0f},{sy:.0f} L{x2},{y2}" stroke="#fff" stroke-width="42" stroke-linecap="round"/>'
            f'<circle cx="{x2}" cy="{y2}" r="30" fill="{INK}"/>')

jugador=f'''<svg viewBox="0 0 1000 760" preserveAspectRatio="xMidYMax meet">
<line x1="0" y1="742" x2="1000" y2="742" stroke="{INK}" stroke-width="8"/>
{ball(70,700,40)}{speed(150,640,3,90,24)}
{ball(900,470,46)}{speed(830,430,3,-90,28)}
{leg([(455,450),(330,560),(150,690)])}
{leg([(480,470),(470,600),(465,710)])}
{leg([(525,470),(540,600),(550,710)])}
{leg([(550,450),(680,500),(820,470)])}
<rect x="420" y="380" width="160" height="100" fill="{INK}"/>
<path d="M400,190 L600,190 L585,395 L415,395 Z" fill="#fff" stroke="{INK}" stroke-width="8"/>
<text x="500" y="330" font-family="Archivo Black,Arial Black,sans-serif" font-size="110" text-anchor="middle" fill="{INK}">8</text>
<path d="M405,205 L330,330 L360,345 L425,250" fill="#b8774a"/>
<path d="M595,205 L670,330 L640,345 L575,250" fill="#b8774a"/>
<circle cx="500" cy="120" r="70" fill="#b8774a"/>
<path d="M430,110 Q440,40 500,45 Q565,40 572,112 Q545,80 500,85 Q455,80 430,110 Z" fill="{INK}"/>
<circle cx="478" cy="125" r="8" fill="{INK}"/><circle cx="524" cy="125" r="8" fill="{INK}"/>
<path d="M478,160 Q500,175 524,160" stroke="{INK}" stroke-width="7" fill="none" stroke-linecap="round"/>
</svg>'''

dots=''.join(f'<circle cx="{40+(i%11)*88}" cy="{40+(i//11)*80}" r="30" fill="#fff" opacity="{1 if i<11 else .32}"/>' for i in range(61))
puntos=f'<svg viewBox="0 0 960 480">{dots}</svg>'

aspiradora=f'''<svg viewBox="0 0 520 820" preserveAspectRatio="xMaxYMax meet">
<line x1="0" y1="806" x2="520" y2="806" stroke="{INK}" stroke-width="8"/>
<rect x="300" y="40" width="34" height="520" fill="{INK}"/>
<rect x="262" y="20" width="110" height="46" fill="{INK}"/>
<rect x="230" y="440" width="190" height="270" fill="#fff" stroke="{INK}" stroke-width="10"/>
<rect x="262" y="480" width="126" height="120" fill="{INK}" opacity=".85"/>
{ball(300,540,26)}{ball(350,565,22)}
<rect x="120" y="706" width="330" height="72" fill="{INK}"/>
<circle cx="170" cy="790" r="18" fill="{INK}"/><circle cx="400" cy="790" r="18" fill="{INK}"/>
{ball(55,735,36)}{ball(70,600,30)}{ball(150,520,24)}
<path d="M100,640 Q115,690 110,700" stroke="{INK}" stroke-width="7" fill="none" stroke-linecap="round"/>
<path d="M175,560 Q170,640 150,690" stroke="{INK}" stroke-width="7" fill="none" stroke-linecap="round"/>
</svg>'''

llave=f'''<svg viewBox="0 0 520 860" preserveAspectRatio="xMinYMax meet">
<line x1="0" y1="846" x2="520" y2="846" stroke="{INK}" stroke-width="8"/>
<rect x="0" y="150" width="250" height="70" fill="{INK}"/>
<rect x="220" y="110" width="120" height="140" fill="{INK}"/>
<rect x="265" y="70" width="30" height="45" fill="{INK}"/>
<rect x="195" y="40" width="170" height="38" fill="{INK}"/>
<path d="M340,150 L430,150 L430,290 L370,290 L370,215 L340,215 Z" fill="{INK}"/>
{ball(400,365,42)}{ball(392,480,42)}{ball(404,595,42)}
{ball(190,800,44)}{ball(285,805,44)}{ball(380,800,44)}{ball(475,805,44)}{ball(238,722,44)}{ball(334,724,44)}{ball(430,722,44)}{ball(286,645,44)}{ball(382,645,44)}
</svg>'''

navaja=f'''<svg viewBox="0 0 560 800" preserveAspectRatio="xMaxYMid meet">
<g transform="rotate(-20 280 520)">
<g transform="rotate(-62 130 520)"><path d="M120,505 L120,535 L470,535 Q520,520 470,490 L120,505 Z" fill="#e9e9ef" stroke="{INK}" stroke-width="8"/></g>
<g transform="rotate(-100 130 520)"><rect x="120" y="508" width="290" height="24" fill="#e9e9ef" stroke="{INK}" stroke-width="8"/></g>
<g transform="rotate(-128 130 520)"><rect x="120" y="508" width="240" height="24" fill="#e9e9ef" stroke="{INK}" stroke-width="8"/></g>
<g transform="rotate(-25 430 520)"><rect x="150" y="508" width="290" height="24" fill="#e9e9ef" stroke="{INK}" stroke-width="8"/></g>
<rect x="80" y="455" width="420" height="130" rx="65" fill="#e63946" stroke="{INK}" stroke-width="8"/>
<rect x="276" y="490" width="22" height="60" fill="#fff"/><rect x="257" y="509" width="60" height="22" fill="#fff"/>
<circle cx="130" cy="520" r="14" fill="{INK}"/><circle cx="450" cy="520" r="14" fill="{INK}"/>
</g>
</svg>'''
# objetos en la punta de las herramientas (fuera del grupo rotado para que se vean derechos)
navaja=navaja.replace('</svg>', f'{ball(118,192,46)}<path d="M30,330 L95,330 L95,380 L160,395 Q170,420 150,425 L30,425 Z" fill="{INK}"/></svg>')

open('piezas.py','w').write('PIEZAS='+repr(dict(jugador=jugador,puntos=puntos,aspiradora=aspiradora,llave=llave,navaja=navaja)))
