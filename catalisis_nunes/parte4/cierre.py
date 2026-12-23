"""Agrega el cierre con la firma de catálisis. Uso: python3 cierre.py entrada.mp4 salida.mp4  |  python3 cierre.py muestra salida.png"""
import sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
W, H, FPS, INI, FIN = 1080, 1920, 30, 62.3, 65.6       # el cierre entra cuando la voz ya terminó (61.7 s)
R = '/usr/share/fonts/opentype/inter/'; BG, INK, SUB = (244,241,236), (22,21,26), (106,101,93)
COL = ((31,157,85), (47,111,208), (224,96,60))          # verde, azul y naranja de las láminas
sale = lambda u: 1-(1-min(1, max(0, u)))**4
def texto(s, f, fz, c):
    f = ImageFont.truetype(R+f, fz); b = f.getbbox(s, anchor='ls'); im = Image.new('RGBA', (b[2]-b[0]+8, int(fz*1.35))); ImageDraw.Draw(im).text((4-b[0], fz), s, font=f, fill=c, anchor='ls'); return im
LOGO, LEMA = texto('catálisis', 'Inter-ExtraBold.otf', 196, INK), texto('futbol explicado con datos', 'Inter-Medium.otf', 50, SUB)
def cierre(g, t):
    """El panel sube y tapa la cancha; la firma entra desde una máscara."""
    y = round(H*(1-sale((t-INI)/.7))); L = Image.fromarray(g).convert('RGB'); P = Image.new('RGB', (W, H), BG)
    def entra(im, cy, t0):
        u = sale((t-t0)/.6)
        if t <= t0: return
        v = Image.new('RGBA', im.size); v.paste(im, (0, round(im.height*(1-u)))); P.paste(v, ((W-im.width)//2, cy-im.height//2), v)
    entra(LOGO, 860, INI+.35); entra(LEMA, 1010, INI+.6)
    d = ImageDraw.Draw(P)
    for k, c in enumerate(COL):
        w = 150*sale((t-INI-.7-.08*k)/.5)
        if w > 2: d.rounded_rectangle((W/2-245+170*k, 1105, W/2-245+170*k+w, 1117), 6, fill=c)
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
