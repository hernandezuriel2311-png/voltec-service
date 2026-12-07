import os, glob
from PIL import Image, ImageDraw

imgs = [f for f in glob.glob("/sdcard/**/*", recursive=True)
        if f.lower().endswith((".png", ".jpg", ".jpeg"))
        and "screenshot" not in f.lower() and "/android/" not in f.lower()]
imgs.sort(key=os.path.getmtime, reverse=True)

for idx, p in enumerate(imgs[:5]):
    print(f"[{idx}] {p}")

if imgs:
    im = Image.open(imgs[0]).convert("RGBA").resize((512, 512))
    mask = Image.new("L", (512, 512), 0)
    ImageDraw.Draw(mask).ellipse((24, 24, 488, 488), fill=255)
    im.putalpha(mask)
    im.save("assets/logo_vs.png")
    print("APLICADO:", imgs[0])
