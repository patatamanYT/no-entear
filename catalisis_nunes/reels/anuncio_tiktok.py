"""Historia de Instagram: ya estamos en TikTok. Uso: python3 anuncio_tiktok.py muestra x.png | salida.mp4 imagen.png"""
from motor import *
import motor
BG, CREMA, VERDE, APAGADO = (0,30,24), (248,243,232), (92,206,110), (158,178,168)
FIN = 9.0; VID = RAIZ+'/parte4/Nunes_TIKTOK.mp4'; TRAMOS = ((1.0,2.6), (19.5,2.6), (27.5,99))      # segundos del video ya publicado
_c = {}
def pantalla(t):
    for a, d in TRAMOS:
        if t < d: break
        t -= d
    c = _c.setdefault('c', cv2.VideoCapture(VID)); k = int((a+max(0, t))*30)
    if _c.get('k') != k:
        if k != _c.get('k', -9)+1: c.set(cv2.CAP_PROP_POS_FRAMES, k)
        _c['q'] = c.read()[1][..., ::-1].astype(np.float32); _c['k'] = k
    return _c['q']
def cuadro(t):
    c = np.empty((H, W, 3), np.float32); c[:] = BG
    pega(c, 'logo_catalisis', 540, 300, 170, (t+.35)/.45)
    txt(c, 'Ya estamos', 540, 500, 118, col=CREMA, al='c', u=(t-.05)/.55); txt(c, 'en TikTok', 540, 625, 136, 'Black', VERDE, 'c', (t-.2)/.55)
    u = sale((t-.45)/.8)
    if u > 0:                                          # celular con el video corriendo
        w, h = 416, 740; x, y = 540-w/2, 690+260*(1-u); caja(c, x-14, y-14, w+28, h+28, 58, (70,98,88), lim(u*3)); caja(c, x-10, y-10, w+20, h+20, 54, (8,12,11), lim(u*3)); foto(c, pantalla(t-.45), x, y, w, h, 44, 1, a=lim(u*3))
    u = (t-1.5)/.5
    if u > 0:
        w = 640*(rebote(u) if u < 1 else 1+.02*max(0, np.sin((t-4)*3.1))*(t > 4)); hh = 118*w/640; caja(c, 540-w/2, 1548-hh/2, w, hh, hh/2, VERDE, lim(u*4)); txt(c, '@catalisis.fc', 540, 1572, 72, 'ExtraBold', BG, 'c', u-.2)
    txt(c, 'Futbol explicado con datos, ahora en video', 540, 1672, 36, 'Medium', APAGADO, 'c', (t-2.0)/.5)
    return np.clip(c, 0, 255).astype(np.uint8)
if __name__ == '__main__':
    cv2.setNumThreads(1); a = sys.argv[1:]
    if a[0] == 'muestra':
        T = (.2,.5,.8,1.7,2.6,4.2,6.5,8.9); g = Image.new('RGB', (8*300, 533))
        for i, t in enumerate(T): g.paste(Image.fromarray(cuadro(t)).resize((300, 533), Image.LANCZOS), (i*300, 0))
        g.save(a[1]); sys.exit()
    b = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-c:v','libx264','-preset','fast','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-t',str(FIN),'-movflags','+faststart',a[0]], stdin=subprocess.PIPE)
    with Pool(4) as p:
        for q in p.imap(cuadro, [k/30 for k in range(int(FIN*30))], 30): b.stdin.write(q.tobytes())
    b.stdin.close(); b.wait(); TRAMOS = ((-.9,99),); Image.fromarray(cuadro(3.0)).save(a[1])
