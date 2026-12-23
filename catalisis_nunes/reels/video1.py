"""Parte 1: ¿Quién es Tiago Nunes?"""
from motor import *
G = [[('quien','¿Quién es Tiago Nunes,'), ('nuevo','el nuevo técnico de Tigres?'), ('ocho','En ocho años, dirigió ocho clubes.')],
 [('mejor','Sus títulos grandes fueron con Athletico.'), ('sud','Ahí ganó la Sudamericana de 2018','Ahí ganó la Sudamericana de dos mil dieciocho'), ('cop','y la Copa de Brasil de 2019.','y la Copa de Brasil de dos mil diecinueve.')],
 [('ldu','En 2025 llevó a Liga de Quito','En dos mil veinticinco llevó a Liga de Quito'), ('semi','a semifinales de Libertadores.'), ('ida','Le ganó 3-0 la ida a Palmeiras,','Le ganó tres a cero la ida a Palmeiras,'), ('fuera','y quedó fuera por un solo gol.')],
 [('tiempo','Cuando tiene tiempo, le va bien.'), ('largas','En sus etapas largas sacó','En sus etapas largas sacó'), ('ppp','1.7 puntos por partido.','uno punto siete puntos por partido.'), ('cortas','En las cortas, 1.0.','En las cortas, uno.')],
 [('tres','En tres de sus equipos, dos de cada tres goles'), ('arriba','fueron de extremos y delanteros.'), ('tig','En Tigres, 7 de 18,','En Tigres, siete de dieciocho,'), ('ext','y solo dos de los extremos.')],
 [('bueno','Lo bueno: Tigres ya recupera el balón arriba,'), ('como','como lo hacía su Liga de Quito.')],
 [('prob','¿El problema?'), ('ano','Un año son unos 34 partidos,','Un año son unos treinta y cuatro partidos,'), ('justo','justo donde empiezan sus buenas etapas.'), ('alcanza','¿Le alcanzará?')]]
CL = [('Botafogo',5,.80),('Grêmio',7,.29),('Corinthians',8,1.12),('Ceará',20,1.30),('Sporting Cristal',35,1.94),('U. Católica',36,1.61),('LDU Quito',43,1.70),('Athletico',56,1.68)]
def e1(c, t, T):
    txt(c, '¿Quién es', X0, 340, 112, u=(t+.4)/.5); txt(c, 'Tiago Nunes?', X0, 482, 128, u=(t+.3)/.5, col=AZUL)
    z = 1+.012*t; q, m = chico('nunes_r', int(1270*z)); mezcla(c, m, 345-m.shape[1]/2-60*(1-sale((t+.4)/.6)), 1925-1270*z, q)
    u = (t-T('ocho'))/.5
    txt(c, '8', X1, 760, 230, 'Black', NARANJA, 'r', u); txt(c, 'clubes', X1, 825, 48, 'Bold', TINTA, 'r', u-.15); txt(c, 'en 8 años', X1, 880, 40, 'Medium', SUB, 'r', u-.3)
    for i, (n, _, _) in enumerate(sorted(CL, key=lambda q: ['Athletico','Corinthians','Grêmio','Ceará','Sporting Cristal','Botafogo','U. Católica','LDU Quito'].index(q[0]))):
        pega(c, n, 770+(i%2)*150, 970+(i//2)*122, 100, (t-T('ocho')-.35-.13*i)/.35)
def e2(c, t, T):
    s = T('mejor'); txt(c, 'Títulos grandes:', X0, 332, 84, u=(t-s+.3)/.5); txt(c, 'Athletico', X0, 448, 104, col=NARANJA, u=(t-s+.15)/.5); pega(c, 'Athletico', 890, 350, 200, (t-s)/.45)
    foto(c, 'nunes_sudamericana_2018', X0, 490, 880, 560, 34, 1.04+.022*(t-s), .5, .25)
    f = min(suave((t-T('sud')+.1)/.3), 1-suave((t-T('cop')+.35)/.3))
    if f: foto(c, clip('athletico_sudamericana_2018', min(9.9, 7.55+.75*max(0, t-T('sud')+.1))), X0, 490, 880, 560, 34, 1.05, .5, .5, f)
    for k, a, b, x in (('sud','Copa Sudamericana','2018',X0), ('cop','Copa de Brasil','2019',X0+450)):
        u = (t-T(k)-.1)/.45
        if u > 0:
            y = tarjeta(c, x, 1090, 430, 236, u); caja(c, x+30, y+30, 160, 44, 12, VERDE, lim(u*3)); txt(c, 'CAMPEÓN', x+110, y+63, 28, 'ExtraBold', BLANCO, 'c')
            txt(c, a, x+30, y+128, 38, 'Bold', u=u-.1); txt(c, b, x+30, y+206, 76, 'Black', VERDE, u=u-.2)
def e3(c, t, T):
    s = T('ldu'); txt(c, 'Semifinales de', X0, 332, 84, u=(t-s+.3)/.5); txt(c, 'Libertadores', X0, 448, 104, col=AZUL, u=(t-s+.15)/.5)
    foto(c, clip('ldu_palmeiras_ida_2025', max(0, 8.7+t-T('ida')-.5)), X0, 490, 470, 836, 34, 1.02)
    x = 790; pega(c, 'LDU Quito', x-95, 575, 130, (t-s-.3)/.4); txt(c, 'vs', x, 592, 38, 'SemiBold', TENUE, 'c', (t-s-.4)/.3); pega(c, 'Palmeiras', x+95, 575, 130, (t-s-.45)/.4)
    u = (t-T('ida')-.1)/.45; txt(c, '3-0', x, 830, 190, 'Black', VERDE, 'c', u); txt(c, 'Ida, en Quito', x, 890, 40, 'SemiBold', SUB, 'c', u-.2)
    u = (t-T('fuera')+.1)/.45; txt(c, '0-4', x, 1060, 120, 'Black', NARANJA, 'c', u); txt(c, 'Vuelta, en São Paulo', x, 1112, 36, 'SemiBold', SUB, 'c', u-.2)
    if u > .4: y = tarjeta(c, 610, 1160, 370, 166, u-.4, NARANJA); txt(c, 'Global', x, y+52, 36, 'SemiBold', SUB, 'c', u-.6); txt(c, '3-4', x, y+136, 86, 'Black', NARANJA, 'c', u-.7)
def e4(c, t, T):
    s = T('tiempo'); txt(c, 'Con tiempo,', X0, 332, 92, u=(t-s+.3)/.5); txt(c, 'le va bien', X0, 448, 104, col=VERDE, u=(t-s+.15)/.5)
    b0 = 1190; caja(c, X0, b0, 880, 3, 1, GRIS)
    for i, (n, pj, v) in enumerate(CL):
        g = i > 3; k = T('largas')+.1+.12*(i-4) if g else T('cortas')-.05+.08*i; u = (t-k)/.7; x = X0+6+i*110+(8 if g else 0); h = 245*v
        pre = lim((t-s-.05*i)/.3); caja(c, x, b0-h, 88, h, 14, PISTA, pre)
        if u > 0: hh = max(6, h*sale(u)); caja(c, x, b0-hh, 88, hh, 14, VERDE if g else NARANJA); txt(c, f'{v:.1f}', x+44, b0-hh-14, 38, 'ExtraBold', TINTA, 'c', u*2)
        pega(c, n, x+44, b0+54, 74, (t-s-.1-.05*i)/.35); txt(c, str(pj), x+44, b0+136, 32, 'Bold', SUB, 'c', (t-s-.2-.05*i)/.4)
    txt(c, 'partidos que dirigió en cada club', 540, b0+180, 29, 'Medium', TENUE, 'c', (t-s-.5)/.4)
    for k, n, a, x, q in (('cortas','1.0','etapas cortas',X0,NARANJA), ('largas','1.7','etapas largas',560,VERDE)):
        u = (t-T(k)-.35)/.45; txt(c, n, x, 610, 130, 'Black', q, u=u); w = ancho(n, 130, 'Black')+22; txt(c, 'puntos por', x+w, 560, 34, 'Medium', SUB, u=u-.15); txt(c, 'partido', x+w, 602, 34, 'Medium', SUB, u=u-.2)
def e5(c, t, T):
    s = T('tres'); txt(c, '¿Quién mete', X0, 332, 92, u=(t-s+.3)/.5); txt(c, 'los goles?', X0, 448, 104, col=MORADO, u=(t-s+.15)/.5)
    u = (t-s-.3)/.4; caja(c, X0, 500, 30, 30, 8, MORADO, lim(u*2)); txt(c, 'Extremos y delanteros', X0+44, 527, 34, 'SemiBold', SUB, u=u)
    for i, (n, l, a, b) in enumerate((('Athletico','Athletico 2019',32,49), ('Sporting Cristal','Sporting Cristal 2023',38,60), ('LDU Quito','Liga de Quito 2025',44,65))):
        y = 580+i*146; u = (t-s-.35-.25*i)/.8; pega(c, n, X0+48, y+52, 96, u*2); txt(c, l, X0+120, y+34, 36, 'Bold', u=u); barra(c, X0+120, y+54, 600, 46, a/b, MORADO, u); txt(c, f'{round(100*a/b*sale(u))}%', X1, y+96, 62, 'Black', MORADO, 'r', u)
    k = T('tig'); u = (t-k)/.4
    if u > 0:
        y = tarjeta(c, X0, 1030, 880, 330, u); pega(c, 'UANL', X0+90, y+100, 140, u); txt(c, '7', X0+190, y+138, 130, 'Black', NARANJA, u=u-.2); txt(c, 'de 18 goles', X0+280, y+90, 42, 'Bold', u=u-.3)
        txt(c, 'Tigres, Apertura 2026', X0+280, y+136, 33, 'Medium', SUB, u=u-.35)
        for i in range(18):
            v = (t-k-.35-.03*i)/.3; col = MORADO if i < 7 else GRIS
            if t > T('ext') and 2 <= i < 7: q = suave((t-T('ext'))/.4); col = tuple(a+(b-a)*q for a, b in zip(MORADO, (203, 188, 240)))
            d = 38*(rebote(v) if v > 0 else 0); caja(c, X0+45+i*45-d/2+12, y+200-d/2, d, d, d/2, col, lim(v*3))
        txt(c, '2 de los extremos', X0+36, y+288, 40, 'ExtraBold', MORADO, u=(t-T('ext'))/.45); txt(c, '5 de los delanteros', X1-36, y+288, 36, 'SemiBold', SUB, 'r', (t-T('ext')-.3)/.45)
def fila(c, y, esc, l, puesto, n, col, u):
    if u <= 0: return
    y = tarjeta(c, X0, y, 880, 330, u); pega(c, esc, X0+100, y+110, 150, u); txt(c, l, X0+200, y+88, 42, 'Bold', u=u-.1); txt(c, 'balones recuperados arriba', X0+200, y+136, 33, 'Medium', SUB, u=u-.2)
    a, b = X0+60, X1-60; caja(c, a, y+247, b-a, 4, 2, PISTA)
    for i in range(n): caja(c, a+(b-a)*i/(n-1)-9, y+240, 18, 18, 9, GRIS, lim((u-.2-.03*i)*4))
    v = suave((u-.3)/1.4); x = a+(b-a)*(n-puesto)/(n-1)*v
    if u > .3: caja(c, x-25, y+224, 50, 50, 25, col); txt(c, f'lugar {puesto} de {n}'+(', empatado' if n == 16 else ''), X1-40, y+206, 50, 'Black', col, 'r', u-1.4)
def e6(c, t, T):
    s = T('bueno'); txt(c, 'Tigres ya', X0, 332, 92, u=(t-s+.3)/.5); txt(c, 'roba arriba', X0, 448, 104, col=VERDE, u=(t-s+.15)/.5)
    fila(c, 540, 'UANL', 'Tigres, Apertura 2026', 2, 18, VERDE, (t-s-.5)/.6); fila(c, 910, 'LDU Quito', 'Liga de Quito 2025', 2, 16, AZUL, (t-T('como')+.1)/.6)
    txt(c, 'Lugar en su liga. A la derecha, los que más recuperan.', 540, 1306, 30, 'Medium', TENUE, 'c', (t-s-.9)/.4)
def e7(c, t, T):
    k = T('alcanza'); f = suave((t-k+.1)/.4); s = T('ano')-.35; v = suave((t-s+.25)/.25)
    if v < 1: txt(c, '¿El problema?', X0, 332, 92, col=tuple(a+(b-a)*v for a, b in zip(TINTA, FONDO)), u=(t-T('prob')+.3)/.5)
    txt(c, 'Un año son unos', X0, 332, 92, u=(t-s)/.5); txt(c, '34 partidos', X0, 448, 104, col=NARANJA, u=(t-s-.3)/.5)
    esc = 610/56; x0 = X0+110
    for i, (n, pj, v) in enumerate(reversed(CL)):
        y = 560+i*84; g = pj >= 35; u = (t-s+.05-.06*i)/.7; pega(c, n, X0+42, y+29, 66, u*2)
        on = g and t > T('justo'); q = suave((t-T('justo')-.08*i)/.35) if g else 0; col = tuple(a+(b-a)*q for a, b in zip(GRIS, VERDE)); barra(c, x0, y+4, pj*esc, 50, 1, col, u, FONDO)
        txt(c, str(pj), x0+pj*esc*sale(u)+16, y+43, 40, 'ExtraBold', TINTA if g else SUB, u=u)
    u = sale((t-s-1.1)/.6)
    if u > 0:
        x = x0+34*esc
        for j in range(int(27*u)): caja(c, x-3, 548+j*25, 6, 15, 3, NARANJA)
        w = 350; caja(c, x-w/2, 1226, w, 58, 16, NARANJA, u); txt(c, 'un año en Tigres', x, 1267, 38, 'Bold', BLANCO, 'c', u)
    txt(c, 'Partidos de liga que dirigió en cada club', 540, 1330, 30, 'Medium', TENUE, 'c', (t-s-.6)/.4)
    if f > 0:                                          # pregunta final a pantalla completa
        c[240:1400] += (np.float32(FONDO)-c[240:1400])*f; txt(c, '¿Le', X0, 700, 210, 'Black', u=(t-k)/.45); txt(c, 'alcanzará?', X0, 890, 180, 'Black', NARANJA, u=(t-k-.12)/.45, mx=880)
        pega(c, 'UANL', X0+90, 1060, 200, (t-k-.4)/.4); txt(c, 'Te leo en los comentarios', X0+210, 1078, 42, 'SemiBold', SUB, u=(t-k-.55)/.4)
V = Video(1, 'ESPECIAL NUNES · 1 DE 4', G, [e1,e2,e3,e4,e5,e6,e7], {-1: 'Datos: FotMob, solo liga', 1: 'Datos: Wikipedia · Video: @weare.cap', 2: 'Datos: Wikipedia · Video: @libertadoresbr', 3: 'Datos: FotMob, solo liga · También pudo durar más porque ganaba', 4: 'Datos: FotMob · Temporadas completas, con y sin Nunes', 5: 'Datos: FotMob y Sofascore · LDU: temporada completa, con y sin Nunes'})
if __name__ == '__main__': correr(V)
