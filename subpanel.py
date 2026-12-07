TABLA_AWG = [
    ("#12 AWG", 20, 6.53),
    ("#10 AWG", 30, 4.07),
    ("#8 AWG", 50, 2.55),
    ("#6 AWG", 65, 1.61),
    ("#4 AWG", 85, 1.01),
    ("#2 AWG", 115, 0.635),
    ("#1/0 AWG", 150, 0.399),
    ("#2/0 AWG", 175, 0.317),
]

def calcular_subpanel(distancia_m, valor_carga, unidad, voltaje, calibre_sel):
    d = float(distancia_m or 0)
    v = float(voltaje or 240)
    val = float(valor_carga or 0)
    if d <= 0 or val <= 0:
        return False, ["Ingresa una distancia y una carga mayores a 0."]

    amp_nom = val if unidad == "A" else (val / v)
    amp_dis = amp_nom * 1.25
    w_nom = amp_nom * v

    elegido = None
    cal_por_amp = next((x[0] for x in TABLA_AWG if x[1] >= amp_dis), TABLA_AWG[-1][0])
    for awg, amp_max, ohm_km in TABLA_AWG:
        vd = (2.0 * d * amp_nom * ohm_km) / 1000.0
        pct = (vd / v) * 100.0
        if calibre_sel == "AUTO":
            if amp_max >= amp_dis and pct <= 3.0:
                elegido = (awg, amp_max, vd, pct)
                break
        elif calibre_sel == awg:
            elegido = (awg, amp_max, vd, pct)
            break

    if elegido is None:
        awg, amp_max, ohm_km = TABLA_AWG[-1]
        vd = (2.0 * d * amp_nom * ohm_km) / 1000.0
        pct = (vd / v) * 100.0
        elegido = (awg, amp_max, vd, pct)

    awg, amp_max, vd, pct = elegido
    brk_alim = next((b for b in (20, 30, 40, 50, 60, 70, 80, 100, 125, 150, 175, 200) if b >= amp_dis), 200)
    hilos = "3 hilos de acometida (2 Fases + 1 Neutro) + Tierra física en tablero" if v == 240 else "2 hilos de acometida (1 Fase + 1 Neutro) + Tierra física en tablero"
    metros_tot = d * (3 if v == 240 else 2)

    estado_vd = "OK (Cumple <= 3%)" if pct <= 3.0 else "⚠️ EXCEDE 3% — Sube a un calibre más grueso"
    estado_amp = "OK (Soporta carga x1.25)" if amp_max >= amp_dis else f"⚠️ SOBRECARGA — Cable soporta {amp_max} A y diseño pide {amp_dis:.1f} A"

    lineas = [
        f"Sistema Panel Principal: {int(v)} V | Distancia: {d:.1f} m",
        f"Carga: {w_nom:,.0f} W ({amp_nom:.2f} A) | Diseño (x1.25): {amp_dis:.2f} A",
        f"Cable alimentador: {awg} Cobre THHN (Cap. {amp_max} A)" + (f" [Subido desde {cal_por_amp} por caída > 3%]" if awg != cal_por_amp else ""),
        f"Caída de tensión: {vd:.2f} V ({pct:.2f}%) -> {estado_vd}",
        f"Capacidad térmica: {estado_amp}",
        f"Configuración: {hilos}",
        f"Metraje estimado alimentador: {metros_tot:.1f} m de cable {awg}",
        "Nota técnica: En el panel principal se une neutro con tierra física (puente principal).",
    ]
    return True, lineas

SUELOS_RHO = {
    "Humedo": ("Tierra negra / húmeda", 40.0),
    "Normal": ("Arcilla / tierra normal", 100.0),
    "Seco": ("Tierra seca / compacta", 250.0),
    "Arenoso": ("Suelo arenoso / pedregoso", 500.0),
}

def calcular_puesta_tierra(amp_principal, tipo_suelo, ohm_obj):
    amp = int(float(amp_principal or 100))
    ohm_meta = float(ohm_obj or 25)
    nom_suelo, rho = SUELOS_RHO.get(tipo_suelo, ("Arcilla / tierra normal", 100.0))

    # Calibre conductor tierra segun NEC 250.66 / 250.122
    if amp <= 60: cal_tierra = "#8 AWG Cobre"
    elif amp <= 100: cal_tierra = "#6 AWG Cobre"
    elif amp <= 200: cal_tierra = "#4 AWG Cobre"
    else: cal_tierra = "#2 AWG Cobre"

    # Resistencia teorica 1 varilla 5/8" (r=0.008m, L=2.44m)
    import math
    r_1var = (rho / (2.0 * math.pi * 2.44)) * (math.log((4.0 * 2.44) / 0.008) - 1.0)
    r_con_mej = r_1var * 0.55  # Con mejorador de suelo (bentonita/gel)

    varillas = 1
    factor_terreno = 0.55 if rho >= 250 else 1.0
    while ((r_1var * factor_terreno) / varillas) * (1.0 if varillas == 1 else 1.15) > ohm_meta and varillas < 6:
        varillas += 1

    r_final_sin = (r_1var / varillas) * (1.0 if varillas == 1 else 1.15)
    r_final_con = r_final_sin * 0.55
    sacos_mej = varillas if (r_final_sin > ohm_meta or rho >= 250) else 0
    cable_union = (varillas - 1) * 3.0

    return [
        f"Terreno: {nom_suelo} (Resistividad ~{rho:.0f} Ω·m)",
        f"Conductor de puesta a tierra (para {amp} A): {cal_tierra}",
        f"Resistencia estimada 1 varilla Copperweld 5/8\" x 8': {r_1var:.1f} Ω",
        f"Varillas recomendadas (meta <= {ohm_meta:.0f} Ω): {varillas} varilla(s) Copperweld 5/8\" x 8 pies",
        f"Separación entre varillas: 2.50 m a 3.00 m en línea recta" if varillas > 1 else "Instalación: 1 punto vertical con registro de inspección",
        f"Resistencia final estimada: {r_final_sin:.1f} Ω natural | {r_final_con:.1f} Ω con mejorador",
        f"Materiales tierra: {varillas} varilla(s), {varillas} conector(es) bronce, {sacos_mej} saco(s) de arcilla natural (o tierra negra húmeda)" + (f" + {cable_union:.0f} m cable unión {cal_tierra}" if varillas > 1 else ""),
    ]
