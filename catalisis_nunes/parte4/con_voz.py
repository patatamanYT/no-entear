"""Une la voz de Jaime con pizarra3: el video se acomoda al ritmo de la voz. Escenas y textos son los de la versión 3.
Uso: python3 con_voz.py audio salida.wav | parte 0..3 salida.mp4 | cuadro t1 t2 ... salida.png (tiempos del video final)"""
import os, sys, subprocess, numpy as np
from scipy.interpolate import PchipInterpolator
INI = .35                                             # recorte del silencio inicial de la grabación
PAUSA = [(9.57,.4), (22.85,1.0), (29.85,.5), (45.8,.5)]   # (segundo de la grabación, silencio que se agrega)
FIN = 60.65-INI+sum(p for _, p in PAUSA)+1.55
sal = lambda v: v-INI+sum(p for a, p in PAUSA if v > a)    # segundo de la grabación -> video final
# (segundo de la grabación, segundo de pizarra3, qué se oye)
ANCLA = [(3.87,3.9,'Su base'), (8.25,9.4,'Le gusta salir en corto'), (10.96,13.0,'dos de cada tres'), (14.32,16.3,'Si el rival aprieta'), (15.77,17.1,'los dos contenciones'),
         (18.73,19.8,'Eso abre un hueco'), (21.12,22.7,'ahí aparece'), (23.2,27.1,'También puede bajar'), (24.8,28.7,'con los centrales'), (26.1,29.9,'suben los laterales'),
         (28.42,32.9,'cuatro defensas'), (30.31,35.5,'El extremo atrae'), (31.6,36.7,'el lateral pasa'), (33.2,38.8,'al área'), (34.6,40.2,'el otro extremo'), (35.25,41.2,'Por eso anotan'),
         (37.63,44.2,'Sin balón'), (40.66,47.2,'La idea'), (42.2,48.9,'a la banda'), (43.2,50.0,'sin opciones'), (44.4,51.2,'robar arriba'), (46.07,53.9,'Si la pierde'),
         (47.74,55.9,'van por ella'), (49.1,57.5,'el riesgo'), (51.4,59.2,'mucho campo atrás'), (53.31,61.2,'Con Tigres'), (56.2,65.2,'9 de enero')]
_x = [0]+[sal(a) for a, _, _ in ANCLA]+[FIN]; _y = [0]+[b for _, b, _ in ANCLA]+[69.0]
mapa = PchipInterpolator(_x, _y)
# subtítulos: (segundo de la grabación en que empieza, en que termina, texto tal como lo dice)
SUB = [(.5,2.18,'Así juegan los equipos de'), (2.0,3.5,'Tiago Nunes, en un minuto.'), (3.8,5.8,'Su base es el 4-2-3-1,'), (6.1,7.6,'el dibujo que más ha usado.'), (8.2,9.4,'Le gusta salir en corto.'),
  (9.8,11.9,'En Liga de Quito, dos de cada tres'), (11.76,13.5,'pases de su portero fueron así.'), (14.2,15.3,'Si el rival aprieta,'), (15.78,18.1,'los dos contenciones se acercan y lo atraen.'),
  (18.68,20.7,'Eso abre un hueco a su espalda,'), (20.9,22.4,'y ahí aparece el mediapunta.'), (23.2,25.6,'También puede bajar un contención con los centrales.'), (26.06,27.1,'Así suben los laterales,'), (27.12,29.3,'y quedan cinco contra cuatro defensas.'),
  (30.3,31.1,'El extremo atrae,'), (31.54,32.7,'el lateral pasa por fuera'), (33.0,34.7,'y al área llega el otro extremo.'), (35.2,36.85,'Por eso anotan tanto los de arriba.'), (37.6,40.1,'Sin balón, presiona desde la salida rival.'),
  (40.62,42.5,'La idea es llevarlo a la banda,'), (42.86,43.8,'dejarlo sin opciones'), (44.2,45.1,'y robar arriba.'), (45.95,48.4,'Si la pierde, los más cercanos van por ella.'), (48.9,49.65,'¿Y el riesgo?'), (49.9,52.35,'Si lo superan, queda mucho campo atrás.'),
  (53.25,55.5,'Con Tigres ya empezó con el 4-2-3-1.'), (56.15,57.9,'El 9 de enero, contra Santos,'), (58.3,59.6,'veremos cuánto se parece.')]
TT = bool(os.environ.get('TIKTOK'))                    # TIKTOK=1: cancha más chica y subtítulos más arriba
YSUB, ZC, YDAT = (1462, .81, 1535) if TT else (1572, .9, 1645)
_s = {}
def placa(P, x):
    if x not in _s:
        f = P.fuente('700-normal', 46); w = int(f.getlength(x))+44; im = P.Image.new('RGBA', (w*2, 136)); d = P.ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, w*2-1, 135), 26, fill=(14,38,16,120)); im = im.resize((w, 68), P.Image.LANCZOS); P.ImageDraw.Draw(im).text((w/2, 35), x, font=f, fill=(255,255,255,255), anchor='mm')
        assert w < 1000, x; _s[x] = im
    return _s[x]
def cuadro(P, t):
    g = P.cuadro(float(mapa(t)))
    for k, (a, b, x) in enumerate(SUB):
        i, f = sal(a)-.06, min(sal(b)+.3, sal(SUB[k+1][0])-.06 if k+1 < len(SUB) else 99)
        if i <= t < f:
            L = P.Image.fromarray(g).convert('RGBA'); P.pega(L, placa(P, x), 540, 300 if k < 2 and not TT else YSUB, min(1, (t-i)/.1+.2, (f-t)/.08+.2)); g = np.array(L.convert('RGB'))
    return g
def audio(out):
    sr = 48000
    r = subprocess.run(['ffmpeg','-v','error','-i','voz/voz_mejorada.flac','-ac','1','-ar',str(sr),'-f','f32le','-'], capture_output=True, check=True).stdout
    a = np.frombuffer(r, np.float32); c = int(.02*sr); w = np.linspace(0, 1, c)
    cuarto = a[int(29.42*sr):int(30.2*sr)]; cuarto = np.concatenate([cuarto, cuarto[::-1]]*3)   # ruido del mismo cuarto para las pausas
    def une(x, y): return np.concatenate([x[:-c], x[-c:]*(1-w)+y[:c]*w, y[c:]])
    o = a[int(INI*sr):int(PAUSA[0][0]*sr)]
    for k, (t, p) in enumerate(PAUSA):
        o = une(une(o, cuarto[:int(p*sr)+2*c]), a[int(t*sr):int((PAUSA[k+1][0] if k+1 < len(PAUSA) else 60.65)*sr)])
    o = une(o, cuarto[:int(1.55*sr)+c]); o = o[:int(FIN*sr)].copy(); f = int(.03*sr); o[:f] *= np.linspace(0,1,f); f = int(.6*sr); o[-f:] *= np.linspace(1,0,f)
    lim = 'highpass=f=75,equalizer=f=3200:t=q:w=1.2:g=2,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=140,loudnorm=I=-14:TP=-1.5:LRA=7'
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-af',lim,'-ar',str(sr),out], input=o.astype(np.float32).tobytes(), check=True)
    print(round(len(o)/sr,2), 's')
if __name__ == '__main__':
    if sys.argv[1] == 'audio': audio(sys.argv[2]); sys.exit()
    if sys.argv[1] == 'mapa':
        t = np.arange(0, FIN, .1); v = np.gradient(mapa(t), t); print('fin', round(FIN,2), 'velocidad', v.min().round(2), v.max().round(2)); print([(round(float(x),1), round(float(y),1)) for x, y in zip(t, v) if y > 1.75]); sys.exit()
    import pizarra3 as P
    P.ARRIBA = TT; P.YAVISO, P.YDATOS = 446, YDAT
    _cam = P.camara; P.camara = lambda t: (lambda s, ax, oy: (s*ZC, ax, oy*ZC))(*_cam(t))   # cancha al 90 % para dejar lugar a los subtítulos
    P.principal(sys.argv, lambda t: cuadro(P, t), FIN)
