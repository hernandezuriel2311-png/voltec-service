c = open("app_flet.py").read()

c = c.replace(
    'calcular_subpanel(sp_dist.value, sp_carga.value, sp_unidad.value, sp_volt.value, sp_cal.value)',
    'calcular_subpanel(sp_dist.value, sp_carga.value, sp_unidad.value, sp_volt.value, "AUTO")'
)
c = c.replace('        sp_cal,\n', '')

open("app_flet.py", "w").write(c)
print("SUBPANEL AUTOMATICO POR CARGA Y DISTANCIA OK")
