c = open("app_flet.py").read()

bloque_pdf_hist = '''    pdfs_guardados_col = ft.Column(spacing=6)

    def refrescar_lista_pdfs():
        import glob, datetime
        pdfs_guardados_col.controls = []
        rutas = sorted(
            glob.glob("/sdcard/Download/Voltec_Service/*.pdf") + glob.glob("reportes_pdf/*.pdf"),
            key=os.path.getmtime,
            reverse=True
        )
        vistos = set()
        for r in rutas:
            nom = os.path.basename(r)
            if nom in vistos: continue
            vistos.add(nom)
            f_mod = datetime.datetime.fromtimestamp(os.path.getmtime(r)).strftime("%d/%m/%Y %H:%M")
            pdfs_guardados_col.controls.append(
                ft.Card(content=ft.Container(padding=10, content=ft.Row([
                    ft.Icon(ft.Icons.PICTURE_AS_PDF, color="#DC2626", size=24),
                    ft.Column([
                        ft.Text(nom, weight=ft.FontWeight.BOLD, size=13, color="#0F172A"),
                        ft.Text(f"Guardado: {f_mod}", size=11, color="#475569"),
                    ], expand=True, spacing=2),
                    ft.Button("Abrir", on_click=lambda _e, p=r: page.launch_url(f"file://{p}")),
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)))
            )
        if not pdfs_guardados_col.controls:
            pdfs_guardados_col.controls.append(
                ft.Text("Aún no hay archivos PDF exportados. Presiona 'Exportar PDF' tras calcular una obra.", size=12, color="#94A3B8")
            )

'''

c = c.replace("    v_rep = ft.Column(", bloque_pdf_hist + "    v_rep = ft.Column(")
c = c.replace(
    "        if idx == 4: refrescar_hist()",
    "        if idx == 2: refrescar_lista_pdfs()\n        if idx == 4: refrescar_hist()"
)
c = c.replace(
    "    ], spacing=10, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)",
    '''        ft.Divider(height=16),
        ft.Text("ARCHIVOS PDF GUARDADOS EN DESCARGAS", weight=ft.FontWeight.BOLD, size=14),
        pdfs_guardados_col,
    ], spacing=10, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)''',
    1
)

open("app_flet.py", "w").write(c)
print("VISTA REPORTE Y LISTA DE PDFS GUARDADOS OK")
