import os, glob
from PIL import Image, ImageDraw

carpetas = ["/sdcard/Pictures/*", "/sdcard/Download/*", "/sdcard/DCIM/**/*"]
imgs = []
for pat in carpetas:
    imgs += [f for f in glob.glob(pat, recursive=True) if f.lower().endswith((".png", ".jpg", ".jpeg"))]

imgs.sort(key=os.path.getmtime, reverse=True)
if not imgs:
    print("No se encontro imagen reciente en Pictures/Download")
else:
    src = imgs[0]
    im = Image.open(src).convert("RGBA").resize((512, 512))
    mask = Image.new("L", (512, 512), 0)
    ImageDraw.Draw(mask).ellipse((18, 18, 494, 494), fill=255)
    im.putalpha(mask)
    im.save("assets/logo_vs.png")
    c = open("app_flet.py").read().replace('src="/icon.png"', 'src="/logo_vs.png"')
    open("app_flet.py", "w").write(c)
    print("LOGO VS RECORTADO Y CONECTADO DESDE:", src)
