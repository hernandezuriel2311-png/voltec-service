c = open("app_flet.py").read()
a = c.index("    encabezado =")
b = c.index("    nav = ft.Row([")
nuevo = '''    encabezado = ft.Row([
        ft.Container(width=68),
        ft.Text("VOLTEC SERVICE", size=19, weight=ft.FontWeight.W_900, color="#DC2626", text_align=ft.TextAlign.CENTER, expand=True),
        ft.Row([
            ft.IconButton(icon=ft.Icons.HISTORY, icon_size=20, padding=4, tooltip="Historial", on_click=ver_hist, icon_color="#94A3B8"),
            ft.IconButton(icon=ft.Icons.SETTINGS, icon_size=20, padding=4, tooltip="Ajustes", on_click=ver_ajustes, icon_color="#94A3B8"),
        ], spacing=0, width=68, alignment=ft.MainAxisAlignment.END),
    ], vertical_alignment=ft.CrossAxisAlignment.CENTER, spacing=2)
'''
open("app_flet.py", "w").write(c[:a] + nuevo + c[b:])
print("TITULO CENTRADO SIN TOCAR ICONOS OK")
