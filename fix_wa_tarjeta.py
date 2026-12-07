with open("app_flet.py", "r") as f:
    c = f.read()

inicio = c.index("    def copiar_wa(_e=None):")
fin = c.index("    lista_hist_col =")

nuevo = '''    tarjeta_wa = ft.Container(visible=False)
    def copiar_wa(_e=None):
        if not estado["lineas_pdf"]: aviso("Sin cálculo", "Presiona Calcular primero."); return
        from urllib.parse import quote
        cli = estado["membrete"].get("cliente") or "Cliente"
        texto = f"*COTIZACIÓN VOLTEC SERVICE*\\nCliente: {cli}\\n\\n" + "\\n".join(estado["lineas_pdf"])
        link_wa = "https://whatsapp.com" + quote(texto)
        tarjeta_wa.content = ft.Card(content=ft.Container(padding=12, content=ft.Column([
            ft.Text("Resumen listo para WhatsApp:", weight=ft.FontWeight.BOLD, size=14),
            ft.TextField(value=texto, multiline=True, read_only=True, min_lines=4, max_lines=7),
            ft.Row([
                ft.Button("Abrir WhatsApp", url=link_wa, expand=True),
                ft.Button("Cerrar", on_click=lambda _e: (setattr(tarjeta_wa, "visible", False), page.update()), expand=True),
            ])
        ], spacing=8)))
        tarjeta_wa.visible = True
        page.update()

'''

c = c[:inicio] + nuevo + c[fin:]
c = c.replace("        contenedor_reporte\n    ], spacing=10", "        tarjeta_wa,\n        contenedor_reporte\n    ], spacing=10")
with open("app_flet.py", "w") as f:
    f.write(c)
print("TARJETA WHATSAPP LISTA")
