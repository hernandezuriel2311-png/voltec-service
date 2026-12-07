c = open("subpanel.py").read()

c = c.replace(
    "    amp_dis = amp_nom * 1.25",
    "    amp_dis = max(100.0, amp_nom * 1.25)"
)
c = c.replace(
    "    brk_alim = next((b for b in (20, 30, 40, 50, 60, 70, 80, 100, 125, 150, 175) if b >= amp_dis), 175)",
    "    brk_alim = next((b for b in (100, 125, 150, 175, 200) if b >= amp_dis), 200)"
)
c = c.replace(
    'f"Carga: {w_nom:,.0f} W ({amp_nom:.2f} A) | Diseño (x1.25): {amp_dis:.2f} A",',
    'f"Carga: {w_nom:,.0f} W ({amp_nom:.2f} A) | Servicio mínimo: {amp_dis:.0f} A (Estándar 100 A)",'
)

open("subpanel.py", "w").write(c)
print("ACOMETIDA MINIMA 100A (120V Y 240V) OK")
