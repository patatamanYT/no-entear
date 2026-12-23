"""Agrega el cierre con la logo de catálisis. Uso: python3 cierre.py entrada.mp4 salida.mp4  |  python3 cierre.py muestra salida.png"""
import sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
W, H, FPS, INI, FIN = 1080, 1920, 30, 62.3, 65.6       # el cierre entra cuando la voz ya terminó (61.7 s)
R = '/usr/share/fonts/opentype/inter/'; BG, CREMA = (0,30,24), (248,243,232)      # colores del logo
sale = lambda u: 1-(1-min(1, max(0, u)))**4
def texto(s, f, fz, c):
    f = ImageFont.truetype(R+f, fz); b = f.getbbox(s, anchor='ls'); im = Image.new('RGBA', (b[2]-b[0]+8, int(fz*1.35))); ImageDraw.Draw(im).text((4-b[0], fz), s, font=f, fill=c, anchor='ls'); return im
LOGO, LEMA = Image.open('rec/logo_catalisis.png').resize((720, 720), Image.LANCZOS), texto('futbol explicado con datos', 'Inter-SemiBold.otf', 54, CREMA)
def cierre(g, t):
    """El panel sube y tapa la cancha; el logo crece suave y el lema sale de una máscara."""
    y = round(H*(1-sale((t-INI)/.7))); L = Image.fromarray(g).convert('RGB'); P = Image.new('RGB', (W, H), BG)
    u = sale((t-INI-.3)/.7)
    if u > 0:
        n = round(720*(.86+.14*u)); im = LOGO if n == 720 else LOGO.resize((n, n), Image.LANCZOS); im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v*min(1, u*1.3)))); P.paste(im, ((W-n)//2, 850-n//2), im)
    u = sale((t-INI-.75)/.6)
    if u > 0:
        v = Image.new('RGBA', LEMA.size); v.paste(LEMA, (0, round(LEMA.height*(1-u)))); P.paste(v, ((W-LEMA.width)//2, 1300), v)
    L.paste(P, (0, y)); return np.array(L)
if __name__ == '__main__':
    if sys.argv[1] == 'muestra':
        g = np.full((H, W, 3), (85,155,80), np.uint8); s = Image.new('RGB', (4*540, 960))
        for i, t in enumerate((62.45, 62.8, 63.1, 64.5)): s.paste(Image.fromarray(cierre(g, t)).resize((540, 960), Image.LANCZOS), (i*540, 0))
        s.save(sys.argv[2]); sys.exit()
    ent, out = sys.argv[1:3]; n = W*H*3
    a = subprocess.Popen(['ffmpeg','-v','error','-i',ent,'-f','rawvideo','-pix_fmt','rgb24','-'], stdout=subprocess.PIPE)
    b = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',ent,'-map','0:v','-map','1:a','-af',f'apad=whole_dur={FIN}','-c:v','libx264','-preset','fast','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t',str(FIN),'-movflags','+faststart',out], stdin=subprocess.PIPE)
    for k in range(round(FIN*FPS)):
        r = a.stdout.read(n)
        if len(r) == n: g = np.frombuffer(r, np.uint8).reshape(H, W, 3)
        t = k/FPS; b.stdin.write((g if t < INI else cierre(g, t)).tobytes())
    b.stdin.close(); b.wait(); a.wait()
