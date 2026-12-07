c = open("app_flet.py").read()

a = c.index("    encabezado =")
b = c.index("ft.run(main,")

nuevo = '''    v_inicio = ft.Container(
        padding=ft.Padding(0, 40, 0, 20),
        alignment=ft.Alignment(0, 0),
        content=ft.Column([
            ft.Image(src="/logo_vs.png", width=180, height=180, fit="contain"),
            ft.Text("VOLTEC SERVICE", size=26, weight=ft.FontWeight.W_900, color="#DC2626", text_align=ft.TextAlign.CENTER),
            ft.Text("INGENIERÍA Y CÁLCULOS ELÉCTRICOS", size=12, weight=ft.FontWeight.BOLD, color="#94A3B8", text_align=ft.TextAlign.CENTER),
            ft.Container(height=16),
            ft.Button("NUEVO CÁLCULO ELÉCTRICO", on_click=lambda _e: cambiar_tab(1), width=260),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=8),
    )

    vista_actual = ft.Container(content=v_inicio)
    vistas = [v_inicio, v_datos, v_rep, v_hist, v_ajustes]

    def cambiar_tab(idx):
        if idx == 3: refrescar_hist()
        vista_actual.content = vistas[idx]
        tabs.selected_index = idx
        page.update()

    def ver_datos(_e=None): cambiar_tab(1)
    def ver_rep(_e=None): cambiar_tab(2)
    def ver_hist(_e=None): cambiar_tab(3)
    def ver_ajustes(_e=None): cambiar_tab(4)

    tabs = ft.Tabs(
        selected_index=0,
        on_change=lambda e: cambiar_tab(e.control.selected_index),
        tabs=[
            ft.Tab(text="Inicio", icon=ft.Icons.HOME),
            ft.Tab(text="Datos", icon=ft.Icons.EDIT_NOTE),
            ft.Tab(text="Reporte", icon=ft.Icons.DESCRIPTION),
            ft.Tab(text="Historial", icon=ft.Icons.HISTORY),
            ft.Tab(text="Ajustes", icon=ft.Icons.SETTINGS),
        ],
    )

    actualizar_contraste(bool(cfg.get("modo_oscuro", False)))
    page.add(tabs, vista_actual)

'''

open("app_flet.py", "w").write(c[:a] + nuevo + c[b:])
print("PANTALLA PRINCIPAL CON LOGO Y PESTANAS OK")
