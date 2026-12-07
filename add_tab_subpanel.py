c = open("app_flet.py").read()

c = "from subpanel import calcular_subpanel, TABLA_AWG\n" + c

bloque_vista = '''    sp_dist = campo("Distancia al subpanel (metros)", ft.KeyboardType.NUMBER, "25")
    sp_carga = campo("Carga total del subpanel", ft.KeyboardType.NUMBER, "4500")
    sp_unidad = ft.RadioGroup(value="W", content=ft.Row([
        ft.Radio(value="W", label="Watts (W)"),
        ft.Radio(value="A", label="Amperios (A)"),
    ], spacing=16, alignment=ft.MainAxisAlignment.CENTER))
    sp_volt = ft.RadioGroup(value="240", content=ft.Row([
        ft.Radio(value="120", label="120 V"),
        ft.Radio(value="240", label="240 V"),
    ], spacing=16, alignment=ft.MainAxisAlignment.CENTER))
    sp_cal = ft.Dropdown(
        label="Calibre de cable AWG",
        value="AUTO",
        options=[ft.dropdown.Option("AUTO", "Automático (Recomendado <= 3%)")] + [ft.dropdown.Option(x[0], f"{x[0]} (Máx {x[1]} A)") for x in TABLA_AWG],
        border_radius=8,
    )
    sp_res_col = ft.Column(spacing=6)

    def calc_sp_click(_e=None):
        ok, lns = calcular_subpanel(sp_dist.value, sp_carga.value, sp_unidad.value, sp_volt.value, sp_cal.value)
        if not ok:
            aviso("Dato requerido", lns[0]); return
        sp_res_col.controls = [
            ft.Card(content=ft.Container(padding=12, content=ft.Column([
                ft.Text("RESULTADO SUBPANEL Y CAÍDA DE TENSIÓN", weight=ft.FontWeight.BOLD, size=14, color="#1E3A8A"),
                *[ft.Text(x, size=13, color="#0F172A") for x in lns]
            ], spacing=5)))
        ]
        page.update()

    v_subpanel = ft.Column([
        ft.Row([ft.Text("SUBPANEL Y CAÍDA DE TENSIÓN", weight=ft.FontWeight.BOLD, size=16)], alignment=ft.MainAxisAlignment.CENTER),
        sp_dist,
        sp_carga,
        sp_unidad,
        sp_volt,
        sp_cal,
        ft.Button("Calcular Subpanel y Caída", on_click=calc_sp_click, expand=True),
        sp_res_col,
    ], spacing=10, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)

'''

c = c.replace("    v_inicio = ft.Container(", bloque_vista + "    v_inicio = ft.Container(")
c = c.replace("vistas = [v_inicio, v_datos, v_rep, v_hist, v_ajustes]", "vistas = [v_inicio, v_datos, v_rep, v_subpanel, v_hist, v_ajustes]")
c = c.replace("if idx == 3: refrescar_hist()", "if idx == 4: refrescar_hist()")
c = c.replace("def ver_hist(_e=None): cambiar_tab(3)", "def ver_hist(_e=None): cambiar_tab(4)")
c = c.replace("def ver_ajustes(_e=None): cambiar_tab(4)", "def ver_ajustes(_e=None): cambiar_tab(5)")
c = c.replace("for v in (v_datos, v_rep, v_hist, v_ajustes): rec(v)", "for v in (v_datos, v_rep, v_subpanel, v_hist, v_ajustes): rec(v)")
c = c.replace(
    'ft.NavigationBarDestination(icon=ft.Icons.DESCRIPTION, label="Reporte"),',
    'ft.NavigationBarDestination(icon=ft.Icons.DESCRIPTION, label="Reporte"),\n            ft.NavigationBarDestination(icon=ft.Icons.ELECTRICAL_SERVICES, label="Subpanel"),'
)

open("app_flet.py", "w").write(c)
print("PESTANA SUBPANEL INSTALADA OK")
