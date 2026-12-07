with open("app_flet.py", "r") as f:
    c = f.read()

inicio = c.index("    def enviar_pdf_wa(_e=None):")
fin = c.index("    lista_hist_col =")

nuevo = '''    def enviar_pdf_wa(_e=None):
        if not estado["lineas_pdf"]:
            aviso("Sin cálculo", "Presiona Calcular primero."); return
        ok, ruta, det = exportar_reporte_pdf(estado["membrete"], estado["lineas_pdf"], estado["num_calculo"])
        if not ok:
            aviso("Error PDF", det); return
        import shutil
        shutil.copy2(str(ruta), "assets/presupuesto_voltec.pdf")
        page.run_task(ft.UrlLauncher().launch_url, "/presupuesto_voltec.pdf")

'''

with open("app_flet.py", "w") as f:
    f.write(c[:inicio] + nuevo + c[fin:])
print("DESCARGA/COMPARTIR PDF WEB LISTO")
