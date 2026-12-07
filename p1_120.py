t = open("main.py").read()
a = t.index("    ca, cb, brks, i1, i2 =")
b = t.index("    cuadros = [")
n = '''    ca, cb, brks, i1, i2 = 0.0, 0.0, [f"Principal: Breaker {'2 polos' if voltaje == 240.0 else '1 polo'} {brk_p} A ({cal_ac})"], [], []
    for i in range(c_lum):
        pts_l = (lum // c_lum) + (1 if i < (lum % c_lum) else 0)
        wl_n = pts_l * 60.0; wl_d = wl_n * 1.25
        i1.append((wl_d, f"Circ. Lum #{i+1} ({pts_l} focos)", "Breaker 15 A | Cable #14 AWG", f"{wl_n:,.0f} W (x1.25 = {wl_d:,.0f} W | {wl_d/1800*100:.0f}% cap.)"))
    for i in range(c_t120):
        pts_t = (tomas_120 // c_t120) + (1 if i < (tomas_120 % c_t120) else 0)
        wt_n = pts_t * WATTS_TOMA_120V; wt_d = wt_n * 1.25
        i1.append((wt_d, f"Circ. Tomas 120V #{i+1} ({pts_t} tomas)", "Breaker 20 A | Cable #12 AWG", f"{wt_n:,.0f} W (x1.25 = {wt_d:,.0f} W | {wt_d/2400*100:.0f}% cap.)"))
'''
open("main.py", "w").write(t[:a] + n + t[b:])
print("P1 OK")
