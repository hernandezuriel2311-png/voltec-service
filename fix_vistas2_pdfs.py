c = open("app_flet.py").read()

bloque = '''        ft.Divider(height=16),
        ft.Text("ARCHIVOS PDF GUARDADOS EN DESCARGAS", weight=ft.FontWeight.BOLD, size=14, color="#FFFFFF" if sw_oscuro.value else "#0F172A"),
        pdfs_guardados_col,
'''
c = c.replace(bloque, "")

c = c.replace(
    "    vistas = [v_inicio, v_datos, v_rep, v_subpanel, v_hist, v_ajustes, v_acerca]",
    '''    v_rep_completo = ft.Column([
        v_rep,
        ft.Divider(height=16),
        ft.Text("ARCHIVOS PDF GUARDADOS EN DESCARGAS", weight=ft.FontWeight.BOLD, size=14),
        pdfs_guardados_col,
    ], spacing=10)
    vistas = [v_inicio, v_datos, v_rep_completo, v_subpanel, v_hist, v_ajustes, v_acerca]'''
)
c = c.replace("for v in (v_datos, v_rep,", "for v in (v_datos, v_rep_completo,")

open("app_flet.py", "w").write(c)
print("V_REP_COMPLETO CON PDFS OK")
