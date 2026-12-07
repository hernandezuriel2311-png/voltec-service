with open("app_flet.py", "r") as f:
    code = f.read()

code = code.replace(
    'txt_metros_cable = campo("Total de metros de cable (m)", ft.KeyboardType.NUMBER, "0")',
    'txt_metros_cable = campo("Total de metros de cable (m)", ft.KeyboardType.NUMBER, "0")\n    txt_tecnoducto = campo("Metros de tecnoducto (m)", ft.KeyboardType.NUMBER, "0")'
)
code = code.replace(
    '"total_metros_cable": txt_metros_cable.value,',
    '"total_metros_cable": txt_metros_cable.value, "metros_tecnoducto": txt_tecnoducto.value,'
)
code = code.replace(
    'txt_metros_cable, txt_precio_lum,',
    'txt_metros_cable, txt_tecnoducto, txt_precio_lum,'
)
with open("app_flet.py", "w") as f:
    f.write(code)
print("UI TECNODUCTO OK")
