t = open("main.py").read()
b = t.index("    cuadros = [")
n = '''    c1 = [f"Obra: {'Servicio Nuevo' if obra == 'nueva' else 'Remodelación'} | Sistema: {int(voltaje)} V", f"Carga nominal: {w_tot:,.0f} W | Carga diseño (x1.25): {w_tot*1.25:,.0f} W ({amp_tot*1.25:.2f} A)", f"Acometida ({acometida:.1f} m): {cal_ac} (Caída: {caida:.2f}%)"]
    c2 = brks
    c3 = [f"Caja térmica: {tc} espacios / {125 if brk_p<=100 else 200} A ({esp} ocup.) + barra neutro/tierra, {len(i1)+len(i2)+2} conectores, cinta y tirrap", f"Cajas octogonales: {lum} | Cajas 2x4: {tomas_120+tomas_220+doble_via+p_doble+p_mix} | Cajas de registro: {c_reg}", f"Cable estimado: {m_cable:.1f} m | Tecnoducto: {m_tecno:.1f} m"]
    c4 = mo_lns + [f"TOTAL MANO DE OBRA ESTIMADO: ${tot_mo:,.2f}"]
'''
open("main.py", "w").write(t[:b] + n + t[b:])
print("C1-C4 RESTAURADOS OK")
