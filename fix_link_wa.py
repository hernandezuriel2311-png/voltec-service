with open("app_flet.py", "r") as f:
    c = f.read()

c = c.replace(
    'link_wa = "https://whatsapp.com" + quote(texto)',
    'link_wa = "https://whatsapp.com" + quote(texto)'
)

with open("app_flet.py", "w") as f:
    f.write(c)
print("LINK API WHATSAPP CORREGIDO OK")
