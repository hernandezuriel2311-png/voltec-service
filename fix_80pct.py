with open("main.py", "r") as f:
    c = f.read()

old = '    c_lum = math.ceil(lum / 10.0) if lum > 0 else 0\n    c_t120 = math.ceil(tomas_120 / 8.0) if tomas_120 > 0 else 0'
new = '    c_lum = max(math.ceil(lum / 10.0), math.ceil(w_lum / 1440.0)) if lum > 0 else 0\n    c_t120 = max(math.ceil(tomas_120 / 8.0), math.ceil(w_t120 / CAP_CIRC_TOMAS_20A_80PCT)) if tomas_120 > 0 else 0'
c = c.replace(old, new)
c = c.replace('f"{wl_c:,.0f} W"', 'f"{wl_c:,.0f} W ({wl_c/1800*100:.0f}% cap.)"')
c = c.replace('f"{wt_c:,.0f} W"', 'f"{wt_c:,.0f} W ({wt_c/2400*100:.0f}% cap.)"')

with open("main.py", "w") as f:
    f.write(c)
print("REGLA 80% + MAX PUNTOS OK")
