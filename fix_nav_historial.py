with open("app_flet.py", "r") as f:
    c = f.read()

c = c.replace(
    'page.theme_mode = ft.ThemeMode.DARK if osc else ft.ThemeMode.LIGHT',
    'page.theme_mode = ft.ThemeMode.DARK if osc else ft.ThemeMode.LIGHT\n        page.theme = ft.Theme(color_scheme_seed="#1E3A8A", brightness=ft.Brightness.DARK if osc else ft.Brightness.LIGHT)'
)
c = c.replace(
    'page.theme = ft.Theme(color_scheme_seed="#1E3A8A")',
    'page.theme = ft.Theme(color_scheme_seed="#1E3A8A", brightness=ft.Brightness.DARK if cfg.get("modo_oscuro") else ft.Brightness.LIGHT)'
)

inicio = c.index("    encabezado = ft.Row([")
nuevo = '''    encabezado = ft.Row([
        ft.Text("VOLTEC SERVICE", size=20, weight=ft.FontWeight.BOLD, color="#DC2626", expand=True),
        ft.IconButton(icon=ft.Icons.HISTORY, tooltip="Historial", on_click=ver_hist),
        ft.IconButton(icon=ft.Icons.SETTINGS, tooltip="Ajustes", on_click=ver_ajustes),
    ])
    nav = ft.Row([
        ft.Button("1. INGRESAR DATOS", on_click=ver_datos, expand=True),
        ft.Button("2. VER REPORTE", on_click=ver_rep, expand=True),
    ])
    page.add(encabezado, nav, vista_actual)

ft.run(main, assets_dir="assets", view=ft.AppView.WEB_BROWSER, port=8552)
'''

with open("app_flet.py", "w") as f:
    f.write(c[:inicio] + nuevo)
print("HISTORIAL ARRIBA + TEXTO MODO OSCURO OK")
