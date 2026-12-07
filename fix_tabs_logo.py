import os
c = open("app_flet.py").read()
c = c.replace("ft.Tab(text=", "ft.Tab(label=")
imgs = [f for f in os.listdir("assets") if f.lower().endswith((".png", ".jpg", ".jpeg"))] if os.path.isdir("assets") else []
if imgs:
    c = c.replace('src="/logo_vs.png"', f'src="/{imgs[0]}"')
open("app_flet.py", "w").write(c)
print("LOGO Y PESTANAS LISTOS:", imgs[0] if imgs else "sin imagen")
