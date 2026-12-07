c = open("app_flet.py").read()

# 1. Guardar las ultimas lineas calculadas de acometida y tierra
c = c.replace(
    "    sp_res_col = ft.Column(spacing=6)",
    "    sp_res_col = ft.Column(spacing=6)\n    ult_acometida_lns = []\n    ult_tierra_lns = []"
)

c = c.replace(
    "        sp_res_col.controls = [",
    "        ult_acometida_lns[:] = lns\n        sp_res_col.controls = ["
)

c = c.replace(
    "        pt_res_col.controls = [",
    "        ult_tierra_lns[:] = lns\n        pt_res_col.controls = ["
)

# 2. Agregar boton Guardar en Reporte General debajo de pt_res_col
btn_anexar = '''        pt_res_col,
        ft.Button("Guardar y Anexar al Reporte General", on_click=lambda _e: anexar_panel_click(), expand=True),'''

c = c.replace("        pt_res_col,", btn_anexar)

# 3. Funcion que refresca el reporte incluyendo los cuadros 5 y 6 si existen
func_anexar = '''    def anexar_panel_click():
        if not ult_acometida_lns and not ult_tierra_lns:
            aviso("Sin datos", "Primero calcula Acometida o Puesta a Tierra.")
            return
        if lista_rep_col.controls:
            # Quitar anexos previos si ya existian para actualizarlos
            lista_rep_col.controls = [x for x in lista_rep_col.controls if getattr(x, "key", "") != "anexo_panel"]
            for tit_ax, lns_ax in [("5. ACOMETIDA Y CAÍDA DE TENSIÓN", ult_acometida_lns), ("6. SISTEMA DE PUESTA A TIERRA", ult_tierra_lns)]:
                if lns_ax:
                    lista_rep_col.controls.append(ft.Card(key="anexo_panel", content=ft.Container(padding=12, content=ft.Column([
                        ft.Text(tit_ax, weight=ft.FontWeight.BOLD, size=14, color="#1E3A8A"),
                        *[ft.Text(x, size=13, color="#0F172A") for x in lns_ax]
                    ], spacing=4))))
            if isinstance(ultimo_rep, dict) and "cuadros" in ultimo_rep:
                ultimo_rep["cuadros"] = [q for q in ultimo_rep["cuadros"] if not q[0].startswith(("5. ACOMETIDA", "6. SISTEMA"))]
                if ult_acometida_lns: ultimo_rep["cuadros"].append(("5. ACOMETIDA Y CAÍDA DE TENSIÓN", list(ult_acometida_lns)))
                if ult_tierra_lns: ultimo_rep["cuadros"].append(("6. SISTEMA DE PUESTA A TIERRA", list(ult_tierra_lns)))
            aviso("Guardado en Reporte", "Acometida y Puesta a Tierra se anexaron al Reporte y al PDF.")
            ver_rep()
        else:
            aviso("Calcula el proyecto primero", "Ve a Datos, calcula la obra y luego anexa el Panel.")

    def calc_pt_click(_e=None):'''

c = c.replace("    def calc_pt_click(_e=None):", func_anexar)

# 4. Si ya habia calculado Panel antes de presionar Calcular en Datos, incluirlo tambien automaticamente
c = c.replace(
    "        ver_rep()",
    '''        for tit_ax, lns_ax in [("5. ACOMETIDA Y CAÍDA DE TENSIÓN", ult_acometida_lns), ("6. SISTEMA DE PUESTA A TIERRA", ult_tierra_lns)]:
            if lns_ax:
                lista_rep_col.controls.append(ft.Card(key="anexo_panel", content=ft.Container(padding=12, content=ft.Column([
                    ft.Text(tit_ax, weight=ft.FontWeight.BOLD, size=14, color="#1E3A8A"),
                    *[ft.Text(x, size=13, color="#0F172A") for x in lns_ax]
                ], spacing=4))))
                ultimo_rep["cuadros"].append((tit_ax, list(lns_ax)))
        ver_rep()''',
    1
)

open("app_flet.py", "w").write(c)
print("ANEXO PANEL Y TIERRA A REPORTE Y PDF OK")
