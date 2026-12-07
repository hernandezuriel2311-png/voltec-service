c = open("app_flet.py").read()

a = c.index("    def cambiar_tab(idx):")
b = c.index("    actualizar_contraste(")

nuevo = '''    def cambiar_tab(idx):
        if idx == 3: refrescar_hist()
        vista_actual.content = vistas[idx]
        page.navigation_bar.selected_index = idx
        page.update()

    def ver_datos(_e=None): cambiar_tab(1)
    def ver_rep(_e=None): cambiar_tab(2)
    def ver_hist(_e=None): cambiar_tab(3)
    def ver_ajustes(_e=None): cambiar_tab(4)

    page.navigation_bar = ft.NavigationBar(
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

'''

c = c[:a] + nuevo + c[b:]
c = c.replace("page.add(tabs, vista_actual)", "page.add(vista_actual)")
open("app_flet.py", "w").write(c)
print("PORTADA CON LOGO Y BARRA DE NAVEGACION OK")
