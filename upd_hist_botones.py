c = open("app_flet.py").read()

a = c.index("    def cargar_item_hist(d):")
b = c.index("    v_rep = ft.Column(")

nuevo = '''    def cargar_item_hist(d, ir_reporte=False):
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
        refrescar()
        if ir_reporte:
            calcular_click()
        else:
            ver_datos()
            aviso("Datos listos", "Edita los campos que necesites y presiona Calcular.")

    def refrescar_hist():
        lista_hist_col.controls.clear()
        items = cargar_historial()
        if not items:
            lista_hist_col.controls.append(ft.Text("Aún no hay cotizaciones guardadas.", color=ft.Colors.GREY_700))
        for it in items:
            iid = it["id"]
            d_copia = dict(it["datos"])
            card = ft.Card(content=ft.Container(padding=10, content=ft.Column([
                ft.Text(f"{it['cliente']} — ${it['total']:,.2f}", weight=ft.FontWeight.BOLD, size=14, color="#0F172A"),
                ft.Text(f"Fecha: {it['fecha']} | {it['datos'].get('voltaje', '120')}V", size=12, color="#334155"),
                ft.Row([
                    ft.Button("Ver", on_click=lambda _e, dc=d_copia: cargar_item_hist(dc, True), expand=True),
                    ft.Button("Modificar", on_click=lambda _e, dc=d_copia: cargar_item_hist(dc, False), expand=True),
                    ft.Button("Borrar", on_click=lambda _e, xid=iid: (borrar_de_historial(xid), refrescar_hist(), aviso("Reporte eliminado", "La cotización se borró del historial.")), expand=True),
                ], spacing=4)
            ], spacing=4)))
            lista_hist_col.controls.append(card)

'''

open("app_flet.py", "w").write(c[:a] + nuevo + c[b:])
print("HISTORIAL CON VER, MODIFICAR Y BORRAR OK")
