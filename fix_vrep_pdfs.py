c = open("app_flet.py").read()

bloque = '''        ft.Divider(height=16),
        ft.Text("ARCHIVOS PDF GUARDADOS EN DESCARGAS", weight=ft.FontWeight.BOLD, size=14),
        pdfs_guardados_col,
'''
c = c.replace(bloque, "")
c = c.replace("        contenedor_reporte,\n    ])", "        contenedor_reporte,\n" + bloque + "    ])")
c = c.replace("        contenedor_reporte\n    ])", "        contenedor_reporte,\n" + bloque + "    ])")

open("app_flet.py", "w").write(c)
print("BLOQUE PDFS EN V_REP OK")
