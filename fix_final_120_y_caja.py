text = open("main.py").read()

inicio = text.index("    ca, cb, brks, i1, i2 =")
fin = text.index("    mat_lns = [")

nuevo = '''    ca, cb, brks, i1, i2 = 0.0, 0.0, [f"Principal: Breaker {'2 polos' if voltaje == 240.0 else '1 polo'} {brk_p} A ({cal_ac})"], [], []
    sobrante_t = tomas_120 % c_t120 if c_t120 > 0 else 0
    for i in range(c_lum):
        idx_l = (c_lum - 1 - i) if (sobrante_t > 0 and c_lum >= 2) else i
        pts_l = (lum // c_lum) + (1 if idx_l < (lum % c_lum) else 0)
        wl_nom = pts_l * 60.0
        wl_125 = wl_nom * 1.25
        i1.append((wl_125, f"Circ. Lum #{i+1} ({pts_l} focos)", "Breaker 15 A | Cable #14 AWG", f"{wl_nom:,.0f} W (x1.25 = {wl_125:,.0f} W | {wl_125/1800*100:.0f}% cap.)"))
    for i in range(c_t120):
        pts_t = (tomas_120 // c_t120) + (1 if i < (tomas_120 % c_t120) else 0)
        wt_nom = pts_t * WATTS_TOMA_120V
        wt_125 = wt_nom * 1.25
        i1.append((wt_125, f"Circ. Tomas 120V #{i+1} ({pts_t} tomas)", "Breaker 20 A | Cable #12 AWG", f"{wt_nom:,.0f} W (x1.25 = {wt_125:,.0f} W | {wt_125/2400*100:.0f}% cap.)"))
    for i, h in enumerate(hps, 1):
        wb = h * 746.0 * 1.25
        bb = 20 if h >= 1.0 else siguiente_breaker((h * 746.0) / voltaje)
        cb_txt = "Cable #12 AWG" if (h >= 1.0 or bb >= 20) else "Cable #14 AWG"
        if voltaje == 240.0 or h >= 2.0: i2.append((wb, f"Bomba #{i} ({h} HP)", f"Breaker 2 polos {bb} A", cb_txt))
        else: i1.append((wb, f"Bomba #{i} ({h} HP)", f"Breaker 1 polo {bb} A", cb_txt))
    for i in range(tomas_220):
        i2.append((WATTS_TOMA_220V * 1.25, f"Circ. Toma 220V #{i+1}", "Breaker 2 polos 20 A | Cable #12 AWG", f"{WATTS_TOMA_220V:,.0f} W"))
    for i, btu in enumerate(btus, 1):
        wa = WATTS_AIRE_BTU[btu] * 1.25
        ba = 20 if btu <= 18000 else 30
        ca_awg = "Cable #12 AWG" if ba == 20 else "Cable #10 AWG"
        i2.append((wa, f"Aire A/C #{i} ({btu:,} BTU)", f"Breaker 2 polos {ba} A | {ca_awg}", f"{WATTS_AIRE_BTU[btu]:,.0f} W"))

    if voltaje == 240.0:
        if len(i1) >= 2:
            from itertools import combinations
            tot1 = sum(x[0] for x in i1)
            mejor_diff, mejor_mask = float("inf"), set()
            for r in range(len(i1) + 1):
                for comb in combinations(range(len(i1)), r):
                    sa = sum(i1[k][0] for k in comb)
                    if abs(sa - (tot1 - sa)) < mejor_diff:
                        mejor_diff, mejor_mask = abs(sa - (tot1 - sa)), set(comb)
            for k, (wi, nom, bt, ex) in enumerate(i1):
                if k in mejor_mask: lin = "Línea A"; ca += wi
                else: lin = "Línea B"; cb += wi
                brks.append(f"{nom} ({lin}): {bt} | {ex}")
        else:
            for wi, nom, bt, ex in i1:
                ca += wi
                brks.append(f"{nom} (Línea A): {bt} | {ex}")
        for wi, nom, bt, ex in i2:
            ca += wi / 2.0; cb += wi / 2.0
            brks.append(f"{nom} (Línea A+B): {bt} | {ex}")
        ia, ib = ca / 120.0, cb / 120.0
        mx = max(ia, ib, 0.001)
        desb = abs(ia - ib) / mx * 100.0
        brks.append(f"Balance: Línea A = {ia:.2f} A | Línea B = {ib:.2f} A | Desbalance: {desb:.1f}% ({'OK <= 3%' if desb <= 3.0 else 'Revisar'})")
    else:
        for wi, nom, bt, ex in i1:
            ca += wi
            brks.append(f"{nom}: {bt} | {ex}")
        for wi, nom, bt, ex in i2:
            ca += wi
            brks.append(f"{nom}: {bt} | {ex}")
        if (w_tot * 1.25) > 4800.0:
            brks.append(f"⚠️ Carga diseño ({w_tot*1.25:,.0f} W) supera límite recomendado 120V (4,800 W): Es adecuado pasar a 240 V.")
        else:
            brks.append("Sistema 120 V (1 fase): Carga dentro de rango seguro (<= 4,800 W).")

    espacios_ocup = (2 if voltaje == 240.0 else 1) + len(i1) + (len(i2) * 2)
    tam_comercial = next((t for t in (4, 6, 8, 12, 16, 20, 24, 30, 42) if t >= espacios_ocup + 2), 42)
    amp_caja = 125 if brk_p <= 100 else 200
    cant_conectores = len(i1) + len(i2) + 2
    txt_tierra = " + 1 Varilla Copperweld 5/8 + conector" if lleva_tierra else ""

'''

open("main.py", "w").write(text[:inicio] + nuevo + text[fin:])
print("TODO ACTUALIZADO AL 100% OK")
