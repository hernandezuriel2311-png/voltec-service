with open("app_flet.py", "r") as f:
    code = f.read()

viejo = 'txt_telefono = campo("Teléfono (8 dígitos)", ft.KeyboardType.PHONE, "7123-4567")'
nuevo = '''txt_telefono = campo("Teléfono (8 dígitos)", ft.KeyboardType.NUMBER, "7123-4567")
    txt_telefono.max_length = 9
    def al_escribir_tel(_e):
        txt_telefono.value = formatear_telefono_8_digitos(txt_telefono.value or "")
        page.update()
    txt_telefono.on_change = al_escribir_tel'''

code = code.replace(viejo, nuevo)
with open("app_flet.py", "w") as f:
    f.write(code)
print("TELEFONO CONFIGURADO OK")
