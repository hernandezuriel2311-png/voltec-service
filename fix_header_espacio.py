c = open("app_flet.py").read()
a = c.index("    encabezado =")
b = c.index("    nav = ft.Row([")
nuevo = '''    encabezado = ft.Row([
        ft.Text("VOLTEC SERVICE", size=20, weight=ft.FontWeight.W_900, color="#DC2626", expand=True),
        ft.IconButton(icon=ft.Icons.HISTORY, tooltip="Historial", on_click=ver_hist, icon_color="#94A3B8"),
        ft.IconButton(icon=ft.Icons.SETTINGS, tooltip="Ajustes", on_click=ver_ajustes, icon_color="#94A3B8"),
    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN, vertical_alignment=ft.CrossAxisAlignment.CENTER, spacing=0)
'''
open("app_flet.py", "w").write(c[:a] + nuevo + c[b:])
print("ENCABEZADO CORREGIDO OK")
