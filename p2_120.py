t = open("main.py").read()
b = t.index("    cuadros = [")
n = '''    for i, h in enumerate(hps, 1):
        wb = h * 746.0 * 1.25; bb = 20 if h >= 1.0 else siguiente_breaker((h * 746.0) / voltaje)
        if voltaje == 240.0 or h >= 2.0: i2.append((wb, f"Bomba #{i} ({h} HP)", f"Breaker 2 polos {bb} A", "Cable #12 AWG"))
        else: i1.append((wb, f"Bomba #{i} ({h} HP)", f"Breaker 1 polo {bb} A", "Cable #12 AWG"))
    for i in range(tomas_220): i2.append((WATTS_TOMA_220V * 1.25, f"Circ. Toma 220V #{i+1}", "Breaker 2 polos 20 A | Cable #12 AWG", f"{WATTS_TOMA_220V:,.0f} W"))
    for i, btu in enumerate(btus, 1):
        ba = 20 if btu <= 18000 else 30
        i2.append((WATTS_AIRE_BTU[btu] * 1.25, f"Aire A/C #{i} ({btu:,} BTU)", f"Breaker 2 polos {ba} A", f"{WATTS_AIRE_BTU[btu]:,.0f} W"))
    if voltaje == 240.0:
        for wi, nom, bt, ex in sorted(i1, key=lambda x: x[0], reverse=True):
            if ca <= cb: lin = "Línea A"; ca += wi
            else: lin = "Línea B"; cb += wi
            brks.append(f"{nom} ({lin}): {bt} | {ex}")
        for wi, nom, bt, ex in i2: ca += wi / 2.0; cb += wi / 2.0; brks.append(f"{nom} (Línea A+B): {bt} | {ex}")
        ia, ib = ca / 120.0, cb / 120.0; desb = abs(ia - ib) / max(ia, ib, 0.001) * 100.0
        brks.append(f"Balance: Línea A = {ia:.2f} A | Línea B = {ib:.2f} A | Desbalance: {desb:.1f}%")
    else:
        for wi, nom, bt, ex in i1 + i2: brks.append(f"{nom}: {bt} | {ex}")
        brks.append("⚠️ Carga diseño > 4,800 W: Es adecuado pasar a 240 V." if (w_tot * 1.25) > 4800.0 else "Sistema 120 V: Carga dentro de rango seguro (<= 4,800 W).")
    esp = (2 if voltaje == 240.0 else 1) + len(i1) + len(i2) * 2
    tc = next((x for x in (4, 6, 8, 12, 16, 20, 24, 30) if x >= esp + 2), 30)
'''
open("main.py", "w").write(t[:b] + n + t[b:])
print("P2 OK")
