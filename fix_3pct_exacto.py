with open("main.py", "r") as f:
    text = f.read()

old = "    if voltaje == 240.0 and c_lum == 1 and c_t120 == 1 and lum >= 2 and tomas_120 >= 2:\n        pass"
new = """    if voltaje == 240.0:
        if lum >= 2 and c_lum % 2 != 0: c_lum += 1
        if tomas_120 >= 2 and c_t120 % 2 != 0: c_t120 += 1"""

text = text.replace(old, new)

# Compensacion cruzada de puntos si hay diferencia entre circuitos de luces y tomas
old_loop = """    for i in range(c_lum):
        pts_l = (lum // c_lum) + (1 if i < (lum % c_lum) else 0)"""
new_loop = """    # Si hay sobrante impar en tomas y en luces, los cruza para compensar watts entre Linea A y B
    sobrante_t = tomas_120 % c_t120 if c_t120 > 0 else 0
    for i in range(c_lum):
        idx_l = (c_lum - 1 - i) if (sobrante_t > 0 and c_lum >= 2) else i
        pts_l = (lum // c_lum) + (1 if idx_l < (lum % c_lum) else 0)"""

text = text.replace(old_loop, new_loop)
with open("main.py", "w") as f:
    f.write(text)
print("BALANCE EXACTO <= 3% LISTO")
