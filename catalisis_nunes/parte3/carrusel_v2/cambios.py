"""Aplica tres cambios a las láminas 02, 03 y 09 de la parte 3. Uso: cambios.py <carpeta_originales>. No toca los originales."""
import sys, os
from PIL import Image, ImageDraw, ImageFont
O = sys.argv[1]; S = os.path.dirname(os.path.abspath(__file__)); I = '/usr/share/fonts/opentype/inter/Inter-%s.otf'
BG=(245,242,236); INK=(22,21,26); SUB=(86,86,92); AZ=(23,94,190); GRIS=(132,155,179); PISTA=(225,223,218)
def F(p,t): return ImageFont.truetype(I%p,t)
def texto(d,x,y,t,f,c,anchor='lm',tr=0.0):
    if anchor=='rm': x-=sum(f.getlength(k)+tr for k in t)-tr
    # con kerning cuando no hay espaciado negativo
    if not tr: d.text((x,y),t,font=f,fill=c,anchor='lm'); return x+f.getlength(t)
    for i,k in enumerate(t):
        d.text((x,y),k,font=f,fill=c,anchor='lm'); x+=f.getlength(t[i:i+2])-f.getlength(t[i+1:i+2])+tr
    return x
def redondo(im,caja,r,c):
    x0,y0,x1,y1=[round(v) for v in caja]; m=Image.new('L',((x1-x0)*4,(y1-y0)*4),0)
    ImageDraw.Draw(m).rounded_rectangle((0,0,m.width-1,m.height-1),r*4,fill=255)
    im.paste(c,(x0,y0),m.resize((x1-x0,y1-y0),Image.LANCZOS))
def abre(n):
    im=Image.open(f'{O}/{n}').convert('RGB'); return im,ImageDraw.Draw(im)

im,d=abre('02.png')
d.rectangle((60,930,1020,1030),fill=BG)
f=F('Regular',28)
texto(d,64,959,'¹ Emi jugó 351 minutos con Puebla y 479 con Tigres.',f,SUB,tr=-.5)
texto(d,64,998,'² Laínez, Loroña y Reyes, en conjunto. Farfán sigue lesionado.',f,SUB,tr=-.5)
im.save(f'{S}/02.png')

im,d=abre('03.png')
d.rectangle((60,490,1020,1050),fill=BG)
filas=[('Éder López',1.81,AZ),('Echeverría',1.37,AZ),('Duarte',1.35,AZ),('Liga MX¹',1.04,INK),('Tigres²',0.43,GRIS)]
for i,(n,v,c) in enumerate(filas):
    y=520+i*83
    texto(d,64,y,n,F('Bold',33),INK,tr=-1)
    redondo(im,(370,y-19,888,y+20),6,PISTA)
    x=370+round(518*v/2); redondo(im,(370,y-19,x,y+20),6,c); d.rectangle((x-8,y-19,x,y+19),fill=c)
    texto(d,1016,y,f'{v:.2f}',F('Bold',38),INK,'rm',tr=-1)
for k,t in enumerate(['¹ El valor de en medio entre 12 laterales izquierdos (600 min o más).','² Laínez, Loroña y Reyes, en conjunto.','Los candidatos también jugaron como carrileros o volantes.']):
    texto(d,64,938+k*39,t,f,SUB,tr=-.5)
im.save(f'{S}/03.png')

im,d=abre('09.png')
g=F('SemiBold',24)
for y,t,ext in [(414,'Ocupa plaza de extranjero',1),(564,'No ocupa plaza',0),(714,'No ocupa plaza',0),(864,'Ocupa plaza de extranjero',1)]:
    w=g.getlength(t)+36
    redondo(im,(1016-w,y-22,1016,y+22),22,(16,39,74) if ext else (224,234,250))
    d.text((1016-w/2,y),t,font=g,fill=(255,255,255) if ext else (16,58,120),anchor='mm')
im.save(f'{S}/09.png')
