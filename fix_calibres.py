with open("main.py", "r") as f:
    c = f.read()

c = c.replace(
    'i1.append((wl_c, f"Circ. Lum #{i+1} ({pts_l} focos)", "Breaker 15 A", f"{wl_c:,.0f} W ({wl_c/1800*100:.0f}% cap.)"))',
    'i1.append((wl_c, f"Circ. Lum #{i+1} ({pts_l} focos)", "Breaker 15 A | Cable #14 AWG", f"{wl_c:,.0f} W ({wl_c/1800*100:.0f}% cap.)"))'
)
c = c.replace(
    'i1.append((wt_c, f"Circ. Tomas 120V #{i+1} ({pts_t} tomas)", "Breaker 20 A", f"{wt_c:,.0f} W ({wt_c/2400*100:.0f}% cap.)"))',
    'i1.append((wt_c, f"Circ. Tomas 120V #{i+1} ({pts_t} tomas)", "Breaker 20 A | Cable #12 AWG", f"{wt_c:,.0f} W ({wt_c/2400*100:.0f}% cap.)"))'
)

with open("main.py", "w") as f:
    f.write(c)
print("CALIBRES #14 Y #12 OK")
