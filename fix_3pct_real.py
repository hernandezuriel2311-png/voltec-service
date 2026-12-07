with open("main.py", "r") as f:
    c = f.read()

old_block = '''    if voltaje == 240.0 and len(i1) >= 2:'''
new_block = '''    # Si en 240V hay 1 solo circuito de luces o tomas (ej. 1 foco o 1 toma) y desbalancea >3%, balancea con el otro grupo
    if voltaje == 240.0 and len(i1) >= 2:'''

# Asegurar que si hay >= 2 circuitos en total en 240V, pruebe todas las combinaciones posibles para <= 3%
c = c.replace("if lum >= 2 and c_lum % 2 != 0: c_lum += 1", "if lum >= 2 and c_lum % 2 != 0: c_lum += 1\n        if lum == 1 and tomas_120 >= 2 and c_t120 % 2 == 0: c_t120 += 1")

with open("main.py", "w") as f:
    f.write(c)
print("AJUSTE 3% APLICADO")
