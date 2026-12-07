with open("main.py", "r") as f:
    c = f.read()

c = c.replace(
    'p_toma = _dec(datos.get("precio_toma"), "Precio toma") or 18.0',
    '''p_toma = _dec(datos.get("precio_toma"), "Precio toma") or 18.0
    p_dv = _dec(datos.get("precio_dv"), "Precio doble via") or PRECIO_DOBLE_VIA_DEF
    p_t220 = _dec(datos.get("precio_t220"), "Precio toma 220V") or PRECIO_TOMA_220_DEF
    p_bomba = _dec(datos.get("precio_bomba"), "Precio bomba") or PRECIO_BAJADA_BOMBA
    p_aire = _dec(datos.get("precio_aire"), "Precio aire") or PRECIO_BAJADA_AIRE'''
)
c = c.replace(
    'mo_dv, mo_t220, mo_b, mo_a, mo_pl = doble_via * PRECIO_DOBLE_VIA_DEF, tomas_220 * PRECIO_TOMA_220_DEF, cant_b * PRECIO_BAJADA_BOMBA, cant_a * PRECIO_BAJADA_AIRE, (p_doble + p_mix) * 5.0',
    'mo_dv, mo_t220, mo_b, mo_a, mo_pl = doble_via * p_dv, tomas_220 * p_t220, cant_b * p_bomba, cant_a * p_aire, (p_doble + p_mix) * 5.0'
)
c = c.replace(
    '"membrete": {"cliente": cliente, "direccion": direccion, "telefono": telefono, "asunto": ASUNTO_MEMBRETE_FIJO}}',
    '"total_mo": tot_mo, "membrete": {"cliente": cliente, "direccion": direccion, "telefono": telefono, "asunto": ASUNTO_MEMBRETE_FIJO}}'
)
with open("main.py", "w") as f:
    f.write(c)
print("MAIN TARIFAS Y TOTAL OK")
