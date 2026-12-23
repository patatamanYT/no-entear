"""Parte 2: ¿Quién encaja con Nunes?"""
from motor import *
G = [[('quien','¿Quién de Tigres encaja con Tiago Nunes?'), ('comp','Comparamos al plantel con dos equipos'), ('dos','que dirigió: Athletico y Liga de Quito.')],
 [('bru','Juan Brunetta es el más claro.'), ('cat','Participó en 14 de los 18 goles:','Participó en catorce de los dieciocho goles:'), ('diez','diez los metió él'), ('cuatro','y cuatro los asistió.')],
 [('joa','Atrás, Joaquim fue cuarto de 60 centrales','Atrás, Joaquim fue cuarto de sesenta centrales'), ('due','en duelos ganados.'), ('fra','Y Alan Franco es el central de Tigres'), ('rec','que más balones recupera.')],
 [('gor','En el medio, Gorriarán recupera'), ('gen','y también genera.'), ('pas','Da más pases para tiro'), ('vol','que los volantes de esos dos equipos.')],
 [('dud','¿Las dudas? Los extremos.'), ('cinco','Son cinco, y entre todos metieron dos goles.'), ('emi','Emi Gómez aporta regate,'), ('rem','pero remata poco.')],
 [('lat','Y la más grande: los laterales.'), ('mit','Generan menos de la mitad'), ('que','que los de Athletico y Liga de Quito.')],
 [('yo','Por eso, yo reforzaría primero ahí.'), ('tu','¿Y tú?')]]
def tit(c, t, s, a, b, col, px=92): txt(c, a, X0, 332, px, u=(t-s+.3)/.5, mx=880); txt(c, b, X0, 448, 104, col=col, u=(t-s+.15)/.5, mx=880)
def e1(c, t, T):
    txt(c, '¿Quién encaja', X0, 340, 118, u=(t+.4)/.5); txt(c, 'con Nunes?', X0, 482, 128, u=(t+.3)/.5, col=AZUL)
    q = img('trio')[14:-14]; w = q.shape[1]/3
    for i in range(3):                                 # los tres suben uno tras otro
        u = sale((t+.35-.12*i)/.6); foto(c, q[:, int(w*i)+(4 if i else 14):int(w*(i+1))-(4 if i < 2 else 14)], X0+i*298, 530+90*(1-u), 284, 560, 28, 1.04+.012*t, .5, .2, u)
    u = (t-T('comp'))/.45
    for n, l, y, x, k in (('Athletico','Athletico','2019',X0,'dos'), ('LDU Quito','Liga de Quito','2025',X0+450,'dos')):
        v = (t-T(k)-(.55 if x == X0 else 1.1))/.45; tarjeta(c, x, 1130, 430, 220, u)
        if v > 0: pega(c, n, x+95, 1240, 140, v); txt(c, l, x+185, 1232, 38, 'Bold', u=v-.1, mx=225); txt(c, y, x+185, 1288, 44, 'ExtraBold', AZUL, u=v-.2)
def e2(c, t, T):
    s = T('bru'); tit(c, t, s, 'El más claro:', 'Juan Brunetta', AZUL); foto(c, img('brunetta_g')[8:-2, 14:-54], X0, 500, 400, 440, 30, 1.03+.01*(t-s), .5, .1, lim((t-s+.2)/.3))
    u = (t-T('cat'))/.5; n = round(14*sale((t-T('cat'))/.9)); txt(c, str(n), 545, 740, 260, 'Black', AZUL, u=u); txt(c, 'de 18 goles', 552, 825, 58, 'Bold', u=u-.2); txt(c, 'de Tigres en el Apertura', 552, 880, 34, 'Medium', SUB, u=u-.3)
    for i in range(18):
        x, y = X0+49+(i%9)*97.7, 1040+(i//9)*104; v = (t-T('cat')-.2-.035*i)/.35; g = suave((t-T('diez')-.05*i)/.3) if i < 10 else 0; a = suave((t-T('cuatro')-.08*(i-10))/.3) if 10 <= i < 14 else 0
        if v > 0:
            d = 82*rebote(v); col = tuple(p+((q-p)*max(g, a)) for p, q in zip(PISTA, AZUL if i < 10 else MORADO)); caja(c, x-d/2, y-d/2, d, d, d/2, col)
            if g > .5: txt(c, 'G', x, y+16, 44, 'Black', BLANCO, 'c')
            if a > .5: txt(c, 'A', x, y+16, 44, 'Black', BLANCO, 'c')
    for k, x, q, l in (('diez',X0,AZUL,'10 goles'), ('cuatro',X0+330,MORADO,'4 asistencias')): u = (t-T(k)-.2)/.4; txt(c, l, x, 1290, 58, 'ExtraBold', q, u=u)
def e3(c, t, T):
    s = T('joa'); tit(c, t, s, 'Atrás hay', 'con qué', VERDE); y = tarjeta(c, X0, 500, 880, 420, (t-s)/.5); cara(c, 'joaquim', X0+30, y+30, 190, (t-s-.1)/.4); u = (t-s-.2)/.4
    txt(c, 'Joaquim', X0+250, y+92, 58, u=u); txt(c, 'duelos ganados', X0+250, y+142, 36, 'Medium', SUB, u=u-.2); u = (t-s-1.2)/.5; txt(c, '4', X1-40, y+124, 130, 'Black', VERDE, 'r', u); txt(c, 'lugar de 60', X1-40, y+172, 34, 'SemiBold', SUB, 'r', u-.2)
    for i in range(60):
        v = (t-s-.5-.012*i)/.3; on = i == 3; d = (30 if not on else 30+16*suave((t-s-1.4)/.4))*rebote(v) if v > 0 else 0; caja(c, X0+63+(i%20)*39.7-d/2, y+278+(i//20)*46-d/2, d, d, d/2, VERDE if on and t > s+1.4 else GRIS if not on else GRIS)
    s = T('fra'); y = tarjeta(c, X0, 940, 880, 440, (t-s+.1)/.5) if t > s-.1 else 0
    if y:
        cara(c, 'franco', X0+30, y+30, 190, (t-s)/.4); u = (t-s-.1)/.4; txt(c, 'Alan Franco', X0+250, y+92, 58, u=u); txt(c, 'balones recuperados por 90 minutos', X0+250, y+142, 34, 'Medium', SUB, u=u-.2)
        for i, (n, v) in enumerate((('Franco',4.83), ('Guerrero',4.36), ('Rômulo',3.69), ('Joaquim',2.42))):
            u = (t-T('rec')+.5-.1*i)/.7; yy = y+240+i*48; q = VERDE if i == 0 else GRIS; txt(c, n, X0+36, yy+32, 34, 'Bold' if i == 0 else 'Medium', u=u); barra(c, X0+220, yy+6, 510, 30, v/4.83, q, u); txt(c, f'{v:.2f}', X1-36, yy+33, 38, 'ExtraBold', VERDE if i == 0 else SUB, 'r', u)
def e4(c, t, T):
    s = T('gor'); tit(c, t, s, 'Recupera', 'y también genera', AZUL); cara(c, 'gorriaran', X0, 500, 300, (t-s)/.4); u = (t-s-.1)/.45; txt(c, 'Fernando', X0+335, 575, 48, 'SemiBold', SUB, u=u); txt(c, 'Gorriarán', X0+335, 650, 82, u=u-.1, mx=540)
    u = (t-s-.9)/.45; txt(c, '5.0', X0+335, 775, 100, 'Black', VERDE, u=u); txt(c, 'balones recuperados', X0+510, 735, 34, 'SemiBold', u=u-.1); txt(c, 'por 90 minutos', X0+510, 777, 32, 'Medium', SUB, u=u-.2)
    s = T('pas'); u = (t-s+.1)/.45; txt(c, 'Pases para tiro por 90 minutos', X0, 910, 44, 'Bold', u=u)
    for i, (e, n, v, k) in enumerate((('UANL','Gorriarán',1.62,s), ('Athletico','Volantes de Athletico, 2019',1.54,T('vol')), ('LDU Quito','Volantes de Liga de Quito, 2025',1.14,T('vol')+.35))):
        u = (t-k)/.7; y = 950+i*138; pega(c, e, X0+45, y+56, 92, u*2); txt(c, n, X0+115, y+38, 37, 'Bold' if i == 0 else 'SemiBold', u=u*1.5); barra(c, X0+115, y+58, 600, 46, v/1.8, AZUL if i == 0 else GRIS, u); txt(c, f'{v*sale(u):.2f}', X1, y+102, 66, 'Black', AZUL if i == 0 else SUB, 'r', u)
def e5(c, t, T):
    s = T('dud'); tit(c, t, s, 'Cinco extremos,', 'dos goles', NARANJA)
    for i, (k, n, g) in enumerate((('lainez','Lainez',0), ('sanchez','Sánchez',1), ('ozziel','Ozziel',1), ('emi','Emi Gómez',0), ('monreal','Monreal',0))):
        x = X0+i*180; f = 1 if k == 'emi' else 1-.65*suave((t-T('emi')+.1)/.4); u = (t-s-.25-.1*i)/.4
        if u > 0:
            foto(c, k, x, 510+40*(1-sale(u)), 160, 170, 26, 1, a=lim(u*3)*f, fondo=(20,74,126)); txt(c, n, x+80, 724, 31, 'Bold', tuple(a+(b-a)*(1-f) for a, b in zip(TINTA, FONDO)), 'c', u)
            v = (t-T('cinco')-.5-.15*i)/.4; txt(c, str(g), x+80, 830, 100, 'Black', tuple(a+(b-a)*(1-f) for a, b in zip(VERDE if g else GRIS, FONDO)), 'c', v)
    s = T('emi')
    for j, (k, l, dat, q) in enumerate((('emi','Regates exitosos por 90 minutos',(1.73,1.24,2.21),AZUL), ('rem','Tiros por 90 minutos',(1.52,2.92,2.42),NARANJA))):
        T1 = T(k)-(.45 if j else 0); u = (t-T1+.1)/.5
        if u <= 0: continue
        y = tarjeta(c, X0, 870+j*254, 880, 240, u); txt(c, l, X0+30, y+48, 36, 'Bold', u=u-.1)
        for i, (n, v) in enumerate(zip(('Emi Gómez','Athletico','Liga de Quito'), dat)):
            w = (t-T1-.15-.1*i)/.6; yy = y+72+i*52; txt(c, n, X0+30, yy+31, 32, 'Bold' if i == 0 else 'Medium', TINTA if i == 0 else SUB, u=w*1.4); barra(c, X0+265, yy+6, 450, 30, v/3, q if i == 0 else GRIS, w); txt(c, f'{v:.2f}', X1-30, yy+33, 40, 'ExtraBold', q if i == 0 else SUB, 'r', w)
def e6(c, t, T):
    s = T('lat'); tit(c, t, s, 'La duda más grande:', 'los laterales', NARANJA, 84); u = (t-s-.2)/.4; txt(c, 'Pases para tiro por 90 minutos', X0, 520, 40, 'SemiBold', SUB, u=u)
    for i, (e, n, v, k) in enumerate((('UANL','Laterales de Tigres',.49,s+.35), ('Athletico','Laterales de Athletico, 2019',1.32,T('que')-.1), ('LDU Quito','Laterales de Liga de Quito, 2025',1.44,T('que')+.45))):
        u = (t-k)/.8; y = 560+i*250; q = NARANJA if i == 0 else AZUL
        if u > 0: yy = tarjeta(c, X0, y, 880, 226, u); pega(c, e, X0+90, yy+113, 130, u*1.5); txt(c, n, X0+180, yy+66, 40, 'Bold', u=u*1.4); barra(c, X0+180, yy+100, 390, 62, v/1.44, q, u); txt(c, f'{v*sale(u):.2f}', X1-36, yy+162, 100, 'Black', q, 'r', u)
def e7(c, t, T):
    s = T('yo'); txt(c, 'Yo reforzaría', X0, 380, 106, u=(t-s+.3)/.5); txt(c, 'los laterales', X0, 500, 116, col=NARANJA, u=(t-s+.1)/.5)
    k = T('tu')
    txt(c, '¿Y tú?', X0, 760, 210, 'Black', u=(t-k+.05)/.45)
    for i, l in enumerate(('Laterales', 'Extremos', 'Delantero', 'Otra posición')):
        u = (t-k-.15-.1*i)/.4; x, y = X0+(i%2)*450, 850+(i//2)*160
        if u > 0: yy = tarjeta(c, x, y, 430, 136, u, NARANJA if i == 0 else PISTA, lw=5); txt(c, l, x+215, yy+86, 48, 'Bold', NARANJA if i == 0 else TINTA, 'c', u-.1)
    txt(c, 'Te leo en los comentarios', X0, 1240, 44, 'SemiBold', SUB, u=(t-k-.6)/.4)
V = Video(2, 'ESPECIAL NUNES · 2 DE 4', G, [e1,e2,e3,e4,e5,e6,e7], {-1: 'Datos: FotMob, solo liga · Tigres: Apertura 2026 · Fotos: Club Tigres y FotMob', 2: 'Datos: FotMob · Centrales con 450 minutos o más, por cada 90', 3: 'Datos: FotMob · Ligas distintas; temporadas completas, con y sin Nunes', 4: 'Datos: FotMob · Emi: suma Puebla y Tigres · Otras ligas, con y sin Nunes', 5: 'Datos: FotMob · Ligas distintas; temporadas completas, con y sin Nunes'})
if __name__ == '__main__': correr(V)
