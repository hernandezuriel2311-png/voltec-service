c = open("app_flet.py").read()

bloque = '''        ft.Divider(height=16),
        ft.Text("ARCHIVOS PDF GUARDADOS EN DESCARGAS", weight=ft.FontWeight.BOLD, size=14),
        pdfs_guardados_col,
'''
c = c.replace(bloque, "")

a = c.index("    v_rep = ft.Column(")
b = c.index("    ], spacing=10, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)", a)
c = c[:b] + bloque + c[b:]

open("app_flet.py", "w").write(c)
print("ORDEN PDFS_GUARDADOS_COL CORREGIDO OK")
