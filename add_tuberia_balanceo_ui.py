c = open("app_flet.py").read()

c = "from herramientas_nec import calcular_conduit, calcular_balanceo_fases\n" + c

ui_nec = '''    c_14 = campo("Cables #14 AWG", ft.KeyboardType.NUMBER, "0")
    c_12 = campo("Cables #12 AWG", ft.KeyboardType.NUMBER, "4")
    c_10 = campo("Cables #10 AWG", ft.KeyboardType.NUMBER, "2")
    c_8 = campo("Cables #8 AWG", ft.KeyboardType.NUMBER, "0")
    c_6 = campo("Cables #6 AWG", ft.KeyboardType.NUMBER, "0")
    c_4 = campo("Cables #4 AWG", ft.KeyboardType.NUMBER, "0")
    cond_res_col = ft.Column(spacing=6)

    def calc_cond_click(_e=None):
        ok, lns = calcular_conduit({"#14 AWG": c_14.value, "#12 AWG": c_12.value, "#10 AWG": c_10.value, "#8 AWG": c_8.value, "#6 AWG": c_6.value, "#4 AWG": c_4.value})
        if not ok:
            aviso("Dato requerido", lns[0]); return
        cond_res_col.controls = [ft.Card(content=ft.Container(padding=12, content=ft.Column([
            ft.Text("RESULTADO TUBERÍA CONDUIT (NEC 40%)", weight=ft.FontWeight.BOLD, size=14, color="#1E3A8A"),
            *[ft.Text(x, size=13, color="#0F172A") for x in lns]
        ], spacing=4)))]
        page.update()

    bal_txt = campo("Amperios por circuito 120V (separados por coma)", ft.KeyboardType.TEXT, "12, 15, 8, 10, 6")
    bal_res_col = ft.Column(spacing=6)

    def calc_bal_click(_e=None):
        ok, lns = calcular_balanceo_fases(bal_txt.value)
        if not ok:
            aviso("Dato requerido", lns[0]); return
        bal_res_col.controls = [ft.Card(content=ft.Container(padding=12, content=ft.Column([
            ft.Text("RESULTADO BALANCEO DE FASES (L1 / L2)", weight=ft.FontWeight.BOLD, size=14, color="#1E3A8A"),
            *[ft.Text(x, size=13, color="#0F172A") for x in lns]
        ], spacing=4)))]
        page.update()

    v_nec = ft.Column([
        ft.Row([ft.Text("TUBERÍA CONDUIT (LLENADO 40%)", weight=ft.FontWeight.BOLD, size=16)], alignment=ft.MainAxisAlignment.CENTER),
        ft.Row([c_14, c_12], spacing=8),
        ft.Row([c_10, c_8], spacing=8),
        ft.Row([c_6, c_4], spacing=8),
        ft.Button("Calcular Diámetro de Tubería", on_click=calc_cond_click, expand=True),
        cond_res_col,
        ft.Divider(height=20),
        ft.Row([ft.Text("BALANCEO DE FASES 120/240 V", weight=ft.FontWeight.BOLD, size=16)], alignment=ft.MainAxisAlignment.CENTER),
        bal_txt,
        ft.Button("Balancear Circuitos L1 y L2", on_click=calc_bal_click, expand=True),
        bal_res_col,
    ], spacing=10, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)

'''

c = c.replace("    v_acerca = ft.Container(", ui_nec + "    v_acerca = ft.Container(")
c = c.replace(
    "    vistas = [v_inicio, v_datos, v_rep_completo, v_subpanel, v_hist, v_ajustes, v_acerca]",
    "    vistas = [v_inicio, v_datos, v_rep_completo, v_subpanel, v_nec, v_hist, v_ajustes, v_acerca]"
)
c = c.replace(
    '(3, ft.Icons.ELECTRICAL_SERVICES, "Acometida y Tierra"),\n        (4, ft.Icons.HISTORY, "Historial"),\n        (5, ft.Icons.SETTINGS, "Ajustes"),\n        (6, ft.Icons.INFO_OUTLINE, "Acerca de"),',
    '(3, ft.Icons.ELECTRICAL_SERVICES, "Acometida y Tierra"),\n        (4, ft.Icons.TUNE, "Tubería y Balanceo"),\n        (5, ft.Icons.HISTORY, "Historial"),\n        (6, ft.Icons.SETTINGS, "Ajustes"),\n        (7, ft.Icons.INFO_OUTLINE, "Acerca de"),'
)
c = c.replace("if idx == 4: refrescar_hist()", "if idx == 5: refrescar_hist()")
c = c.replace("def ver_hist(_e=None): elegir_opcion(4)", "def ver_hist(_e=None): elegir_opcion(5)")
c = c.replace("def ver_ajustes(_e=None): elegir_opcion(5)", "def ver_ajustes(_e=None): elegir_opcion(6)")
c = c.replace("tema_box.visible = (idx == 5)", "tema_box.visible = (idx == 6)")
c = c.replace("if idx == 4:\n                menu_col.controls.append(ft.Divider", "if idx == 5:\n                menu_col.controls.append(ft.Divider")
c = c.replace("for v in (v_datos, v_rep_completo, v_subpanel,", "for v in (v_datos, v_rep_completo, v_subpanel, v_nec,")

open("app_flet.py", "w").write(c)
print("TUBERIA Y BALANCEO INTEGRADOS AL MENU OK")
