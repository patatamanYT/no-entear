"""Parte 3: ¿Qué lateral ficharías?"""
from motor import *
G = [[('que','¿Qué lateral debería fichar Tigres'), ('para','para Tiago Nunes?'), ('cal','Calificamos a cinco, del 1 al 10.','Calificamos a cinco, del uno al diez.')],
 [('por','¿Por qué un lateral?'), ('men','Porque los de Tigres son los que menos generan'), ('liga','de toda la Liga MX.')],
 [('loor','Nuestra elección es Layan Loor,'), ('idv','de Independiente del Valle.'), ('n1','Ocho.'), ('l1','Es zurdo, es el que más genera'), ('l2','y casi no lo superan.'), ('l3','Ojo: sus números son de Ecuador.')],
 [('nev','Francisco Nevárez, de Juárez.'), ('n2','Siete.'), ('v1','Para competirle a Garza por derecha.')],
 [('dua','Anderson Duarte, de San Luis.'), ('n3','Seis punto cinco.'), ('d1','Ataca mucho,'), ('d2','pero lo superan seguido.')],
 [('ech','Emmanuel Echeverría, de Santos.'), ('n4','También seis punto cinco.'), ('c1','Genera,'), ('c2','pero hace pocas entradas.')],
 [('ede','Y Éder López, de Juárez.'), ('n5','Seis punto tres.'), ('r1','Promete,'), ('r2','pero ha jugado poco.')],
 [('pro','Son propuestas nuestras, no rumores.'), ('uno','Si solo llega uno, ¿a quién eliges?')]]
MARINO, VERDEO, VINO = (20,48,92), (18,74,52), (122,28,48)
J = dict(loor=('Layan','Loor','idv','Independiente del Valle · 25 años','Izquierda',8.0,(10.0,5.2,7.4),MARINO), nevarez=('Francisco','Nevárez','FC Juárez','FC Juárez · 26 años','Derecha',7.0,(7.8,5.8,6.8),VERDEO),
 duarte=('Anderson','Duarte','Atlético San Luis','Atlético San Luis · 22 años','Izquierda',6.5,(8.7,9.4,3.0),VINO), eche=('Emmanuel','Echeverría','Santos Laguna','Santos Laguna · 23 años','Izquierda',6.5,(9.0,4.5,5.1),VERDEO), eder=('Éder','López','FC Juárez','FC Juárez · 20 años','Izquierda',6.3,(9.6,4.4,3.9),VERDEO))
def e1(c, t, T):
    txt(c, '¿Qué lateral', X0, 350, 124, u=(t+.4)/.5); txt(c, 'debería fichar', X0, 470, 112, u=(t+.3)/.5); txt(c, 'Tigres?', X0, 600, 136, col=AZUL, u=(t+.2)/.5); pega(c, 'UANL', 700, 562, 150, (t-.1)/.4)
    for i, k in enumerate(('loor','nevarez','duarte','eche','eder')):
        x, y = (X0+i*302, 670) if i < 3 else (X0+151+(i-3)*302, 1010); cara(c, k, x, y, 276, (t-.25-.12*i)/.45, J[k][7]); u = (t-T('cal')-.35-.12*i)/.4
        if u > 0: d = 96*rebote(u); caja(c, x+238-d/2, y+246-d/2, d, d, d/2, FONDO); d -= 12; caja(c, x+238-d/2, y+246-d/2, d, d, d/2, AZUL); txt(c, '?', x+238, y+267, 58, 'Black', BLANCO, 'c', u-.3)
    txt(c, 'Nota del 1 al 10: qué tanto encaja con Nunes', 540, 1366, 36, 'SemiBold', SUB, 'c', (t-T('cal')-.2)/.4)
def e2(c, t, T):
    s = T('por'); txt(c, '¿Por qué', X0, 332, 92, u=(t-s+.3)/.5); txt(c, 'un lateral?', X0, 448, 104, col=NARANJA, u=(t-s+.15)/.5); s = T('men')-.7
    txt(c, 'Pases para tiro de los laterales, por equipo', X0, 530, 38, 'SemiBold', SUB, u=(t-s)/.4); caja(c, X0+20, 640, 840, 4, 2, PISTA)
    for i in range(17): caja(c, X0+20+840*(i+1)/17-13, 629, 26, 26, 13, GRIS, lim((t-s-.1-.03*i)*4))
    u = (t-T('men')-.4)/.6; x = X0+20+840*(1-suave(u))
    if t > T('men')-.3: caja(c, x-34, 608, 68, 68, 34, NARANJA, lim((t-T('men')+.3)*4)); pega(c, 'UANL', x, 642, 48, (t-T('men')+.3)/.3)
    txt(c, 'generan menos', X0, 730, 32, 'Medium', TENUE, u=(t-s-.3)/.4); txt(c, 'generan más', X1, 730, 32, 'Medium', TENUE, 'r', (t-s-.3)/.4)
    u = (t-T('liga')+.35)/.45; txt(c, '18', X0, 950, 220, 'Black', NARANJA, u=u); txt(c, 'lugar de 18', X0+300, 890, 58, 'Bold', u=u-.2); txt(c, 'y último, en el Apertura 2026', X0+300, 943, 38, 'Medium', SUB, u=u-.3)
    for i, (e, n, v, q) in enumerate((('UANL','Tigres',.49,NARANJA), ('Liga MX','Promedio de los laterales',1.01,GRIS))):
        u = (t-T('liga')-.1-.2*i)/.7; y = 1020+i*160; pega(c, e, X0+52, y+66, 104, u*2); txt(c, n, X0+130, y+44, 40, 'Bold', u=u*1.5); barra(c, X0+130, y+66, 540, 52, v/1.01, q, u); txt(c, f'{v*sale(u):.2f}', X1, y+118, 80, 'Black', q if i == 0 else SUB, 'r', u)
    txt(c, 'por cada 90 minutos', X0+130, 1366, 32, 'Medium', TENUE, u=(t-T('liga')-.5)/.4)
def ficha(k, ini, nota, notas, sello=None):
    """notas: (clave, texto, color, qué barra resalta)"""
    a, b, esc, club, lado, n, bar, f = J[k]
    def e(c, t, T):
        T0 = T; T = lambda z: T0(z.split('+')[0])+float((z+'+0').split('+')[1])
        s = T(ini); foto(c, k, X0, 270, 400, 440, 34, 1.0+.012*(t-s), .5, 1, lim((t-s+.35)/.2), f); txt(c, a, 535, 350, 54, 'SemiBold', SUB, u=(t-s+.25)/.45); txt(c, b, 535, 440, 96, u=(t-s+.12)/.45, mx=445)
        pega(c, esc, 575, 520, 92, (t-s)/.4); txt(c, club.split(' · ')[0], 635, 512, 35, 'Bold', u=(t-s-.05)/.4, mx=345); txt(c, club.split(' · ')[1]+' · '+lado, 635, 556, 31, 'Medium', SUB, u=(t-s-.12)/.4, mx=345)
        if sello: u = (t-s-.2)/.4; caja(c, 535, 610, 400, 62, 18, AZUL, lim(u*3)); txt(c, sello, 735, 654, 36, 'ExtraBold', BLANCO, 'c', u)
        u = (t-T(nota)+.12)/.5; y = tarjeta(c, X0, 740, 880, 330, (t-s-.15)/.5); v = n*suave((t-T(nota)+.12)/.6); q = AZUL if n >= 7 else TINTA
        if t < T(nota)-.12: txt(c, '?', X0+110, y+206, 190, 'Black', PISTA, u=(t-s-.35)/.4)
        txt(c, f'{v:.1f}', X0+36, y+206, 190, 'Black', q, u=u); txt(c, 'de 10, su encaje', X0+44, y+266, 36, 'SemiBold', SUB, u=(t-s-.4)/.4)
        for i, l in enumerate(('Genera', 'Llega', 'Defiende')):
            u = (t-T(nota)-.05-.12*i)/.7; yy = y+44+i*90; txt(c, l, X0+430, yy+26, 33, 'SemiBold', u=(t-s-.3-.06*i)/.4); r = [q for z, _, q, j in notas if j == i and t > T(z)]
            caja(c, X0+430, yy+40, 290, 26, 13, PISTA, lim((t-s-.3)*3)); barra(c, X0+430, yy+40, 290, 26, bar[i]/10, r[0] if r else (AZUL if n >= 7 else GRIS), u); txt(c, f'{bar[i]:.1f}', X1-34, yy+66, 48, 'ExtraBold', r[0] if r else TINTA, 'r', u)
        h = 86
        for i, (z, x, q, _) in enumerate(notas):
            u = (t-T(z)+.05)/.45
            if u > 0: yy = tarjeta(c, X0, 1092+i*(h+10), 880, h, u, r=22); caja(c, X0+26, yy+31, 24, 24, 12, q, lim(u*3)); txt(c, x, X0+72, yy+57, 40, 'Bold', u=u-.05, mx=780)
    return e
e3 = ficha('loor', 'loor', 'n1', [('l1','Zurdo, y el que más genera',VERDE,0), ('l2','Lo regatearon 11 veces en 1,835 minutos',VERDE,2), ('l3','Ojo: sus números son de Ecuador',NARANJA,None)], 'NUESTRA ELECCIÓN')
e4 = ficha('nevarez', 'nev', 'n2', [('v1','1.38 pases para tiro por 90 min; Garza, 0.58',VERDE,0), ('v1+1.2','Ganó el 51% de sus duelos; Garza, el 47%',VERDE,2)], 'POR DERECHA')
e5 = ficha('duarte', 'dua', 'n3', [('d1','El que más llega al ataque de los cinco',VERDE,1), ('d2','Lo regatearon 24 veces en 1,002 minutos',NARANJA,2)])
e6 = ficha('eche', 'ech', 'n4', [('c1','1.37 pases para tiro por 90 minutos',VERDE,0), ('c2','0.84 entradas por 90; el promedio es 2.13',NARANJA,2)])
e7 = ficha('eder', 'ede', 'n5', [('r1','1.81 pases para tiro por 90 minutos',VERDE,0), ('r2','Ojo: solo jugó 349 minutos',NARANJA,None)])
def e8(c, t, T):
    s = T('pro'); txt(c, 'Si solo llega uno,', X0, 332, 90, u=(t-T('uno')+.2)/.5); txt(c, '¿a quién eliges?', X0, 448, 104, col=AZUL, u=(t-T('uno')-.4)/.5, mx=880)
    for i, k in enumerate(('loor','nevarez','duarte','eche','eder')):
        a, b, esc, club, lado, n, bar, f = J[k]; u = (t-s+.2-.1*i)/.45
        if u > 0:
            y = tarjeta(c, X0, 500+i*172, 880, 156, u, AZUL if i == 0 else PISTA, lw=5 if i == 0 else 3); cara(c, k, X0+18, y+16, 124, u, f); txt(c, f'{a} {b}', X0+168, y+70, 46, 'ExtraBold', u=u-.1, mx=480); pega(c, esc, X0+192, y+112, 50, u-.1); txt(c, club.split(' · ')[0]+' · '+lado, X0+226, y+123, 31, 'Medium', SUB, u=u-.15, mx=440)
            txt(c, f'{n:.1f}', X1-36, y+106, 84, 'Black', AZUL if i == 0 else TINTA, 'r', u-.2)
V = Video(3, 'ESPECIAL NUNES · 3 DE 4', G, [e1,e2,e3,e4,e5,e6,e7,e8], {-1: 'Notas: catálisis · Datos y fotos: FotMob · Loor: liga de Ecuador 2026', 1: 'Datos: FotMob · Apertura 2026, fase regular'})
if __name__ == '__main__': correr(V)
