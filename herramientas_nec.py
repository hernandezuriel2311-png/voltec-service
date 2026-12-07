# Area aproximada conductor THHN (mm2) y area util 40% tuberia PVC/EMT (mm2)
AREA_THHN = {
    "#14 AWG": 6.26,
    "#12 AWG": 8.58,
    "#10 AWG": 13.61,
    "#8 AWG": 23.61,
    "#6 AWG": 32.71,
    "#4 AWG": 53.16,
    "#2 AWG": 74.71,
}

TUBOS_40PCT = [
    ('1/2"', 78.0),
    ('3/4"', 137.0),
    ('1"', 222.0),
    ('1 1/4"', 387.0),
    ('1 1/2"', 526.0),
    ('2"', 865.0),
]

def calcular_conduit(cantidades_dict):
    area_tot = 0.0
    total_hilos = 0
    detalle = []
    for cal, cant_str in cantidades_dict.items():
        n = int(float(cant_str or 0))
        if n > 0 and cal in AREA_THHN:
            area_tot += n * AREA_THHN[cal]
            total_hilos += n
            detalle.append(f"{n}x {cal}")
    if total_hilos == 0:
        return False, ["Ingresa al menos 1 conductor para calcular el diámetro de tubería."]

    elegido = None
    for diam, cap40 in TUBOS_40PCT:
        if cap40 >= area_tot:
            pct = (area_tot / (cap40 / 0.40)) * 100.0
            elegido = (diam, pct)
            break

    if not elegido:
        return True, [
            f"Conductores ({total_hilos} hilos): {', '.join(detalle)}",
            f"Área ocupada: {area_tot:.1f} mm²",
            "⚠️ Excede tubería de 2\" — Divide los circuitos en 2 ductos separados.",
        ]

    diam, pct = elegido
    return True, [
        f"Conductores ({total_hilos} hilos): {', '.join(detalle)}",
        f"Diámetro recomendado PVC / EMT: {diam}",
        f"Porcentaje de llenado: {pct:.1f}% (Cumple norma NEC <= 40%)",
        "Recomendación: Deja guía de alambre galvanizado o nylon en tramos largos.",
    ]

def calcular_balanceo_fases(texto_cargas):
    partes = [p.strip() for p in str(texto_cargas or "").replace(";", ",").split(",") if p.strip()]
    vals = []
    for p in partes:
        try:
            v = float(p)
            if v > 0: vals.append(v)
        except ValueError:
            pass
    if len(vals) < 2:
        return False, ["Ingresa al menos 2 circuitos separados por coma (ej: 12, 15, 8, 10)."]

    vals.sort(reverse=True)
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
        else: l2.append(v); s2 += v

    mayor = max(s1, s2)
    desb = ((abs(s1 - s2) / mayor) * 100.0) if mayor > 0 else 0.0
    estado = "OK (Equilibrado <= 3%)" if desb <= 3.0 else "⚠️ Excede 3% — Reubica cargas"

    return True, [
        f"Línea 1 (L1): {', '.join(f'{x:g}A' for x in l1)} -> Total L1 = {s1:.1f} A",
        f"Línea 2 (L2): {', '.join(f'{x:g}A' for x in l2)} -> Total L2 = {s2:.1f} A",
        f"Corriente residual en Neutro: {abs(s1 - s2):.1f} A",
        f"Desbalance entre fases: {desb:.1f}% -> {estado}",
    ]
