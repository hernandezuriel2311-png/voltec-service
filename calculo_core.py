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
    c_reg = _ent(datos.get("cajas_registro"), "Cajas de registro")
    acom_m = _dec(datos.get("acometida"), "Acometida")
    m_cable = _dec(datos.get("total_metros_cable"), "Metros cable")
    m_tecno = _dec(datos.get("metros_tecnoducto"), "Metros tecnoducto")
    p_lum = _dec(datos.get("precio_lum"), "Precio lum") or 15.0
    p_toma = _dec(datos.get("precio_toma"), "Precio toma") or 18.0
    p_dv = _dec(datos.get("precio_dv"), "Precio doble via") or PRECIO_DOBLE_VIA_DEF
    p_t220 = _dec(datos.get("precio_t220"), "Precio toma 220V") or PRECIO_TOMA_220_DEF
    p_bomba = _dec(datos.get("precio_bomba"), "Precio bomba") or PRECIO_BAJADA_BOMBA
    p_aire = _dec(datos.get("precio_aire"), "Precio aire") or PRECIO_BAJADA_AIRE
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
    # Maximo 14 focos por breaker 15A y maximo 8 tomas 120V por breaker 20A, con factor 1.25 (125%)
    c_lum = math.ceil(lum / 14.0) if lum > 0 else 0
    c_t120 = max(math.ceil(tomas_120 / 8.0), math.ceil((w_t120 * 1.25) / 2400.0)) if tomas_120 > 0 else 0
    if voltaje == 240.0:
        if lum >= 2 and c_lum % 2 != 0: c_lum += 1
        if tomas_120 >= 2 and c_t120 % 2 != 0: c_t120 += 1

    con_ppal = bool(datos.get("con_breaker_principal", False))
    p_txt = f"Principal: Breaker {'2 polos' if voltaje == 240.0 else '1 polo'} {brk_p} A ({cal_ac})" if con_ppal else f"Tablero Main Lug (Sin breaker principal — Acometida {cal_ac}, cap. {brk_p} A)"
    ca, cb, brks, i1, i2 = 0.0, 0.0, [p_txt], [], []
    for i in range(c_lum):
        pts_l = (lum // c_lum) + (1 if i < (lum % c_lum) else 0)
        wl_n = pts_l * 60.0; wl_d = wl_n * 1.25
        i1.append((wl_d, f"Circ. Lum #{i+1} ({pts_l} focos)", "Breaker 15 A | Cable #14 AWG", f"{wl_n:,.0f} W (x1.25 = {wl_d:,.0f} W | {wl_d/1800*100:.0f}% cap.)"))
    for i in range(c_t120):
        pts_t = (tomas_120 // c_t120) + (1 if i < (tomas_120 % c_t120) else 0)
        wt_n = pts_t * WATTS_TOMA_120V; wt_d = wt_n * 1.25
        i1.append((wt_d, f"Circ. Tomas 120V #{i+1} ({pts_t} tomas)", "Breaker 20 A | Cable #12 AWG", f"{wt_n:,.0f} W (x1.25 = {wt_d:,.0f} W | {wt_d/2400*100:.0f}% cap.)"))
    for i, h in enumerate(hps, 1):
        wb = h * 746.0 * 1.25; bb = 20 if h >= 1.0 else siguiente_breaker((h * 746.0) / voltaje)
        if voltaje == 240.0 or h >= 2.0: i2.append((wb, f"Bomba #{i} ({h} HP)", f"Breaker 2 polos {bb} A", "Cable #12 AWG"))
        else: i1.append((wb, f"Bomba #{i} ({h} HP)", f"Breaker 1 polo {bb} A", "Cable #12 AWG"))
    for i in range(tomas_220): i2.append((WATTS_TOMA_220V * 1.25, f"Circ. Toma 220V #{i+1}", "Breaker 2 polos 20 A | Cable #12 AWG", f"{WATTS_TOMA_220V:,.0f} W"))
    for i, btu in enumerate([int(x) for x in datos.get("aires_btu", [])], 1):
        ba = 20 if btu <= 18000 else 30
        i2.append((WATTS_AIRE_BTU[btu] * 1.25, f"Aire A/C #{i} ({btu:,} BTU)", f"Breaker 2 polos {ba} A", f"{WATTS_AIRE_BTU[btu]:,.0f} W"))
    if voltaje == 240.0:
        for wi, nom, bt, ex in sorted(i1, key=lambda x: x[0], reverse=True):
            if ca <= cb: lin = "Línea A"; ca += wi
            else: lin = "Línea B"; cb += wi
            brks.append(f"{nom} ({lin}): {bt} | {ex}")
        for wi, nom, bt, ex in i2: ca += wi / 2.0; cb += wi / 2.0; brks.append(f"{nom} (Línea A+B): {bt} | {ex}")
        ia, ib = ca / 120.0, cb / 120.0; desb = abs(ia - ib) / max(ia, ib, 0.001) * 100.0
        brks.append(f"Balance: Línea A = {ia:.2f} A | Línea B = {ib:.2f} A | Desbalance: {desb:.1f}%")
    else:
        for wi, nom, bt, ex in i1 + i2: brks.append(f"{nom}: {bt} | {ex}")
        brks.append("⚠️ Carga diseño > 4,800 W: Es adecuado pasar a 240 V." if (w_tot * 1.25) > 4800.0 else "Sistema 120 V: Carga dentro de rango seguro (<= 4,800 W).")
    esp = ((2 if voltaje == 240.0 else 1) if con_ppal else 0) + len(i1) + len(i2) * 2
    tc = next((x for x in (4, 6, 8, 12, 16, 20, 24, 30) if x >= esp + 2), 30)
    _ac = _dec(datos.get("acometida"), "Acometida")
    _mc = _dec(datos.get("total_metros_cable"), "Cable")
    _mt = _dec(datos.get("metros_tecnoducto"), "Tecnoducto")
    c1 = [f"Obra: {'Servicio Nuevo' if datos.get('tipo_obra') == 'nueva' else 'Remodelación'} | Sistema: {int(voltaje)} V", f"Carga nominal: {w_tot:,.0f} W | Carga diseño (x1.25): {w_tot*1.25:,.0f} W ({amp_tot*1.25:.2f} A)", f"Acometida ({_ac:.1f} m): {cal_ac} (Principal: {brk_p} A)"]
    c2 = brks
    c3 = [f"Caja térmica: {tc} espacios / {125 if brk_p<=100 else 200} A ({esp} ocup.) + barra neutro/tierra, {len(i1)+len(i2)+2} conectores, cinta y tirrap", f"Cajas octogonales: {lum} | Cajas 2x4: {tomas_120+tomas_220+doble_via+p_doble+p_mix} | Cajas de registro: {c_reg}", f"Cable estimado: {_mc:.1f} m | Tecnoducto: {_mt:.1f} m"]
    tot_mo = (lum*p_lum) + (tomas_120*p_toma) + (doble_via*p_dv) + (tomas_220*p_t220) + (cant_b*p_bomba) + (cant_a*p_aire) + ((p_doble+p_mix)*5.0)
    c4 = [
        f"Luminarias ({lum} x ${p_lum:,.2f}): ${lum*p_lum:,.2f} | Tomas 120V ({tomas_120} x ${p_toma:,.2f}): ${tomas_120*p_toma:,.2f}",
        f"Doble vía ({doble_via} x ${p_dv:,.2f}): ${doble_via*p_dv:,.2f} | Tomas 220V ({tomas_220} x ${p_t220:,.2f}): ${tomas_220*p_t220:,.2f}",
        f"Bombas ({cant_b} x ${p_bomba:,.2f}): ${cant_b*p_bomba:,.2f} | Aires A/C ({cant_a} x ${p_aire:,.2f}): ${cant_a*p_aire:,.2f} | Placas ({p_doble+p_mix} x $5.00): ${(p_doble+p_mix)*5.0:,.2f}",
        f"TOTAL MANO DE OBRA ESTIMADO: ${tot_mo:,.2f}",
    ]
    cuadros = [("RESUMEN DE CARGA Y ACOMETIDA", c1), ("DISTRIBUCIÓN Y BALANCE DE CIRCUITOS", c2), ("MATERIALES BÁSICOS ESTIMADOS", c3), ("PRESUPUESTO DE MANO DE OBRA", c4)]
    return {"cuadros": cuadros, "lineas_pdf": [x for t, items in cuadros for x in (t, *items)], "total_mo": tot_mo, "membrete": {"cliente": cliente, "direccion": direccion, "telefono": telefono, "asunto": ASUNTO_MEMBRETE_FIJO}}
