c = open("app_flet.py").read()
c = c.replace('if isinstance(ultimo_rep, dict) and "cuadros" in ultimo_rep:', 'if False:')
c = c.replace('                ultimo_rep["cuadros"].append((tit_ax, list(lns_ax)))\n', '')
c = c.replace(
    'generar_pdf_presupuesto(',
    'generar_pdf_presupuesto('
)
open("app_flet.py", "w").write(c)
print("ANEXO VISUAL LISTO OK")
