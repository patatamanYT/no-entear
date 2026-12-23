"""Láminas en video (1 portada y 9 cierre). Correr desde catalisis_nunes/ después de laminas.py: python valiente/portada_video.py 1|9"""
import subprocess, sys, tempfile
from PIL import Image, ImageDraw
D = 'valiente/'; T = tempfile.mkdtemp(); X = .45
n = sys.argv[1]
INI, A, B, Y = {'1': (29.3, 8.8, 3.2, 430), '9': (18.0, 10.0, 0, 410)}[n]      # segundo inicial, afición, plantel, alto de la ventana
b = Image.open(f'{D}0{n}.png').convert('RGBA')                      # base con hueco de esquinas redondas
m = Image.new('L', (952 * 4, 600 * 4), 255); ImageDraw.Draw(m).rounded_rectangle((0, 0, 3807, 2399), 88, fill=0)
al = Image.new('L', b.size, 255); al.paste(m.resize((952, 600), Image.LANCZOS), (64, Y)); b.putalpha(al); b.save(T + '/b.png')
Image.open('reels/rec/trio.png').convert('RGB').crop((0, 0, 952, 600)).save(T + '/t.png')
L = A + B - X if B else A
f = "[0:v]crop=914:576:110:0,scale=952:600:flags=lanczos,fps=30,setsar=1,format=yuv420p[a];"
f += f"[2:v]fps=30,setsar=1,format=yuv420p[p];[a][p]xfade=transition=slideleft:duration={X}:offset={A - X}[v];" if B else "[a]null[v];"
f += (f"color=0x0d1b33:s=1080x1350:r=30:d={L}[c];[c][v]overlay=64:{Y}[w];[w][1:v]overlay=0:0,format=yuv420p[o];"
      f"[0:a]atrim=0:{L},loudnorm=I=-16:TP=-1.5,afade=t=in:d=0.15,afade=t=out:st={L - 1.2}:d=1.2[s]")
en = ['-ss', str(INI), '-t', '12', '-i', D + 'video/aficion.mp4', '-i', T + '/b.png'] + (['-loop', '1', '-t', str(B), '-i', T + '/t.png'] if B else [])
subprocess.run(['ffmpeg', '-v', 'error', '-y', *en, '-filter_complex', f, '-map', '[o]', '-map', '[s]', '-t', str(L), '-c:v', 'libx264', '-crf', '17', '-preset', 'medium',
                '-c:a', 'aac', '-ar', '48000', '-b:a', '192k', '-movflags', '+faststart', f'{D}0{n}.mp4'], check=True)
