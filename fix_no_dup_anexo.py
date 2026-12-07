c = open("app_flet.py").read()

viejo = '''        for tit_ax, lns_ax in [("5. ACOMETIDA Y CAÍDA DE TENSIÓN", ult_acometida_lns), ("6. SISTEMA DE PUESTA A TIERRA", ult_tierra_lns)]:
            if lns_ax:
                v_rep.controls.append(ft.Card(key=f"anexo_{tit_ax}", content=ft.Container(padding=12, content=ft.Column([
                    ft.Text(tit_ax, weight=ft.FontWeight.BOLD, size=14, color="#1E3A8A"),
                    *[ft.Text(x, size=13, color="#0F172A") for x in lns_ax]
                ], spacing=4))))'''

nuevo = '''        v_rep.controls = [x for x in v_rep.controls if not str(getattr(x, "key", "")).startswith("anexo_")]
        for tit_ax, lns_ax in [("5. ACOMETIDA Y CAÍDA DE TENSIÓN", ult_acometida_lns), ("6. SISTEMA DE PUESTA A TIERRA", ult_tierra_lns)]:
            if lns_ax:
                v_rep.controls.append(ft.Card(key=f"anexo_{tit_ax}", content=ft.Container(padding=12, content=ft.Column([
                    ft.Text(tit_ax, weight=ft.FontWeight.BOLD, size=14, color="#1E3A8A"),
                    *[ft.Text(x, size=13, color="#0F172A") for x in lns_ax]
                ], spacing=4))))'''

c = c.replace(viejo, nuevo)
open("app_flet.py", "w").write(c)
print("ANEXO UNICO SIN DUPLICADOS OK")
