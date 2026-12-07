t = open("main.py").read()
a = t.index("    c1 = [")
b = t.index("    cuadros = [")
n = '''    _ac = _dec(datos.get("acometida"), "Acometida")
    _mc = _dec(datos.get("total_metros_cable"), "Cable")
    _mt = _dec(datos.get("metros_tecnoducto"), "Tecnoducto")
    c1 = [f"Obra: {'Servicio Nuevo' if datos.get('tipo_obra') == 'nueva' else 'Remodelación'} | Sistema: {int(voltaje)} V", f"Carga nominal: {w_tot:,.0f} W | Carga diseño (x1.25): {w_tot*1.25:,.0f} W ({amp_tot*1.25:.2f} A)", f"Acometida ({_ac:.1f} m): {cal_ac} (Principal: {brk_p} A)"]
    c2 = brks
    c3 = [f"Caja térmica: {tc} espacios / {125 if brk_p<=100 else 200} A ({esp} ocup.) + barra neutro/tierra, {len(i1)+len(i2)+2} conectores, cinta y tirrap", f"Cajas octogonales: {lum} | Cajas 2x4: {tomas_120+tomas_220+doble_via+p_doble+p_mix} | Cajas de registro: {c_reg}", f"Cable estimado: {_mc:.1f} m | Tecnoducto: {_mt:.1f} m"]
    c4 = mo_lns + [f"TOTAL MANO DE OBRA ESTIMADO: ${tot_mo:,.2f}"]
'''
open("main.py", "w").write(t[:a] + n + t[b:])
print("VARIABLES EXACTAS OK")
