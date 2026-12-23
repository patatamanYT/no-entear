"""Historia: ya estamos en TikTok. El gato del logo se asoma. Uso: python3 anuncio_tiktok.py muestra x.png | salida.mp4 imagen.png"""
import os, sys, subprocess, numpy as np, cv2
R = os.path.dirname(os.path.abspath(__file__)); SAL = [os.path.abspath(x) for x in sys.argv[1:]]; os.chdir(R+'/../parte4'); sys.path.insert(0, '.')
import cierre as K
from PIL import Image, ImageDraw, ImageFont
W, H, FIN = 1080, 1920, 6.0
CREMA, TINTA, VERDE = np.float32((244,239,228)), np.float32((0,34,27)), np.float32((28,140,76))
sale = lambda u: 1-(1-min(1, max(0, u)))**4
Z, YB = 1.68, 581                                      # tamaño del gato; el corte del cuello queda fuera del cuadro
def nitido(m): m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 2.2); return m
OREJA = nitido(K.OREJA)
def gato(t):
    y = 1920+760*(1-sale((t-.15)/.9)); h = 1.
    for q in (2.0, 4.3): h = min(h, max(.12, abs(t-q)/.09))
    c = nitido(K.parpado(h) if h < .99 else K.CABEZA); g = 0
    for q in (2.75, 2.98): g -= 16*np.exp(-((t-q)/.055)**2)          # la oreja se mueve dos veces
    M = np.float32([[Z,0,1050-1140*Z],[0,Z,y-YB*Z]]); o = cv2.warpAffine(c, M, (W, H), flags=cv2.INTER_CUBIC)
    B = np.vstack([cv2.getRotationMatrix2D((985, 420), g, 1), [0,0,1]]); o2 = cv2.warpAffine(OREJA, (np.vstack([M, [0,0,1]])@B)[:2].astype(np.float32), (W, H), flags=cv2.INTER_CUBIC)
    return np.clip((np.maximum(o, o2)-.5)*4+.5, 0, 1)
def letras(s, w=None, px=None, f='Barlow-800-italic.ttf'):
    f = 'rec/'+f; px = px or int(100*w/ImageFont.truetype(f, 100).getlength(s)); q = ImageFont.truetype(f, px); im = Image.new('L', (int(q.getlength(s))+30, int(px*1.3))); ImageDraw.Draw(im).text((8, px), s, font=q, fill=255, anchor='ls'); return np.array(im)/255., px
T = [(*letras('YA ESTAMOS', 900), 470, TINTA, 0), (*letras('EN TIKTOK', 900), 730, VERDE, .08), (*letras('@catalisis.fc', px=92, f='Barlow-700-normal.ttf'), 860, TINTA, .2)]
def cuadro(t):
    c = np.tile(CREMA, (H, W, 1))
    for m, px, y, col, d in T:
        u = sale((t+.25-d)/.5); h, w = m.shape; k = int(h*(1-u)); q = np.zeros_like(m); q[k:] = m[:h-k]; q = q[..., None].astype(np.float32); s = c[y-px:y-px+h, 82:82+w]; q = q[:, :s.shape[1]]; s += (col-s)*q
    a = gato(t)[..., None]; return np.clip(c+(TINTA-c)*a, 0, 255).astype(np.uint8)
def sonido(f):
    """Dos toques cortos, uno por cada movimiento de la oreja; el segundo, más agudo y suave."""
    import wave
    sr = 48000; o = np.zeros(int(FIN*sr)); rs = np.random.RandomState(4)
    for q, f0, v in ((2.75, 760, .42), (2.98, 1010, .34)):
        t = np.arange(int(.16*sr))/sr; fr = f0*(1+.55*np.exp(-t/.012)); x = np.sin(2*np.pi*np.cumsum(fr)/sr)*np.exp(-t/.028)+.25*np.sin(2*np.pi*np.cumsum(fr*2.76)/sr)*np.exp(-t/.010)
        n = np.convolve(rs.randn(len(t)), np.ones(5)/5, 'same')*np.exp(-t/.006)*.35; x = (x+n)*np.minimum(1, t/.0015); i = int((q-.03)*sr); o[i:i+len(t)] += v*x/abs(x).max()
    w = wave.open(f, 'wb'); w.setparams((1, 2, sr, 0, 'NONE', '')); w.writeframes((o*32767).astype(np.int16).tobytes()); w.close()
if __name__ == '__main__':
    cv2.setNumThreads(1)
    if sys.argv[1] == 'muestra':
        g = Image.new('RGB', (6*400, 711))
        for i, t in enumerate((0, .35, .6, 1.5, 2.0, 2.75)): g.paste(Image.fromarray(cuadro(t)).resize((400, 711), Image.LANCZOS), (i*400, 0))
        g.save(SAL[1]); sys.exit()
    sonido(SAL[0]+'.wav'); b = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i',SAL[0]+'.wav','-c:v','libx264','-preset','fast','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ac','2','-t',str(FIN),'-movflags','+faststart',SAL[0]], stdin=subprocess.PIPE)
    with K.Pool(4) as p:
        for q in p.imap(cuadro, [k/30 for k in range(int(FIN*30))], 15): b.stdin.write(q.tobytes())
    b.stdin.close(); b.wait(); os.remove(SAL[0]+'.wav'); Image.fromarray(cuadro(1.6)).save(SAL[1])
