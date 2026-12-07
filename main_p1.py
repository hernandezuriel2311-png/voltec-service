import math
from calculos import (
    ASUNTO_MEMBRETE_FIJO, CAP_CIRC_TOMAS_20A_80PCT, LIMITE_A_120V_RECOMENDADO,
    LIMITE_W_120V_RECOMENDADO, MIN_FOCOS_DESCUENTO, MIN_TOMAS_DESCUENTO,
    OPCIONES_BTU_AIRE, PORCENTAJE_DESCUENTO, PRECIO_BAJADA_AIRE,
    PRECIO_BAJADA_BOMBA, PRECIO_DOBLE_VIA_DEF, PRECIO_TOMA_220_DEF,
    WATTS_TOMA_120V, btu_desde_etiqueta, calcular_potencia_aire,
    calibre_por_carga_y_caida, siguiente_breaker,
)
def formatear_telefono_8_digitos(v):
    d = "".join(c for c in str(v) if c.isdigit())[:8]
    return f"{d[:4]}-{d[4:]}" if len(d) > 4 else d
def _ent(t, n):
    s = (t or "").strip()
    if not s: return 0
    v = int(s)
    if v < 0: raise ValueError(f"{n} no puede ser negativo.")
    return v
def _dec(t, n):
    s = (t or "").strip().replace(",", ".")
    if not s: return 0.0
    v = float(s)
    if math.isnan(v) or math.isinf(v) or v < 0.0: raise ValueError(f"{n} inválido.")
    return v
def _hps(t, cant):
    p = [x.strip().replace(",", ".") for x in (t or "").split(",") if x.strip()]
    if cant <= 0: return []
    if not p: return [1.0] * cant
    res = [float(x) for x in p]
    if any(x <= 0 for x in res): raise ValueError("HP mayor a 0.")
    while len(res) < cant: res.append(res[-1])
    return res[:cant]
def calcular_proyecto_electrico(datos):
    cliente = (datos.get("cliente") or "").strip()
    direccion = (datos.get("direccion") or "").strip()
    telefono = formatear_telefono_8_digitos(datos.get("telefono") or "")
    tipo_obra = (datos.get("tipo_obra") or "nueva").strip().lower()
    voltaje = 240.0 if str(datos.get("voltaje") or "120").strip() == "240" else 120.0
    tierra_rem = bool(datos.get("tierra_remodelacion", False))
    lum = _ent(datos.get("lum"), "Luminarias")
    tomas_120 = _ent(datos.get("tomas_120"), "Tomas 120V")
    doble_via = _ent(datos.get("doble_via"), "Doble vía")
    p_doble = _ent(datos.get("placas_doble_sw"), "Placas dobles")
    p_mix = _ent(datos.get("placas_mixtas"), "Placas mixtas")
    tomas_220 = _ent(datos.get("tomas_220"), "Tomas 220V") if voltaje == 240.0 else 0
    cant_b = _ent(datos.get("cant_bombas"), "Bombas")
    cant_a = _ent(datos.get("cant_aires"), "Aires")
    acom_m = _dec(datos.get("acometida"), "Acometida")
    m_cable = _dec(datos.get("total_metros_cable"), "Metros cable")
    p_lum = _dec(datos.get("precio_lum"), "Precio lum") or 15.0
    p_toma = _dec(datos.get("precio_toma"), "Precio toma") or 18.0
    hps = _hps(datos.get("bomba_hp"), cant_b)
    etiq_a = datos.get("lista_btu_aires") or []
    det_aires, w_aires = [], 0.0
    for i in range(cant_a):
        et = etiq_a[i] if i < len(etiq_a) else OPCIONES_BTU_AIRE[2]
        btu_ef, wa = calcular_potencia_aire(btu_desde_etiqueta(et))
        brk_a, cab_a = (30, "Cable #10") if (int(btu_ef) >= 24000 or wa >= 2200.0) else (20, "Cable #12")
        det_aires.append((i + 1, int(btu_ef), wa, brk_a, cab_a))
        w_aires += wa
    w_lum, w_t120, w_t220 = lum * 60.0, tomas_120 * WATTS_TOMA_120V, tomas_220 * 2400.0
    w_bombas = sum(h * 746.0 for h in hps)
    w_tot = w_lum + w_t120 + w_t220 + w_bombas + w_aires
    amp_tot = w_tot / voltaje if voltaje > 0 else 0.0
    brk_p = siguiente_breaker(amp_tot)
    cal_ac, caida_pct = calibre_por_carga_y_caida(amp_tot, acom_m, voltaje, "10 AWG", 3.0)
    c_t120 = max(1, math.ceil(w_t120 / CAP_CIRC_TOMAS_20A_80PCT)) if w_t120 > 0 else 0
    c_lum = max(1, math.ceil(w_lum / 1200.0)) if w_lum > 0 else 0
    ca, cb, brks, i1, i2 = 0.0, 0.0, [f"Principal: Breaker 2 polos {brk_p} A ({cal_ac})"], [], []
    for i in range(c_lum): i1.append((w_lum / c_lum, f"Circ. Lum #{i+1}", "Breaker 15 A", f"{w_lum/c_lum:,.0f} W"))
    for i in range(c_t120): i1.append((w_t120 / c_t120, f"Circ. Tomas 120V #{i+1}", "Breaker 20 A", f"{w_t120/c_t120:,.0f} W"))
    for i, h in enumerate(hps, 1):
        wb = h * 746.0
        bb = 20 if h >= 1.0 else siguiente_breaker(wb / voltaje)
        cb_txt = "Cable #12" if (h >= 1.0 or bb >= 20) else "Cable #14"
        if voltaje == 240.0 or h >= 2.0: i2.append((wb, f"Bomba #{i} ({h} HP)", f"Breaker 2 polos {bb} A", cb_txt))
        else: i1.append((wb, f"Bomba #{i} ({h} HP)", f"Breaker 1 polo {bb} A", cb_txt))
    for wi, nom, bt, ex in sorted(i1, key=lambda x: x[0], reverse=True):
        if ca <= cb: lin = "Línea A"; ca += wi
        else: lin = "Línea B"; cb += wi
        brks.append(f"{nom} ({lin}): {bt} | {ex}")
    for i in range(tomas_220): i2.append((2400.0, f"Toma 220V #{i+1}", "Breaker 2 polos 20 A", "Cable #12"))
    for na, ba, wa, b2, c2_t in det_aires: i2.append((wa, f"Aire #{na} {ba:,} BTU", f"Breaker 2 polos {b2} A", c2_t))
    for w2, nom2, bt2, cb2 in i2:
        ca += w2 / 2.0; cb += w2 / 2.0
        brks.append(f"{nom2} (Línea A+B): {bt2} | {cb2}")
    desb = (abs(ca - cb) / (ca + cb) * 100.0) if (ca + cb) > 0 else 0.0
    es_nueva = tipo_obra == "nueva"
    inc_tierra = es_nueva or tierra_rem
    mo_tierra = 25.0 if inc_tierra else 0.0
    mo_lum = lum * p_lum * ((1.0 - PORCENTAJE_DESCUENTO) if lum >= MIN_FOCOS_DESCUENTO else 1.0)
    mo_t120 = tomas_120 * p_toma * ((1.0 - PORCENTAJE_DESCUENTO) if tomas_120 >= MIN_TOMAS_DESCUENTO else 1.0)
    mo_dv, mo_t220, mo_b, mo_a, mo_pl = doble_via * PRECIO_DOBLE_VIA_DEF, tomas_220 * PRECIO_TOMA_220_DEF, cant_b * PRECIO_BAJADA_BOMBA, cant_a * PRECIO_BAJADA_AIRE, (p_doble + p_mix) * 5.0
    tot_mo = mo_tierra + mo_lum + mo_t120 + mo_dv + mo_t220 + mo_b + mo_a + mo_pl
    c1 = [f"Obra: {'Servicio Nuevo' if es_nueva else 'Remodelación'} | Sistema: {int(voltaje)} V", f"Carga total: {w_tot:,.0f} W | Corriente: {amp_tot:.2f} A", f"Acometida ({acom_m:.1f} m): {cal_ac} (Caída: {caida_pct:.2f}%)"]
    if voltaje == 120.0 and (w_tot > LIMITE_W_120V_RECOMENDADO or amp_tot > LIMITE_A_120V_RECOMENDADO): c1.append("Aviso: Carga alta para 120V; se recomienda 120/240V.")
    c2 = [*brks, f"Balance: Línea A = {ca/120:.1f} A | Línea B = {cb/120:.1f} A | Desbalance: {desb:.1f}%"]
    c3 = [f"Cajas octogonales: {lum} | Cajas 2x4: {tomas_120+tomas_220+doble_via+p_doble+p_mix}", f"Cable estimado: {m_cable:.1f} m"]
    c4 = []
    if lum > 0: c4.append(f"Luminarias ({lum} x ${p_lum:.2f}): ${mo_lum:,.2f}")
    if tomas_120 > 0: c4.append(f"Tomas 120V ({tomas_120} x ${p_toma:.2f}): ${mo_t120:,.2f}")
    if doble_via > 0: c4.append(f"Doble vía 3-way ({doble_via}): ${mo_dv:,.2f}")
    if tomas_220 > 0: c4.append(f"Tomas 220V ({tomas_220}): ${mo_t220:,.2f}")
    if cant_b > 0: c4.append(f"Bombas ({cant_b}): ${mo_b:,.2f}")
    if cant_a > 0: c4.append(f"Aires A/C ({cant_a}): ${mo_a:,.2f}")
    if mo_pl > 0: c4.append(f"Placas dobles/mixtas ({p_doble+p_mix}): ${mo_pl:,.2f}")
    if inc_tierra: c4.append(f"Puesta a tierra / Copperweld: ${mo_tierra:,.2f}")
    c4.append(f"TOTAL MANO DE OBRA ESTIMADO: ${tot_mo:,.2f}")
    cuadros = [("RESUMEN DE CARGA Y ACOMETIDA", c1), ("DISTRIBUCIÓN Y BALANCE DE CIRCUITOS", c2), ("MATERIALES BÁSICOS ESTIMADOS", c3), ("PRESUPUESTO DE MANO DE OBRA", c4)]
    return {"cuadros": cuadros, "lineas_pdf": [x for t, items in cuadros for x in (t, *items)], "membrete": {"cliente": cliente, "direccion": direccion, "telefono": telefono, "asunto": ASUNTO_MEMBRETE_FIJO}}
