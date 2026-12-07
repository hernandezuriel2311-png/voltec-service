c = open("app_flet.py").read()

c = c.replace("page.padding = 12", "page.padding = 0")

a = c.index("    def render_menu():")
b = c.index("    barra_sup = ft.Row([")

nuevo = '''    def render_menu():
        osc = bool(sw_oscuro.value)
        panel_drawer.bgcolor = "#1E293B" if osc else "#FFFFFF"
        txt_col = "#FFFFFF" if osc else "#0F172A"
        act_bg = "#334155" if osc else "#E2E8F0"
        ico_col = "#F87171" if osc else "#DC2626"
        ico_inact = "#94A3B8" if osc else "#475569"
        menu_col.controls = []
        for idx, ic, lbl in items_def:
            activo = (sel_menu[0] == idx)
            menu_col.controls.append(
                ft.Container(
                    bgcolor=act_bg if activo else "transparent",
                    padding=ft.Padding(16, 12, 16, 12),
                    border_radius=8,
                    margin=ft.Margin(10, 2, 10, 2),
                    on_click=lambda _e, i=idx: elegir_opcion(i),
                    content=ft.Row([
                        ft.Icon(ic, color=ico_col if activo else ico_inact, size=22),
                        ft.Text(lbl, size=15, weight=ft.FontWeight.BOLD if activo else ft.FontWeight.W_500, color=txt_col),
                    ], spacing=16),
                )
            )
            if idx == 4:
                menu_col.controls.append(ft.Divider(height=12, color="#334155" if osc else "#E2E8F0"))

    render_menu()

    overlay_drawer = ft.GestureDetector(
        visible=False,
        on_tap=cerrar_drawer,
        content=ft.Container(bgcolor="#80000000", expand=True),
    )

    panel_drawer = ft.Container(
        width=280,
        left=-290,
        top=0,
        bottom=0,
        bgcolor="#1E293B" if cfg.get("modo_oscuro") else "#FFFFFF",
        animate_position=200,
        content=ft.Column([
            ft.Container(
                width=280,
                bgcolor="#991B1B",
                padding=ft.Padding(20, 42, 20, 22),
                content=ft.Column([
                    ft.Image(src="/logo_vs.png", width=68, height=68, fit="contain"),
                    ft.Text("Voltec Service", size=20, weight=ft.FontWeight.BOLD, color="#FFFFFF"),
                    ft.Text("Al servicio de nuestra comunidad", size=12, color="#FECACA"),
                ], spacing=6),
            ),
            ft.Container(height=6),
            menu_col,
        ], spacing=0, scroll=ft.ScrollMode.AUTO),
    )

'''

c = c[:a] + nuevo + c[b:]
c = c.replace(
    "    cuerpo_scroll = ft.Column([barra_sup, vista_actual], scroll=ft.ScrollMode.AUTO, expand=True)",
    "    cuerpo_scroll = ft.Container(padding=12, expand=True, content=ft.Column([barra_sup, vista_actual], scroll=ft.ScrollMode.AUTO, expand=True))"
)

open("app_flet.py", "w").write(c)
print("DRAWER PULIDO (MARGENES, ROJO VOLTEC Y MODO OSCURO/DIA) OK")
