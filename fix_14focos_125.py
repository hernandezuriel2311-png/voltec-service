with open("main.py", "r") as f:
    text = f.read()

inicio = text.index("    c_lum =")
fin = text.index("    for i in range(tomas_220):")

nuevo = """    # Maximo 14 focos por breaker 15A y maximo 8 tomas 120V por breaker 20A, con factor 1.25 (125%)
    c_lum = math.ceil(lum / 14.0) if lum > 0 else 0
    c_t120 = max(math.ceil(tomas_120 / 8.0), math.ceil((w_t120 * 1.25) / 2400.0)) if tomas_120 > 0 else 0
    if voltaje == 240.0 and c_lum == 1 and c_t120 == 1 and lum >= 2 and tomas_120 >= 2:
        pass

    ca, cb, brks, i1, i2 = 0.0, 0.0, [f"Principal: Breaker 2 polos {brk_p} A ({cal_ac})"], [], []
    for i in range(c_lum):
        pts_l = (lum // c_lum) + (1 if i < (lum % c_lum) else 0)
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

    if voltaje == 240.0 and len(i1) >= 2:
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
        for wi, nom, bt, ex in sorted(i1, key=lambda x: x[0], reverse=True):
            if ca <= cb: lin = "Línea A"; ca += wi
            else: lin = "Línea B"; cb += wi
            brks.append(f"{nom} ({lin}): {bt} | {ex}")

"""

text = text[:inicio] + nuevo + text[fin:]
text = text.replace(
    'f"Carga total: {w_tot:,.0f} W | Corriente: {amp_tot:.2f} A"',
    'f"Carga nominal: {w_tot:,.0f} W | Carga diseño (x1.25): {w_tot*1.25:,.0f} W ({amp_tot*1.25:.2f} A)"'
)
with open("main.py", "w") as f:
    f.write(text)
print("14 FOCOS + FACTOR 1.25 OK")
