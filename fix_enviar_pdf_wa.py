with open("app_flet.py", "r") as f:
    c = f.read()

inicio = c.index("    tarjeta_wa = ft.Container")
fin = c.index("    lista_hist_col =")

nuevo = '''    def enviar_pdf_wa(_e=None):
        if not estado["lineas_pdf"]:
            aviso("Sin cálculo", "Presiona Calcular primero."); return
        ok, ruta, det = exportar_reporte_pdf(estado["membrete"], estado["lineas_pdf"], estado["num_calculo"])
        if not ok:
            aviso("Error PDF", det); return
        import subprocess
        try:
            subprocess.Popen(["termux-share", "-a", "send", "-c", "application/pdf", str(ruta)])
        except Exception:
            aviso("PDF Listo", f"PDF guardado en:\\n{ruta}\\n\\nCompártelo desde tu carpeta Documents.")

'''

c = c[:inicio] + nuevo + c[fin:]
c = c.replace('ft.Button("Copiar WhatsApp", on_click=copiar_wa, expand=True),', 'ft.Button("Enviar PDF WhatsApp", on_click=enviar_pdf_wa, expand=True),')
c = c.replace('        tarjeta_wa,\n', '')

with open("app_flet.py", "w") as f:
    f.write(c)
print("BOTON ENVIAR PDF WHATSAPP LISTO")
