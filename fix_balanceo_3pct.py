h = open("herramientas_nec.py").read()

viejo = '''    vals.sort(reverse=True)
    l1, l2 = [], []
    s1, s2 = 0.0, 0.0
    for v in vals:
        if s1 <= s2:
            l1.append(v); s1 += v
        else:
            l2.append(v); s2 += v'''

nuevo = '''    vals.sort(reverse=True)
    # Particion optima exacta (hasta 18 circuitos) para lograr el minimo desbalance posible
    n = min(len(vals), 18)
    mejor_diff = float("inf")
    mejor_mask = 0
    for mask in range(1 << n):
        t1 = sum(vals[i] for i in range(n) if (mask >> i) & 1)
        t2 = sum(vals[:n]) - t1
        if abs(t1 - t2) < mejor_diff:
            mejor_diff = abs(t1 - t2)
            mejor_mask = mask
    l1 = [vals[i] for i in range(n) if (mejor_mask >> i) & 1]
    l2 = [vals[i] for i in range(n) if not ((mejor_mask >> i) & 1)]
    s1, s2 = sum(l1), sum(l2)
    for v in vals[n:]:
        if s1 <= s2: l1.append(v); s1 += v
        else: l2.append(v); s2 += v'''

h = h.replace(viejo, nuevo)
h = h.replace('estado = "OK (Equilibrado <= 10%)" if desb <= 10.0 else "⚠️ Revisa distribución (> 10%)"', 'estado = "OK (Equilibrado <= 3%)" if desb <= 3.0 else "⚠️ Excede 3% — Reubica cargas"')

open("herramientas_nec.py", "w").write(h)
print("BALANCEO OPTIMO <= 3% ACTUALIZADO OK")
