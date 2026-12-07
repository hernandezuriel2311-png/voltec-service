with open("app_flet.py", "r") as f:
    c = f.read()

viejo = '''        import subprocess; subprocess.run(["termux-clipboard-set"], input=texto.encode(), check=False)
        aviso("Copiado para WhatsApp", "Resumen copiado al portapapeles. Pégalo directo en el chat del cliente.")'''

nuevo = '''        from urllib.parse import quote
        page.launch_url(f"https://wa.me{quote(texto)}")'''

c = c.replace(viejo, nuevo)
with open("app_flet.py", "w") as f:
    f.write(c)
print("WHATSAPP DIRECTO LISTO")
