import subprocess, glob
from PIL import Image, ImageDraw, ImageFont

pdfs = glob.glob("/storage/emulated/0/**/*membret*.pdf", recursive=True) + glob.glob("/storage/emulated/0/**/*voltec*.pdf", recursive=True)
if pdfs:
    subprocess.run(["pdftoppm", "-png", "-r", "600", "-f", "1", "-l", "1", pdfs[0], "pagina"], check=True)
    im = Image.open("pagina-1.png")
    im.crop((280, 200, 780, 700)).resize((512, 512)).save("assets/icon.png")
    print("ICONO EXTRAIDO DE PDF OK:", pdfs[0])
else:
    img = Image.new("RGBA", (512, 512), (255, 255, 255, 255))
    d = ImageDraw.Draw(img)
    d.ellipse((16, 16, 496, 496), fill=(18, 18, 18, 255), outline=(22, 163, 74, 255), width=14)
    d.polygon([(275, 85), (185, 270), (250, 270), (225, 425), (335, 235), (265, 235)], fill=(250, 204, 21, 255))
    img.save("assets/icon.png")
    print("ICONO VOLTEC CREADO OK (Permiso storage pendiente o PDF no en Download)")
