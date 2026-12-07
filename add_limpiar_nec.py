c = open("app_flet.py").read()

c = c.replace(
    '        cond_res_col.controls = [ft.Card(content=ft.Container(padding=12, content=ft.Column([',
    '        cond_res_col.controls = []\n        page.update()\n        cond_res_col.controls = [ft.Card(content=ft.Container(padding=12, content=ft.Column(['
)
c = c.replace(
    '        bal_res_col.controls = [ft.Card(content=ft.Container(padding=12, content=ft.Column([',
    '        bal_res_col.controls = []\n        page.update()\n        bal_res_col.controls = [ft.Card(content=ft.Container(padding=12, content=ft.Column(['
)

limp_funcs = '''    def limp_cond_click(_e=None):
        for k in (c_14, c_12, c_10, c_8, c_6, c_4): k.value = ""
        cond_res_col.controls = []; page.update()

    def limp_bal_click(_e=None):
        bal_txt.value = ""; bal_res_col.controls = []; page.update()

    v_nec = ft.Column(['''

c = c.replace("    v_nec = ft.Column([", limp_funcs)
c = c.replace(
    '        ft.Button("Calcular Diámetro de Tubería", on_click=calc_cond_click, expand=True),',
    '        ft.Row([ft.Button("Calcular Tubería", on_click=calc_cond_click, expand=2), ft.Button("Limpiar", on_click=limp_cond_click, expand=1)], spacing=8),'
)
c = c.replace(
    '        ft.Button("Balancear Circuitos L1 y L2", on_click=calc_bal_click, expand=True),',
    '        ft.Row([ft.Button("Balancear L1 y L2", on_click=calc_bal_click, expand=2), ft.Button("Limpiar", on_click=limp_bal_click, expand=1)], spacing=8),'
)

open("app_flet.py", "w").write(c)
print("BOTONES LIMPIAR Y ACTUALIZACION INSTANTANEA OK")
