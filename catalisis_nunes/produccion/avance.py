import fitz,subprocess as sp
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
for k,f in [('a','Anton.ttf'),('s','../serie/fonts/LiberationSerif-Italic.ttf'),('b','../serie/fonts/I800.ttf'),('r','../serie/fonts/I500.ttf')]:fm.registerFont(TTFont(k,f))
cream='#f3eee3';gold='#eac27b'
c=Canvas('story2.pdf',pagesize=(1080,1920))
def txt(t,y,w,h,f='b',col=cream):
 c.saveState();c.setFillColor(HexColor(col));c.translate((1080-w)/2,1920-y);c.scale(w/fm.stringWidth(t,f,h),1);c.setFont(f,h);c.drawString(0,0,t);c.restoreState()
txt('catálisis',306,224,55);c.showPage()
c.setFillColor(HexColor(cream));c.rect(0,0,1080,1920,fill=1,stroke=0)
txt('El plantel de',436,798,173,'s','#996821');txt('TIGRES',924,1008,517,'a','#171613');c.showPage()
txt('catálisis',330,236,57)
c.drawImage('../serie/escudos/UANL.png',445,1920-685,190,275,mask='auto',preserveAspectRatio=True)
txt('¿QUIÉN ENCAJA',919,917,168,'a');txt('con Nunes?',1142,884,231,'s',gold);c.showPage()
txt('19 jugadores de campo',1409,540,46,'r')
txt('P A R T E   2    /    E N   E L   P E R F I L',1505,620,33);c.showPage()
for t in ['@CLUBTIGRES','@LIBERTADORES']:
 txt('VIDEO    '+t,1594,320,26);c.showPage()
c.save()
doc=fitz.open('story2.pdf')
for i,p in enumerate(doc):p.get_pixmap(alpha=True).save('pl%d.png'%i)
