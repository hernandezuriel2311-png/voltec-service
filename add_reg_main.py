with open("main.py", "r") as f:
    c = f.read()

c = c.replace(
    'cant_a = _ent(datos.get("cant_aires"), "Aires")',
    'cant_a = _ent(datos.get("cant_aires"), "Aires")\n    c_reg = _ent(datos.get("cajas_registro"), "Cajas de registro")'
)
c = c.replace(
    'f"Cajas octogonales: {lum} | Cajas 2x4: {tomas_120+tomas_220+doble_via+p_doble+p_mix}"',
    'f"Cajas octogonales: {lum} | Cajas 2x4: {tomas_120+tomas_220+doble_via+p_doble+p_mix} | Cajas de registro: {c_reg}"'
)
with open("main.py", "w") as f:
    f.write(c)
print("MAIN CAJAS REGISTRO OK")
