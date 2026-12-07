t = open("main.py").read()
t = t.replace('f"Cajas octogonales:', 'f"Caja térmica: {tc} espacios / {125 if brk_p<=100 else 200} A ({esp} ocup.) + barra neutro/tierra, {len(i1)+len(i2)+2} conectores, cinta y tirrap",\n        f"Cajas octogonales:')
open("main.py", "w").write(t)
print("P3 OK")
