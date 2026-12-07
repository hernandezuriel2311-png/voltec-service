with open("app_flet.py", "r") as f:
    c = f.read()

c = c.replace(
    'txt_tecnoducto = campo("Metros de tecnoducto (m)", ft.KeyboardType.NUMBER, "0")',
    'txt_tecnoducto = campo("Metros de tecnoducto (m)", ft.KeyboardType.NUMBER, "0")\n    txt_cajas_reg = campo("Cajas de registro (4x4 / 5x5)", ft.KeyboardType.NUMBER, "0")'
)
c = c.replace(
    '"metros_tecnoducto": txt_tecnoducto.value,',
    '"metros_tecnoducto": txt_tecnoducto.value, "cajas_registro": txt_cajas_reg.value,'
)
c = c.replace(
    'txt_tecnoducto, txt_precio_lum,',
    'txt_tecnoducto, txt_cajas_reg, txt_precio_lum,'
)
with open("app_flet.py", "w") as f:
    f.write(c)
print("UI CAJAS REGISTRO OK")
