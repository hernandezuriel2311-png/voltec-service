c = open("app_flet.py").read()

c = c.replace(
    'glob.glob("/sdcard/Download/Voltec_Service/*.pdf") + glob.glob("reportes_pdf/*.pdf")',
    'glob.glob("/sdcard/Download/Voltec_Service/*.pdf") + glob.glob("/sdcard/Download/*Voltec*.pdf") + glob.glob("reportes_pdf/*.pdf")'
)

bloque = '''        ft.Divider(height=16),
        ft.Text("ARCHIVOS PDF GUARDADOS EN DESCARGAS", weight=ft.FontWeight.BOLD, size=14, color="#FFFFFF" if sw_oscuro.value else "#0F172A"),
        pdfs_guardados_col,
'''

if "ARCHIVOS PDF GUARDADOS EN DESCARGAS" not in c:
    a = c.index("    v_rep = ft.Column([")
    b = c.index("    ],", a)
    c = c[:b] + bloque + c[b:]

open("app_flet.py", "w").write(c)
print("LISTA PDFS INSERTADA EN V_REP OK")
