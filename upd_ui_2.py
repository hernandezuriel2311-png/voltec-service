with open("app_flet.py", "r") as f:
    c = f.read()

c = c.replace(
    '        contenedor_reporte.controls.clear()',
    '        guardar_en_historial(datos, res.get("total_mo", 0.0))\n        contenedor_reporte.controls.clear()'
)
c = c.replace(
    'txt_precio_lum, txt_precio_toma,',
    'txt_precio_lum, txt_precio_toma, txt_precio_dv, txt_precio_t220, txt_precio_bomba, txt_precio_aire,'
)

inicio_v = c.index('    v_rep = ft.Column(')
nuevo_cierre = '''    def copiar_wa(_e=None):
        if not estado["lineas_pdf"]: aviso("Sin cálculo", "Presiona Calcular primero."); return
        cli = estado["membrete"].get("cliente") or "Cliente"
        texto = f"*COTIZACIÓN VOLTEC SERVICE*\\nCliente: {cli}\\n\\n" + "\\n".join(estado["lineas_pdf"])
        page.set_clipboard(texto)
        aviso("Copiado para WhatsApp", "Resumen copiado al portapapeles. Pégalo directo en el chat del cliente.")

    lista_hist_col = ft.Column(spacing=8)
    def cargar_item_hist(d):
        tipo_obra.value = d.get("tipo_obra", "nueva")
        voltaje.value = str(d.get("voltaje", "120"))
        tierra_rem.value = bool(d.get("tierra_remodelacion", False))
        txt_cliente.value = d.get("cliente", ""); txt_direccion.value = d.get("direccion", ""); txt_telefono.value = d.get("telefono", "")
        txt_lum.value = d.get("lum", ""); txt_tomas_120.value = d.get("tomas_120", ""); txt_doble_via.value = d.get("doble_via", "")
        txt_placas_doble.value = d.get("placas_doble_sw", ""); txt_placas_mixtas.value = d.get("placas_mixtas", ""); txt_tomas_220.value = d.get("tomas_220", "")
        txt_cant_bombas.value = d.get("cant_bombas", ""); txt_bomba_hp.value = d.get("bomba_hp", ""); txt_cant_aires.value = d.get("cant_aires", "")
        txt_acometida.value = d.get("acometida", ""); txt_metros_cable.value = d.get("total_metros_cable", ""); txt_tecnoducto.value = d.get("metros_tecnoducto", "")
        txt_cajas_reg.value = d.get("cajas_registro", ""); txt_precio_lum.value = d.get("precio_lum", ""); txt_precio_toma.value = d.get("precio_toma", "")
        txt_precio_dv.value = d.get("precio_dv", ""); txt_precio_t220.value = d.get("precio_t220", ""); txt_precio_bomba.value = d.get("precio_bomba", ""); txt_precio_aire.value = d.get("precio_aire", "")
        refrescar(); ver_datos()

    def refrescar_hist():
        lista_hist_col.controls.clear()
        items = cargar_historial()
        if not items:
            lista_hist_col.controls.append(ft.Text("Aún no hay cotizaciones guardadas.", color=ft.Colors.GREY_700))
        for it in items:
            iid = it["id"]
            d_copia = dict(it["datos"])
            card = ft.Card(content=ft.Container(padding=10, content=ft.Column([
                ft.Text(f"{it['cliente']} — ${it['total']:,.2f}", weight=ft.FontWeight.BOLD, size=14),
                ft.Text(f"Fecha: {it['fecha']} | {it['datos'].get('voltaje', '120')}V", size=12),
                ft.Row([
                    ft.Button("Cargar datos", on_click=lambda _e, dc=d_copia: cargar_item_hist(dc), expand=True),
                    ft.Button("Borrar", on_click=lambda _e, xid=iid: (borrar_de_historial(xid), refrescar_hist(), page.update()), expand=True),
                ])
            ], spacing=4)))
            lista_hist_col.controls.append(card)

    v_rep = ft.Column([
        ft.Row([
            ft.Button("Exportar PDF", on_click=pdf_click, expand=True),
            ft.Button("Copiar WhatsApp", on_click=copiar_wa, expand=True),
        ]),
        contenedor_reporte
    ], spacing=10, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)
    v_hist = ft.Column([ft.Text("COTIZACIONES GUARDADAS", weight=ft.FontWeight.BOLD, size=15), lista_hist_col], spacing=10, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)
    vista_actual = ft.Container(content=v_datos)
    def ver_datos(_e=None): vista_actual.content = v_datos; page.update()
    def ver_rep(_e=None): vista_actual.content = v_rep; page.update()
    def ver_hist(_e=None): refrescar_hist(); vista_actual.content = v_hist; page.update()
    nav = ft.Row([
        ft.Button("1. DATOS", on_click=ver_datos, expand=True),
        ft.Button("2. REPORTE", on_click=ver_rep, expand=True),
        ft.Button("3. HISTORIAL", on_click=ver_hist, expand=True),
    ])
    page.add(ft.Text("VOLTEC SERVICE", size=20, weight=ft.FontWeight.BOLD, color="#DC2626"), nav, vista_actual)

ft.run(main, assets_dir="assets", view=ft.AppView.WEB_BROWSER, port=8552)
'''

with open("app_flet.py", "w") as f:
    f.write(c[:inicio_v] + nuevo_cierre)
print("UI-2 HISTORIAL Y WHATSAPP OK")
