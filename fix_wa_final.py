with open("app_flet.py", "r") as f:
    c = f.read()

viejo = '''        from urllib.parse import quote
        page.launch_url(f"https://wa.me{quote(texto)}")'''

nuevo = '''        from urllib.parse import quote
        def cerrar_wa(_e=None):
            dlg_wa.open = False; page.update()
        dlg_wa = ft.AlertDialog(
            title=ft.Text("Resumen para WhatsApp"),
            content=ft.TextField(value=texto, multiline=True, read_only=True, min_lines=6, max_lines=10),
            actions=[
                ft.TextButton("Abrir WhatsApp", url=f"https://wa.me{quote(texto)}"),
                ft.TextButton("Cerrar", on_click=cerrar_wa),
            ],
        )
        page.show_dialog(dlg_wa)'''

c = c.replace(viejo, nuevo)
with open("app_flet.py", "w") as f:
    f.write(c)
print("WHATSAPP DIALOGO + URL LISTO")
