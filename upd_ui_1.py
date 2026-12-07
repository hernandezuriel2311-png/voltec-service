with open("app_flet.py", "r") as f:
    c = f.read()

c = c.replace(
    'from pdf_reporte import exportar_reporte_pdf',
    'from pdf_reporte import exportar_reporte_pdf\nfrom historial import cargar_historial, guardar_en_historial, borrar_de_historial'
)
c = c.replace(
    'txt_precio_toma = campo("Precio x bajada toma 120V ($)", ft.KeyboardType.NUMBER, "18")',
    '''txt_precio_toma = campo("Precio x bajada toma 120V ($)", ft.KeyboardType.NUMBER, "18")
    txt_precio_dv = campo("Precio punto doble vía ($)", ft.KeyboardType.NUMBER, "25")
    txt_precio_t220 = campo("Precio toma 220V ($)", ft.KeyboardType.NUMBER, "25")
    txt_precio_bomba = campo("Precio instalación bomba ($)", ft.KeyboardType.NUMBER, "30")
    txt_precio_aire = campo("Precio instalación aire A/C ($)", ft.KeyboardType.NUMBER, "30")'''
)
c = c.replace(
    '"precio_lum": txt_precio_lum.value, "precio_toma": txt_precio_toma.value,',
    '"precio_lum": txt_precio_lum.value, "precio_toma": txt_precio_toma.value, "precio_dv": txt_precio_dv.value, "precio_t220": txt_precio_t220.value, "precio_bomba": txt_precio_bomba.value, "precio_aire": txt_precio_aire.value,'
)
with open("app_flet.py", "w") as f:
    f.write(c)
print("UI-1 OK")
