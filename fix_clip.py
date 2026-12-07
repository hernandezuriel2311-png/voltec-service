with open("app_flet.py", "r") as f:
    c = f.read()

c = c.replace(
    'page.set_clipboard(texto)',
    'import subprocess; subprocess.run(["termux-clipboard-set"], input=texto.encode(), check=False)'
)

with open("app_flet.py", "w") as f:
    f.write(c)
print("CLIPBOARD WHATSAPP OK")
