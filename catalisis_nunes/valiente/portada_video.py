"""Portada en video: afición (29.3-38.1 s) y luego el plantel. Correr desde catalisis_nunes/ después de laminas.py 1."""
import subprocess, tempfile, os
from PIL import Image, ImageDraw
D = 'valiente/'; T = tempfile.mkdtemp(); A, B, X = 8.8, 3.2, .45
b = Image.open(D + '01.png').convert('RGBA')                      # base con hueco de esquinas redondas
m = Image.new('L', (952 * 4, 600 * 4), 255); ImageDraw.Draw(m).rounded_rectangle((0, 0, 3807, 2399), 88, fill=0)
al = Image.new('L', b.size, 255); al.paste(m.resize((952, 600), Image.LANCZOS), (64, 430)); b.putalpha(al); b.save(T + '/b.png')
Image.open('reels/rec/trio.png').convert('RGB').crop((0, 0, 952, 600)).save(T + '/t.png')
f = (f"[0:v]crop=914:576:110:0,scale=952:600:flags=lanczos,fps=30,setsar=1,format=yuv420p[a];"
     f"[1:v]fps=30,setsar=1,format=yuv420p[p];[a][p]xfade=transition=slideleft:duration={X}:offset={A - X}[v];"
     f"color=0x0d1b33:s=1080x1350:r=30:d={A + B - X}[c];[c][v]overlay=64:430[w];[w][2:v]overlay=0:0,format=yuv420p[o];"
     f"[0:a]atrim=0:{A + B - X},loudnorm=I=-16:TP=-1.5,afade=t=in:d=0.15,afade=t=out:st={A + B - X - 1.2}:d=1.2[s]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '29.3', '-t', '12', '-i', D + 'video/aficion.mp4', '-loop', '1', '-t', str(B), '-i', T + '/t.png', '-i', T + '/b.png',
                '-filter_complex', f, '-map', '[o]', '-map', '[s]', '-t', str(A + B - X), '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-c:a', 'aac', '-ar', '48000', '-b:a', '192k', '-movflags', '+faststart', D + '01.mp4'], check=True)
