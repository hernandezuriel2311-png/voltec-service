c = open("app_flet.py").read()

c = c.replace(
    "from subpanel import calcular_subpanel, TABLA_AWG",
    "from subpanel import calcular_subpanel, TABLA_AWG, calcular_puesta_tierra"
)

ui_tierra = '''    pt_amp = campo("Breaker principal (Amperios)", ft.KeyboardType.NUMBER, "100", "100")
    pt_suelo = ft.RadioGroup(value="Normal", content=ft.Column([
        ft.Row([ft.Radio(value="Humedo", label="Húmeda"), ft.Radio(value="Normal", label="Normal / Arcilla")], spacing=12, alignment=ft.MainAxisAlignment.CENTER),
        ft.Row([ft.Radio(value="Seco", label="Seca"), ft.Radio(value="Arenoso", label="Arenoso / Piedra")], spacing=12, alignment=ft.MainAxisAlignment.CENTER),
    ], spacing=4))
    pt_meta = ft.RadioGroup(value="25", content=ft.Row([
        ft.Radio(value="25", label="Residencial (<= 25 Ω)"),
        ft.Radio(value="5", label="Comercial / Sensible (<= 5 Ω)"),
    ], spacing=12, alignment=ft.MainAxisAlignment.CENTER))
    pt_res_col = ft.Column(spacing=6)

    def calc_pt_click(_e=None):
        lns = calcular_puesta_tierra(pt_amp.value, pt_suelo.value, pt_meta.value)
        pt_res_col.controls = [
            ft.Card(content=ft.Container(padding=12, content=ft.Column([
                ft.Text("RESULTADO SISTEMA PUESTA A TIERRA", weight=ft.FontWeight.BOLD, size=14, color="#1E3A8A"),
                *[ft.Text(x, size=13, color="#0F172A") for x in lns]
            ], spacing=5)))
        ]
        page.update()

'''

c = c.replace("    v_subpanel = ft.Column([", ui_tierra + "    v_subpanel = ft.Column([")

c = c.replace(
    "        sp_res_col,\n    ], spacing=10, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)",
    '''        sp_res_col,
        ft.Divider(height=20),
        ft.Row([ft.Text("CÁLCULO DE PUESTA A TIERRA", weight=ft.FontWeight.BOLD, size=16)], alignment=ft.MainAxisAlignment.CENTER),
        pt_amp,
        ft.Row([ft.Text("Tipo de terreno", weight=ft.FontWeight.BOLD)], alignment=ft.MainAxisAlignment.CENTER),
        pt_suelo,
        ft.Row([ft.Text("Resistencia objetivo", weight=ft.FontWeight.BOLD)], alignment=ft.MainAxisAlignment.CENTER),
        pt_meta,
        ft.Button("Calcular Puesta a Tierra", on_click=calc_pt_click, expand=True),
        pt_res_col,
    ], spacing=10, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)'''
)

open("app_flet.py", "w").write(c)
print("UI PUESTA A TIERRA AGREGADA OK")
