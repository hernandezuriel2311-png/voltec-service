with open("app_flet.py", "r") as f:
    lines = f.readlines()

for idx, ln in enumerate(lines):
    if "link_wa =" in ln:
        lines[idx] = '        link_wa = "https://whatsapp.com" + chr(63) + "text" + chr(61) + quote(texto)\n'

with open("app_flet.py", "w") as f:
    f.writelines(lines)
print("URL CON PARAMETROS INTACTOS OK")
