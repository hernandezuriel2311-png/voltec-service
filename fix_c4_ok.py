t = open("main.py").read()
old = '    c4 = mo_lns + [f"TOTAL MANO DE OBRA ESTIMADO: ${tot_mo:,.2f}"]'
new = '''    c4 = [
        f"Luminarias ({lum} x ${p_lum:,.2f}): ${lum*p_lum:,.2f} | Tomas 120V ({tomas_120} x ${p_toma:,.2f}): ${tomas_120*p_toma:,.2f}",
        f"Doble vía ({doble_via} x ${p_dv:,.2f}): ${doble_via*p_dv:,.2f} | Tomas 220V ({tomas_220} x ${p_t220:,.2f}): ${tomas_220*p_t220:,.2f}",
        f"Bombas ({cant_b} x ${p_bomba:,.2f}): ${cant_b*p_bomba:,.2f} | Aires A/C ({cant_a} x ${p_aire:,.2f}): ${cant_a*p_aire:,.2f} | Placas ({p_doble+p_mix} x $5.00): ${(p_doble+p_mix)*5.0:,.2f}",
        f"TOTAL MANO DE OBRA ESTIMADO: ${tot_mo:,.2f}",
    ]'''
open("main.py", "w").write(t.replace(old, new))
print("C4 PRESUPUESTO LISTO OK")
