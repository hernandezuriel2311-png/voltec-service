with open("main.py", "r") as f:
    code = f.read()

viejo = '''    for wi, nom, bt, ex in sorted(i1, key=lambda x: x[0], reverse=True):
        if ca <= cb: lin = "Línea A"; ca += wi
        else: lin = "Línea B"; cb += wi
        brks.append(f"{nom} ({lin}): {bt} | {ex}")'''

nuevo = '''    # Balanceo fino: si es 240V y hay más de 1 circuito de 120V, equilibra para lograr <= 3% desnivel
    if voltaje == 240.0 and len(i1) >= 2:
        from itertools import combinations
        tot1 = sum(x[0] for x in i1)
        mejor_diff = float("inf")
        mejor_mask = set()
        for r in range(len(i1) + 1):
            for comb in combinations(range(len(i1)), r):
                suma_a = sum(i1[idx][0] for idx in comb)
                diff = abs(suma_a - (tot1 - suma_a))
                if diff < mejor_diff:
                    mejor_diff = diff
                    mejor_mask = set(comb)
        for idx, (wi, nom, bt, ex) in enumerate(i1):
            if idx in mejor_mask: lin = "Línea A"; ca += wi
            else: lin = "Línea B"; cb += wi
            brks.append(f"{nom} ({lin}): {bt} | {ex}")
    else:
        for wi, nom, bt, ex in sorted(i1, key=lambda x: x[0], reverse=True):
            if ca <= cb: lin = "Línea A"; ca += wi
            else: lin = "Línea B"; cb += wi
            brks.append(f"{nom} ({lin}): {bt} | {ex}")'''

code = code.replace(viejo, nuevo)
code = code.replace(
    'f"Desbalance entre fases: {desb:.1f}%"',
    'f"Desbalance entre fases: {desb:.1f}% (\'OK <= 3%\' if (voltaje == 240.0 and desb <= 3.0) else \'Revisar reparto\')" if voltaje == 240.0 else f"Desbalance entre fases: {desb:.1f}%"'
)
with open("main.py", "w") as f:
    f.write(code)
print("BALANCE 3% ACTUALIZADO OK")
