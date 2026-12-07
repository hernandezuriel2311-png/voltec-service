c = open("app_flet.py").read()

a = c.index("    drawer = ft.NavigationDrawer(")
b = c.index("ft.run(main,")

nuevo = '''    sel_menu = [0]
    items_def = [
        (0, ft.Icons.HOME, "Inicio"),
        (1, ft.Icons.EDIT_NOTE, "Datos del Proyecto"),
        (2, ft.Icons.DESCRIPTION, "Reporte y PDF"),
        (3, ft.Icons.ELECTRICAL_SERVICES, "Acometida y Tierra"),
        (4, ft.Icons.HISTORY, "Historial"),
        (5, ft.Icons.SETTINGS, "Ajustes"),
        (6, ft.Icons.INFO_OUTLINE, "Acerca de"),
    ]
    menu_col = ft.Column(spacing=2)

    def cerrar_drawer(_e=None):
        overlay_drawer.visible = False
        panel_drawer.left = -290
        page.update()

    def abrir_drawer(_e=None):
        render_menu()
        overlay_drawer.visible = True
        panel_drawer.left = 0
        page.update()

    def elegir_opcion(idx):
        sel_menu[0] = idx
        if idx == 4: refrescar_hist()
        vista_actual.content = vistas[idx]
        cerrar_drawer()

    def ver_datos(_e=None): elegir_opcion(1)
    def ver_rep(_e=None): elegir_opcion(2)
    def ver_hist(_e=None): elegir_opcion(4)
    def ver_ajustes(_e=None): elegir_opcion(5)

    def render_menu():
        menu_col.controls = []
        for idx, ic, lbl in items_def:
            activo = (sel_menu[0] == idx)
            menu_col.controls.append(
                ft.Container(
                    bgcolor="#E2E8F0" if activo else "transparent",
                    padding=ft.Padding(16, 12, 16, 12),
                    border_radius=8,
                    margin=ft.Margin(8, 2, 8, 2),
                    on_click=lambda _e, i=idx: elegir_opcion(i),
                    content=ft.Row([
                        ft.Icon(ic, color="#1E3A8A" if activo else "#475569", size=22),
                        ft.Text(lbl, size=15, weight=ft.FontWeight.BOLD if activo else ft.FontWeight.W_500, color="#0F172A"),
                    ], spacing=16),
                )
            )
            if idx == 4:
                menu_col.controls.append(ft.Divider(height=12))

    render_menu()

    overlay_drawer = ft.GestureDetector(
        visible=False,
        on_tap=cerrar_drawer,
        content=ft.Container(bgcolor="#80000000", expand=True),
    )

    panel_drawer = ft.Container(
        width=275,
        left=-290,
        top=0,
        bottom=0,
        bgcolor="#FFFFFF",
        animate_position=200,
        content=ft.Column([
            ft.Container(
                bgcolor="#1E3A8A",
                padding=ft.Padding(20, 36, 20, 20),
                content=ft.Column([
                    ft.Image(src="/logo_vs.png", width=64, height=64, fit="contain"),
                    ft.Text("Voltec Service", size=20, weight=ft.FontWeight.BOLD, color="#FFFFFF"),
                    ft.Text("Al servicio de nuestra comunidad", size=12, color="#CBD5E1"),
                ], spacing=6),
            ),
            menu_col,
        ], spacing=6, scroll=ft.ScrollMode.AUTO),
    )

    barra_sup = ft.Row([
        ft.IconButton(icon=ft.Icons.MENU, icon_size=28, icon_color="#DC2626", tooltip="Menú", on_click=abrir_drawer),
    ], alignment=ft.MainAxisAlignment.START)

    actualizar_contraste(bool(cfg.get("modo_oscuro", False)))
    page.scroll = None
    cuerpo_scroll = ft.Column([barra_sup, vista_actual], scroll=ft.ScrollMode.AUTO, expand=True)
    page.add(ft.Stack([cuerpo_scroll, overlay_drawer, panel_drawer], expand=True))

'''

open("app_flet.py", "w").write(c[:a] + nuevo + c[b:])
print("MENU LATERAL PROPIO CON STACK INSTALADO OK")
