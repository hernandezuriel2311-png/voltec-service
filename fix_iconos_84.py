c = open("app_flet.py").read()
a = c.index("    encabezado =")
b = c.index("    nav = ft.Row([")
nuevo = '''    encabezado = ft.Row([
        ft.Container(width=84),
        ft.Text("VOLTEC SERVICE", size=18, weight=ft.FontWeight.W_900, color="#DC2626", text_align=ft.TextAlign.CENTER, expand=True),
        ft.Row([
            ft.IconButton(icon=ft.Icons.HISTORY, icon_size=22, padding=0, tooltip="Historial", on_click=ver_hist, icon_color="#94A3B8"),
            ft.IconButton(icon=ft.Icons.SETTINGS, icon_size=22, padding=0, tooltip="Ajustes", on_click=ver_ajustes, icon_color="#94A3B8"),
        ], spacing=0, width=84, alignment=ft.MainAxisAlignment.END),
    ], vertical_alignment=ft.CrossAxisAlignment.CENTER, spacing=0)
'''
open("app_flet.py", "w").write(c[:a] + nuevo + c[b:])
print("ICONOS 84PX ACTIVOS OK")
