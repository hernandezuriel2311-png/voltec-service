c = open("main.py").read()

bloque_ct = '''    # Calculo de caja termica (centro de carga) y accesorios completos
    espacios_ocup = 2 + len(i1) + (len(i2) * 2)
    tam_comercial = next((t for t in (4, 6, 8, 12, 16, 20, 24, 30, 42) if t >= espacios_ocup + 2), 42)
    amp_caja = 125 if brk_p <= 100 else 200
    cant_conectores = len(i1) + len(i2) + 2
    txt_tierra = " + 1 Varilla Copperweld 5/8 + conector" if lleva_tierra else ""
'''

viejo = '''    mat_lns = [
        f"Cajas octogonales: {lum} | Cajas 2x4: {tomas_120+tomas_220+doble_via+p_doble+p_mix} | Cajas de registro: {c_reg}",'''

nuevo = bloque_ct + '''    mat_lns = [
        f"Caja térmica (tablero): {tam_comercial} espacios / {amp_caja} A ({espacios_ocup} ocupados)",
        f"Accesorios caja: Barra neutro/tierra, {cant_conectores} conectores, 2 cintas aislantes, tirrap y etiquetas{txt_tierra}",
        f"Cajas octogonales: {lum} | Cajas 2x4: {tomas_120+tomas_220+doble_via+p_doble+p_mix} | Cajas de registro: {c_reg}",'''

c = c.replace(viejo, nuevo)
open("main.py", "w").write(c)
print("CAJA TERMICA + ACCESORIOS OK")
