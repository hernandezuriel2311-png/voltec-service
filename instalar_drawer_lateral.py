c = open("app_flet.py").read()

a = c.index("    def cambiar_tab(idx):")
b = c.index("ft.run(main,")

nuevo = '''    v_acerca = ft.Container(
        padding=24,
        alignment=ft.Alignment(0, 0),
        content=ft.Column([
            ft.Image(src="/logo_vs.png", width=110, height=110, fit="contain"),
            ft.Text("VOLTEC SERVICE v1.0", size=20, weight=ft.FontWeight.W_900, color="#DC2626"),
            ft.Text("Ingeniería y Cálculos Eléctricos Residenciales y Comerciales\\nNormativa NEC / SIGET El Salvador", text_align=ft.TextAlign.CENTER, size=13),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=10)
    )

    vistas = [v_inicio, v_datos, v_rep, v_subpanel, v_hist, v_ajustes, v_acerca]

    def cambiar_tab(idx):
        if idx == 4: refrescar_hist()
        vista_actual.content = vistas[idx]
        drawer.selected_index = idx
        drawer.open = False
        page.update()

    def ver_datos(_e=None): cambiar_tab(1)
    def ver_rep(_e=None): cambiar_tab(2)
    def ver_hist(_e=None): cambiar_tab(4)
    def ver_ajustes(_e=None): cambiar_tab(5)

    drawer = ft.NavigationDrawer(
        selected_index=0,
        on_change=lambda e: cambiar_tab(e.control.selected_index),
        controls=[
            ft.Container(
                bgcolor="#1E3A8A",
                padding=ft.Padding(20, 36, 20, 20),
                content=ft.Column([
                    ft.Image(src="/logo_vs.png", width=64, height=64, fit="contain"),
                    ft.Text("Voltec Service", size=20, weight=ft.FontWeight.BOLD, color="#FFFFFF"),
                    ft.Text("Al servicio de nuestra comunidad", size=12, color="#CBD5E1"),
                ], spacing=6),
            ),
            ft.NavigationDrawerDestination(icon=ft.Icons.HOME_OUTLINED, selected_icon=ft.Icons.HOME, label="Inicio"),
            ft.NavigationDrawerDestination(icon=ft.Icons.EDIT_NOTE, label="Datos del Proyecto"),
            ft.NavigationDrawerDestination(icon=ft.Icons.DESCRIPTION_OUTLINED, selected_icon=ft.Icons.DESCRIPTION, label="Reporte y PDF"),
            ft.NavigationDrawerDestination(icon=ft.Icons.ELECTRICAL_SERVICES, label="Acometida y Tierra"),
            ft.NavigationDrawerDestination(icon=ft.Icons.HISTORY, label="Historial"),
            ft.Divider(thickness=1),
            ft.NavigationDrawerDestination(icon=ft.Icons.SETTINGS_OUTLINED, selected_icon=ft.Icons.SETTINGS, label="Ajustes"),
            ft.NavigationDrawerDestination(icon=ft.Icons.INFO_OUTLINE, label="Acerca de"),
        ],
    )
    page.drawer = drawer

    def abrir_drawer(_e=None):
        drawer.open = True
        page.update()

    barra_sup = ft.Row([
        ft.IconButton(icon=ft.Icons.MENU, icon_size=28, icon_color="#DC2626", tooltip="Menú", on_click=abrir_drawer),
    ], alignment=ft.MainAxisAlignment.START)

    actualizar_contraste(bool(cfg.get("modo_oscuro", False)))
    page.add(barra_sup, vista_actual)

'''

open("app_flet.py", "w").write(c[:a] + nuevo + c[b:])
print("MENU LATERAL DESPLEGABLE (DRAWER) INSTALADO OK")
