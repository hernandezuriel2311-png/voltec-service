t = open("main.py").read()

t = t.replace(
    "    ca, cb, brks, i1, i2 = 0.0, 0.0, [f\"Principal: Breaker {'2 polos' if voltaje == 240.0 else '1 polo'} {brk_p} A ({cal_ac})\"], [], []",
    '''    con_ppal = bool(datos.get("con_breaker_principal", False))
    p_txt = f"Principal: Breaker {'2 polos' if voltaje == 240.0 else '1 polo'} {brk_p} A ({cal_ac})" if con_ppal else f"Tablero Main Lug (Sin breaker principal — Acometida {cal_ac}, cap. {brk_p} A)"
    ca, cb, brks, i1, i2 = 0.0, 0.0, [p_txt], [], []'''
)

t = t.replace(
    "    esp = (2 if voltaje == 240.0 else 1) + len(i1) + len(i2) * 2",
    "    esp = ((2 if voltaje == 240.0 else 1) if con_ppal else 0) + len(i1) + len(i2) * 2"
)

open("main.py", "w").write(t)
print("SOPORTE MAIN LUG (SIN BREAKER PRINCIPAL) OK")
