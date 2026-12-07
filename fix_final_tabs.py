c = open("app_flet.py").read()
a = c.index("    page.navigation_bar =")
b = c.index("ft.run(main,")
limpio = '''    page.navigation_bar = ft.NavigationBar(
        selected_index=0,
        on_change=lambda e: cambiar_tab(e.control.selected_index),
        destinations=[
            ft.NavigationBarDestination(icon=ft.Icons.HOME, label="Inicio"),
            ft.NavigationBarDestination(icon=ft.Icons.EDIT_NOTE, label="Datos"),
            ft.NavigationBarDestination(icon=ft.Icons.DESCRIPTION, label="Reporte"),
            ft.NavigationBarDestination(icon=ft.Icons.HISTORY, label="Historial"),
            ft.NavigationBarDestination(icon=ft.Icons.SETTINGS, label="Ajustes"),
        ],
    )
    actualizar_contraste(bool(cfg.get("modo_oscuro", False)))
    page.add(vista_actual)

'''
open("app_flet.py", "w").write(c[:a] + limpio + c[b:])
print("LIMPIEZA FINAL OK")
