from herramientas_nec import calcular_conduit, calcular_balanceo_fases
from subpanel import calcular_subpanel, TABLA_AWG, calcular_puesta_tierra
import flet as ft
from calculos import ASUNTO_MEMBRETE_FIJO, MAX_AIRES_SELECTOR, OPCIONES_BTU_AIRE
from calculo_core import calcular_proyecto_electrico, formatear_telefono_8_digitos
from pdf_reporte import exportar_reporte_pdf
from historial import cargar_historial, guardar_en_historial, borrar_de_historial
from config_voltec import leer_config, guardar_config

def main(page: ft.Page):
    cfg = leer_config()
    page.title = "Voltec Service"
    page.theme_mode = ft.ThemeMode.DARK if cfg.get("modo_oscuro") else ft.ThemeMode.LIGHT
    page.bgcolor = "#0F172A" if cfg.get("modo_oscuro") else "#F8FAFC"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 16; page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.scroll = ft.ScrollMode.AUTO
    estado = {"lineas_pdf": [], "membrete": {}, "num_calculo": 0}
    tipo_obra = ft.RadioGroup(value="nueva", content=ft.Row([ft.Radio(label_style=ft.TextStyle(color="#FFFFFF" if cfg.get("modo_oscuro") else "#0F172A", weight=ft.FontWeight.BOLD), value="nueva", label="Línea nueva"), ft.Radio(label_style=ft.TextStyle(color="#FFFFFF" if cfg.get("modo_oscuro") else "#0F172A", weight=ft.FontWeight.BOLD), value="remodelacion", label="Remodelación")], alignment=ft.MainAxisAlignment.CENTER))
    voltaje = ft.RadioGroup(value="120", content=ft.Row([ft.Radio(label_style=ft.TextStyle(color="#FFFFFF" if cfg.get("modo_oscuro") else "#0F172A", weight=ft.FontWeight.BOLD), value="120", label="120 V"), ft.Radio(label_style=ft.TextStyle(color="#FFFFFF" if cfg.get("modo_oscuro") else "#0F172A", weight=ft.FontWeight.BOLD), value="240", label="240 V")], alignment=ft.MainAxisAlignment.CENTER))
    sw_ppal = ft.Checkbox(label="Incluir Breaker Principal en caja térmica", value=False)
    tierra_rem = ft.Checkbox(label_style=ft.TextStyle(color="#FFFFFF" if cfg.get("modo_oscuro") else "#0F172A", weight=ft.FontWeight.BOLD), label="Incluir varilla Copperweld en remodelación", value=False, visible=False)
    def campo(et, tec=ft.KeyboardType.TEXT, hint="", val=""):
        return ft.TextField(label=et, hint_text=hint, value=val, keyboard_type=tec, dense=True, text_style=ft.TextStyle(color="#FFFFFF" if cfg.get("modo_oscuro") else "#0F172A", weight=ft.FontWeight.BOLD), border_radius=8, expand=True)
    txt_cliente = campo("Cliente / Obra", hint="Nombre del cliente")
    txt_direccion = campo("Dirección", hint="Dirección para membrete")
    txt_telefono = campo("Teléfono (8 dígitos)", ft.KeyboardType.NUMBER, "7123-4567")
    txt_telefono.max_length = 9
    def al_escribir_tel(_e):
        txt_telefono.value = formatear_telefono_8_digitos(txt_telefono.value or "")
        page.update()
    txt_telefono.on_change = al_escribir_tel
    txt_lum = campo("Total focos / luminarias", ft.KeyboardType.NUMBER, "0")
    txt_tomas_120 = campo("Total tomas 120V", ft.KeyboardType.NUMBER, "0")
    lbl_reparto_vivo = ft.Text("", size=12, color="#DC2626", weight=ft.FontWeight.W_500)
    txt_doble_via = campo("Puntos doble vía (3-way)", ft.KeyboardType.NUMBER, "0")
    txt_placas_doble = campo("Placas con 2 apagadores", ft.KeyboardType.NUMBER, "0")
    txt_placas_mixtas = campo("Placas toma 120V + switch", ft.KeyboardType.NUMBER, "0")
    txt_tomas_220 = campo("Tomas 220/240V", ft.KeyboardType.NUMBER, "0")
    txt_tomas_220.visible = False
    txt_cant_bombas = campo("Cantidad de bombas de agua", ft.KeyboardType.NUMBER, "0")
    txt_bomba_hp = campo("HP de cada bomba (ej. 1 o 1, 1.5)", ft.KeyboardType.TEXT, "1")
    txt_cant_aires = campo("Cantidad de aires acondicionados", ft.KeyboardType.NUMBER, "0")
    selectores_aires = [ft.Dropdown(label=f"Aire #{i} (BTU)", value="12,000 BTU", options=[ft.dropdown.Option(op) for op in OPCIONES_BTU_AIRE], visible=False, dense=True) for i in range(1, MAX_AIRES_SELECTOR + 1)]
    txt_acometida = campo("Distancia acometida (m)", ft.KeyboardType.NUMBER, "0")
    txt_metros_cable = campo("Total de metros de cable (m)", ft.KeyboardType.NUMBER, "0")
    txt_tecnoducto = campo("Metros de tecnoducto (m)", ft.KeyboardType.NUMBER, "0")
    txt_cajas_reg = campo("Cajas de registro (4x4 / 5x5)", ft.KeyboardType.NUMBER, "0")
    txt_precio_lum = campo("Precio x bajada luminaria ($)", ft.KeyboardType.NUMBER, cfg.get("p_lum", "15"))
    txt_precio_toma = campo("Precio x bajada toma 120V ($)", ft.KeyboardType.NUMBER, cfg.get("p_toma", "18"))
    txt_precio_dv = campo("Precio punto doble vía ($)", ft.KeyboardType.NUMBER, cfg.get("p_dv", "25"))
    txt_precio_t220 = campo("Precio toma 220V ($)", ft.KeyboardType.NUMBER, cfg.get("p_t220", "25"))
    txt_precio_bomba = campo("Precio instalación bomba ($)", ft.KeyboardType.NUMBER, cfg.get("p_bomba", "30"))
    txt_precio_aire = campo("Precio instalación aire A/C ($)", ft.KeyboardType.NUMBER, cfg.get("p_aire", "30"))
    def actualizar_preview(_e=None):
        import math
        try: l = max(0, int((txt_lum.value or "").strip() or "0"))
        except ValueError: l = 0
        try: t = max(0, int((txt_tomas_120.value or "").strip() or "0"))
        except ValueError: t = 0
        v240 = voltaje.value == "240"
        cl = max(math.ceil(l / 14.0), math.ceil((l * 60.0) / 1440.0)) if l > 0 else 0
        ct = max(math.ceil(t / 8.0), math.ceil((t * 180.0) / 1920.0)) if t > 0 else 0
        if v240:
            if l >= 2 and cl % 2 != 0: cl += 1
            if t >= 2 and ct % 2 != 0: ct += 1
        partes = []
        if cl > 0:
            p_l = [(l // cl) + (1 if i < (l % cl) else 0) for i in range(cl)]
            partes.append(f"• {cl} Circ. Lum (15A | #14 AWG): " + ", ".join(f"C{i+1}={x}f ({x*60*1.25/1800*100:.0f}%)" for i, x in enumerate(p_l)))
        if ct > 0:
            p_t = [(t // ct) + (1 if i < (t % ct) else 0) for i in range(ct)]
            partes.append(f"• {ct} Circ. Tomas (20A | #12 AWG): " + ", ".join(f"C{i+1}={x}t ({x*180*1.25/2400*100:.0f}%)" for i, x in enumerate(p_t)))
        lbl_reparto_vivo.value = "\n".join(partes)
        page.update()

    txt_lum.on_change = actualizar_preview
    txt_tomas_120.on_change = actualizar_preview
    def refrescar(_e=None):
        tierra_rem.visible = tipo_obra.value == "remodelacion"
        if not tierra_rem.visible: tierra_rem.value = False
        txt_tomas_220.visible = voltaje.value == "240"
        if not txt_tomas_220.visible: txt_tomas_220.value = ""
        try: cant = max(0, min(int((txt_cant_aires.value or "").strip() or "0"), MAX_AIRES_SELECTOR))
        except ValueError: cant = 0
        for idx, dd in enumerate(selectores_aires, 1): dd.visible = idx <= cant
        actualizar_preview()
    tipo_obra.on_change = refrescar
    voltaje.on_change = refrescar
    txt_cant_aires.on_change = refrescar
    contenedor_reporte = ft.Column(spacing=10, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)
    def aviso(tit, msg):
        sb = ft.SnackBar(content=ft.Text(f"{tit}: {msg}"), open=True, duration=5000)
        page.overlay.append(sb)
        page.update()

    def calcular_click(_e=None):
        txt_telefono.value = formatear_telefono_8_digitos(txt_telefono.value or "")
        datos = {
            "cliente": txt_cliente.value, "direccion": txt_direccion.value, "telefono": txt_telefono.value,
            "tipo_obra": tipo_obra.value, "voltaje": voltaje.value, "tierra_remodelacion": tierra_rem.value, "con_breaker_principal": sw_ppal.value,
            "lum": txt_lum.value, "tomas_120": txt_tomas_120.value, "doble_via": txt_doble_via.value,
            "placas_doble_sw": txt_placas_doble.value, "placas_mixtas": txt_placas_mixtas.value,
            "tomas_220": txt_tomas_220.value, "cant_bombas": txt_cant_bombas.value, "bomba_hp": txt_bomba_hp.value,
            "cant_aires": txt_cant_aires.value, "lista_btu_aires": [dd.value for dd in selectores_aires],
            "acometida": txt_acometida.value, "total_metros_cable": txt_metros_cable.value, "metros_tecnoducto": txt_tecnoducto.value, "cajas_registro": txt_cajas_reg.value,
            "precio_lum": txt_precio_lum.value, "precio_toma": txt_precio_toma.value, "precio_dv": txt_precio_dv.value, "precio_t220": txt_precio_t220.value, "precio_bomba": txt_precio_bomba.value, "precio_aire": txt_precio_aire.value,
        }
        try: res = calcular_proyecto_electrico(datos)
        except ValueError as err: aviso("Dato inválido", str(err)); return
        estado["num_calculo"] += 1
        estado["lineas_pdf"] = res["lineas_pdf"]
        estado["membrete"] = dict(res["membrete"])
        if not solo_viendo[0]:
            if editando_id[0] is not None:
                borrar_de_historial(editando_id[0])
                editando_id[0] = None
            guardar_en_historial(datos, res.get("total_mo", 0.0))
        contenedor_reporte.controls.clear()
        for tit, lns in res["cuadros"]:
            contenedor_reporte.controls.append(ft.Card(content=ft.Container(padding=12, content=ft.Column([ft.Text(tit, weight=ft.FontWeight.BOLD, size=14), ft.Divider(height=6), *[ft.Text(ln, size=13) for ln in lns]], spacing=4))))
        v_rep.controls = [x for x in v_rep.controls if not str(getattr(x, "key", "")).startswith("anexo_")]
        for tit_ax, lns_ax in [("5. ACOMETIDA Y CAÍDA DE TENSIÓN", ult_acometida_lns), ("6. SISTEMA DE PUESTA A TIERRA", ult_tierra_lns)]:
            if lns_ax:
                v_rep.controls.append(ft.Card(key=f"anexo_{tit_ax}", content=ft.Container(padding=12, content=ft.Column([
                    ft.Text(tit_ax, weight=ft.FontWeight.BOLD, size=14, color="#60A5FA"),
                    *[ft.Text(x, size=13, color="#F1F5F9") for x in lns_ax]
                ], spacing=4))))
        ver_rep()
    def pdf_click(_e=None):
        if not estado["lineas_pdf"]: aviso("Sin cálculo", "Presiona Calcular primero."); return
        ok, ruta, det = exportar_reporte_pdf(estado["membrete"], estado["lineas_pdf"], estado["num_calculo"])
        aviso("PDF Exportado" if ok else "Error", f"{det}\n\n{ruta}" if ok else det)
    def limpiar_campos_solo():
        editando_id[0] = None; solo_viendo[0] = False
        for k in (txt_cliente, txt_direccion, txt_telefono, txt_lum, txt_tomas_120, txt_doble_via, txt_placas_doble, txt_placas_mixtas, txt_tomas_220, txt_cant_bombas, txt_bomba_hp, txt_cant_aires, txt_acometida, txt_metros_cable, txt_tecnoducto, txt_cajas_reg):
            k.value = ""
        sw_ppal.value = False; tierra_rem.value = False; refrescar()

    def limpiar_click(_e=None):
        editando_id[0] = None
        solo_viendo[0] = False
        tipo_obra.value = "nueva"; voltaje.value = "120"; tierra_rem.value = False
        for c in [txt_cliente, txt_direccion, txt_telefono, txt_lum, txt_tomas_120, lbl_reparto_vivo, txt_doble_via, txt_placas_doble, txt_placas_mixtas, txt_tomas_220, txt_cant_bombas, txt_bomba_hp, txt_cant_aires, txt_acometida, txt_metros_cable, txt_tecnoducto, txt_cajas_reg, txt_precio_lum, txt_precio_toma]: c.value = ""
        for dd in selectores_aires: dd.value = "12,000 BTU"
        contenedor_reporte.controls.clear(); estado["lineas_pdf"] = []; estado["membrete"] = {}
        refrescar(); ver_datos()
    v_datos = ft.Column([
        ft.Row([ft.Button("Calcular", on_click=calcular_click, expand=2, style=ft.ButtonStyle(padding=ft.Padding(4,0,4,0))), ft.Button("Limpiar", on_click=limpiar_click, expand=True)]),
        ft.Row([ft.Text("Tipo de obra", color="#FFFFFF" if cfg.get("modo_oscuro") else "#0F172A", weight=ft.FontWeight.BOLD)], alignment=ft.MainAxisAlignment.CENTER), tipo_obra, tierra_rem,
        ft.Row([ft.Text("Sistema de voltaje", color="#FFFFFF" if cfg.get("modo_oscuro") else "#0F172A", weight=ft.FontWeight.BOLD)], alignment=ft.MainAxisAlignment.CENTER), voltaje,
        txt_cliente, txt_direccion, txt_telefono, txt_lum, txt_tomas_120, lbl_reparto_vivo, txt_doble_via, txt_placas_doble, txt_placas_mixtas, txt_tomas_220,
        txt_cant_bombas, txt_bomba_hp, txt_cant_aires, *selectores_aires, txt_acometida, txt_metros_cable, txt_tecnoducto, txt_cajas_reg, txt_precio_lum, txt_precio_toma, txt_precio_dv, txt_precio_t220, txt_precio_bomba, txt_precio_aire,
        ft.Button("Calcular Presupuesto", on_click=calcular_click, width=400),
    ], spacing=10, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)
    def enviar_pdf_wa(_e=None):
        if not estado["lineas_pdf"]:
            aviso("Sin cálculo", "Presiona Calcular primero."); return
        ok, ruta, det = exportar_reporte_pdf(estado["membrete"], estado["lineas_pdf"], estado["num_calculo"])
        if not ok:
            aviso("Error PDF", det); return
        import shutil
        _ast = Path(__file__).resolve().parent / "assets"; _ast.mkdir(parents=True, exist_ok=True); shutil.copy2(str(ruta), str(_ast / "presupuesto_voltec.pdf"))
        page.run_task(ft.UrlLauncher().launch_url, "/presupuesto_voltec.pdf")

    lista_hist_col = ft.Column(spacing=8)
    def cargar_item_hist(d, ir_reporte=False, iid=None):
        editando_id[0] = None if ir_reporte else iid
        solo_viendo[0] = ir_reporte
        tipo_obra.value = d.get("tipo_obra", "nueva")
        voltaje.value = str(d.get("voltaje", "120"))
        tierra_rem.value = bool(d.get("tierra_remodelacion", False))
        sw_ppal.value = bool(d.get("con_breaker_principal", False))
        txt_cliente.value = d.get("cliente", ""); txt_direccion.value = d.get("direccion", ""); txt_telefono.value = d.get("telefono", "")
        txt_lum.value = d.get("lum", ""); txt_tomas_120.value = d.get("tomas_120", ""); txt_doble_via.value = d.get("doble_via", "")
        txt_placas_doble.value = d.get("placas_doble_sw", ""); txt_placas_mixtas.value = d.get("placas_mixtas", ""); txt_tomas_220.value = d.get("tomas_220", "")
        txt_cant_bombas.value = d.get("cant_bombas", ""); txt_bomba_hp.value = d.get("bomba_hp", ""); txt_cant_aires.value = d.get("cant_aires", "")
        txt_acometida.value = d.get("acometida", ""); txt_metros_cable.value = d.get("total_metros_cable", ""); txt_tecnoducto.value = d.get("metros_tecnoducto", "")
        txt_cajas_reg.value = d.get("cajas_registro", ""); txt_precio_lum.value = d.get("precio_lum", ""); txt_precio_toma.value = d.get("precio_toma", "")
        txt_precio_dv.value = d.get("precio_dv", ""); txt_precio_t220.value = d.get("precio_t220", ""); txt_precio_bomba.value = d.get("precio_bomba", ""); txt_precio_aire.value = d.get("precio_aire", "")
        refrescar()
        if ir_reporte:
            calcular_click(); solo_viendo[0] = False
        else:
            ver_datos()
            aviso("Datos listos", "Edita los campos que necesites y presiona Calcular.")

    def refrescar_hist():
        lista_hist_col.controls = []
        items = cargar_historial()
        if not items:
            lista_hist_col.controls.append(ft.Text("Aún no hay cotizaciones guardadas.", color=ft.Colors.GREY_700))
        for it in items:
            iid = it["id"]
            d_copia = dict(it["datos"])
            card = ft.Card(content=ft.Container(padding=10, content=ft.Column([
                ft.Text(f"{it['cliente']} — ${it['total']:,.2f}", weight=ft.FontWeight.W_900, size=15, color="#F1F5F9"),
                ft.Text(f"Fecha: {it['fecha']} | {it['datos'].get('voltaje', '120')}V", size=12, color="#CBD5E1"),
                ft.Row([
                    ft.Button("Ver", on_click=lambda _e, dc=d_copia: cargar_item_hist(dc, True, iid), expand=2, style=ft.ButtonStyle(padding=ft.Padding(4,0,4,0))),
                    ft.Button("Modificar", on_click=lambda _e, dc=d_copia: cargar_item_hist(dc, False, iid), expand=3, style=ft.ButtonStyle(padding=ft.Padding(4,0,4,0))),
                    ft.Button("Borrar", on_click=lambda _e, xid=iid: (borrar_de_historial(xid), refrescar_hist(), page.update(), aviso("Reporte eliminado", "La cotización se borró del historial.")), expand=2, style=ft.ButtonStyle(padding=ft.Padding(4,0,4,0))),
                ], spacing=4)
            ], spacing=4)))
            lista_hist_col.controls.append(card)

    pdfs_guardados_col = ft.Column(spacing=6)

    def refrescar_lista_pdfs():
        import os, glob, datetime
        pdfs_guardados_col.controls = []
        rutas = sorted(
            glob.glob("/sdcard/Download/Voltec_Service/*.pdf") + glob.glob("/sdcard/Download/*Voltec*.pdf") + glob.glob(str(Path(__file__).resolve().parent / "reportes_pdf" / "*.pdf")),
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
                        ft.Text(nom, weight=ft.FontWeight.BOLD, size=13, color="#F1F5F9"),
                        ft.Text(f"Guardado: {f_mod}", size=11, color="#CBD5E1"),
                    ], expand=True, spacing=2),
                    ft.Button("Abrir", on_click=lambda _e, p=r: page.launch_url(f"file://{p}")),
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)))
            )
        if not pdfs_guardados_col.controls:
            pdfs_guardados_col.controls.append(
                ft.Text("Aún no hay archivos PDF exportados. Presiona 'Exportar PDF' tras calcular una obra.", size=12, color="#94A3B8")
            )

    v_rep = ft.Column([
        ft.Row([
            ft.Button("Exportar PDF", on_click=pdf_click, expand=2, style=ft.ButtonStyle(padding=ft.Padding(4,0,4,0))),
            ft.Button("Enviar PDF WhatsApp", on_click=enviar_pdf_wa, expand=2, style=ft.ButtonStyle(padding=ft.Padding(4,0,4,0))),
        ]),
        contenedor_reporte
    ], spacing=10, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)
    v_hist = ft.Column([ft.Text("COTIZACIONES GUARDADAS", color="#FFFFFF" if cfg.get("modo_oscuro") else "#0F172A", weight=ft.FontWeight.BOLD, size=15), lista_hist_col], spacing=10, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)
    vista_actual = ft.Container(content=v_datos)
    def ver_datos(_e=None): vista_actual.content = v_datos; page.update()
    def ver_rep(_e=None): vista_actual.content = v_rep; page.update()
    def ver_hist(_e=None): refrescar_hist(); vista_actual.content = v_hist; page.update()
    def actualizar_contraste(osc):
        tc = "#FFFFFF" if osc else "#0F172A"
        st_act = ft.TextStyle(color=tc, weight=ft.FontWeight.BOLD)
        def rec(ctrl):
            if isinstance(ctrl, ft.Card): return
            if isinstance(ctrl, ft.Text) and ctrl.color != "#DC2626": ctrl.color = tc
            elif isinstance(ctrl, (ft.TextField, ft.Dropdown)): ctrl.text_style = st_act
            elif isinstance(ctrl, (ft.Radio, ft.Checkbox)): ctrl.label_style = st_act
            elif isinstance(ctrl, ft.Switch): ctrl.label_text_style = st_act
            for attr in ("controls", "content"):
                h = getattr(ctrl, attr, None)
                if isinstance(h, list): [rec(x) for x in h]
                elif h is not None: rec(h)
        for v in (v_datos, v_rep_completo, v_subpanel, v_nec, v_hist, v_ajustes, v_acerca): rec(v)

    def cambiar_tema(_e=None):
        osc = bool(sw_oscuro.value)
        page.bgcolor = "#0F172A" if osc else "#F8FAFC"
        page.theme_mode = ft.ThemeMode.DARK if osc else ft.ThemeMode.LIGHT
        guardar_config({"modo_oscuro": osc})
        actualizar_contraste(osc)
        page.update()
    def _cambiar_tema_old(_e=None):
        osc = bool(sw_oscuro.value)
        page.bgcolor = "#0F172A" if osc else "#F8FAFC"
        page.theme_mode = ft.ThemeMode.DARK if osc else ft.ThemeMode.LIGHT
        guardar_config({"modo_oscuro": osc})
        actualizar_contraste(bool(cfg.get("modo_oscuro", False)))
        page.update()
    sw_oscuro = ft.Switch(label_text_style=ft.TextStyle(color="#FFFFFF" if cfg.get("modo_oscuro") else "#0F172A", weight=ft.FontWeight.BOLD), label="Modo Oscuro", value=bool(cfg.get("modo_oscuro", False)), on_change=cambiar_tema)
    cfg_tel = campo("Teléfono empresa (PDF)", ft.KeyboardType.PHONE, "", cfg.get("empresa_tel", ""))
    cfg_correo = campo("Correo empresa (PDF)", ft.KeyboardType.EMAIL, "", cfg.get("empresa_correo", ""))
    cfg_ciudad = campo("Ciudad / País (PDF)", ft.KeyboardType.TEXT, "", cfg.get("empresa_ciudad", ""))
    cfg_asunto = campo("Título / Asunto del PDF", ft.KeyboardType.TEXT, "", cfg.get("asunto_pdf", ""))
    cfg_plum = campo("Tarifa base luminaria ($)", ft.KeyboardType.NUMBER, "15", cfg.get("p_lum", "15"))
    cfg_ptoma = campo("Tarifa base toma 120V ($)", ft.KeyboardType.NUMBER, "18", cfg.get("p_toma", "18"))
    cfg_pdv = campo("Tarifa base doble vía ($)", ft.KeyboardType.NUMBER, "25", cfg.get("p_dv", "25"))
    cfg_pt220 = campo("Tarifa base toma 220V ($)", ft.KeyboardType.NUMBER, "25", cfg.get("p_t220", "25"))
    cfg_pbomba = campo("Tarifa base bomba ($)", ft.KeyboardType.NUMBER, "30", cfg.get("p_bomba", "30"))
    cfg_paire = campo("Tarifa base aire A/C ($)", ft.KeyboardType.NUMBER, "30", cfg.get("p_aire", "30"))

    def guardar_ajustes_click(_e=None):
        n = guardar_config({
            "modo_oscuro": sw_oscuro.value,
            "empresa_tel": cfg_tel.value, "empresa_correo": cfg_correo.value,
            "empresa_ciudad": cfg_ciudad.value, "asunto_pdf": cfg_asunto.value,
            "p_lum": cfg_plum.value or "15", "p_toma": cfg_ptoma.value or "18",
            "p_dv": cfg_pdv.value or "25", "p_t220": cfg_pt220.value or "25",
            "p_bomba": cfg_pbomba.value or "30", "p_aire": cfg_paire.value or "30",
        })
        page.theme_mode = ft.ThemeMode.DARK if n["modo_oscuro"] else ft.ThemeMode.LIGHT
        page.bgcolor = "#0F172A" if n["modo_oscuro"] else "#F8FAFC"
        txt_precio_lum.hint_text = n["p_lum"]; txt_precio_toma.hint_text = n["p_toma"]
        txt_precio_dv.hint_text = n["p_dv"]; txt_precio_t220.hint_text = n["p_t220"]
        txt_precio_bomba.hint_text = n["p_bomba"]; txt_precio_aire.hint_text = n["p_aire"]
        aviso("Ajustes guardados", "Tus preferencias y tarifas se actualizaron.")

    v_ajustes = ft.Column([
        ft.Text("AJUSTES DE VOLTEC SERVICE", color="#FFFFFF" if cfg.get("modo_oscuro") else "#0F172A", weight=ft.FontWeight.BOLD, size=16),
        ft.Text("Datos de contacto en PDF", color="#FFFFFF" if cfg.get("modo_oscuro") else "#0F172A", weight=ft.FontWeight.BOLD),
        cfg_tel, cfg_correo, cfg_ciudad, cfg_asunto,
        ft.Text("Tarifas predeterminadas ($)", color="#FFFFFF" if cfg.get("modo_oscuro") else "#0F172A", weight=ft.FontWeight.BOLD),
        cfg_plum, cfg_ptoma, cfg_pdv, cfg_pt220, cfg_pbomba, cfg_paire,
        ft.Button("Guardar Ajustes", on_click=guardar_ajustes_click, expand=2, style=ft.ButtonStyle(padding=ft.Padding(4,0,4,0))),
    ], spacing=10, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)

    def ver_ajustes(_e=None): vista_actual.content = v_ajustes; page.update()
    sp_dist = campo("Distancia al panel principal (metros)", ft.KeyboardType.NUMBER, "25")
    sp_carga = campo("Carga total del panel principal", ft.KeyboardType.NUMBER, "4500")
    sp_unidad = ft.RadioGroup(value="W", content=ft.Row([
        ft.Radio(value="W", label="Watts (W)"),
        ft.Radio(value="A", label="Amperios (A)"),
    ], spacing=16, alignment=ft.MainAxisAlignment.CENTER))
    sp_volt = ft.RadioGroup(value="240", content=ft.Row([
        ft.Radio(value="120", label="120 V"),
        ft.Radio(value="240", label="240 V"),
    ], spacing=16, alignment=ft.MainAxisAlignment.CENTER))
    sp_cal = ft.Dropdown(text_style=ft.TextStyle(color="#FFFFFF" if cfg.get("modo_oscuro") else "#0F172A", weight=ft.FontWeight.BOLD),
        label="Calibre de cable AWG",
        value="AUTO",
        options=[ft.dropdown.Option("AUTO", "Automático (Recomendado <= 3%)")] + [ft.dropdown.Option(x[0], f"{x[0]} (Máx {x[1]} A)") for x in TABLA_AWG],
        border_radius=8,
    )
    sp_res_col = ft.Column(spacing=6)
    ult_acometida_lns = []
    editando_id = [None]
    solo_viendo = [False]
    ult_tierra_lns = []

    def calc_sp_click(_e=None):
        try:
            _v_c = float(sp_carga.value or 0)
            _v_v = float(sp_volt.value or 120)
            if _v_c > 0:
                _amp_eq = _v_c if sp_unidad.value == "A" else (_v_c / _v_v)
                pt_amp.value = f"{_amp_eq:g}"
        except Exception:
            pass
        ok, lns = calcular_subpanel(sp_dist.value, sp_carga.value, sp_unidad.value, sp_volt.value, "AUTO")
        if not ok:
            aviso("Dato requerido", lns[0]); return
        ult_acometida_lns[:] = lns
        sp_res_col.controls = [
            ft.Card(content=ft.Container(padding=12, content=ft.Column([
                ft.Text("RESULTADO ACOMETIDA Y CAÍDA DE TENSIÓN", weight=ft.FontWeight.BOLD, size=14, color="#60A5FA"),
                *[ft.Text(x, size=13, color="#F1F5F9") for x in lns]
            ], spacing=5)))
        ]
        page.update()

    pt_amp = campo("Capacidad acometida / servicio (Amperios)", ft.KeyboardType.NUMBER, "100", "100")
    pt_suelo = ft.RadioGroup(value="Normal", content=ft.Column([
        ft.Row([ft.Radio(value="Humedo", label="Húmeda"), ft.Radio(value="Normal", label="Normal / Arcilla")], spacing=12, alignment=ft.MainAxisAlignment.CENTER),
        ft.Row([ft.Radio(value="Seco", label="Seca"), ft.Radio(value="Arenoso", label="Arenoso / Piedra")], spacing=12, alignment=ft.MainAxisAlignment.CENTER),
    ], spacing=4))
    pt_meta = ft.RadioGroup(value="25", content=ft.Column([
        ft.Row([ft.Radio(value="25", label="Casa <= 25 Ω"), ft.Radio(value="10", label="Comercial <= 10 Ω")], spacing=2, alignment=ft.MainAxisAlignment.CENTER),
        ft.Row([ft.Radio(value="5", label="Sensible <= 5 Ω")], alignment=ft.MainAxisAlignment.CENTER),
    ], spacing=4))
    pt_res_col = ft.Column(spacing=6)

    def anexar_panel_click():
        if not ult_acometida_lns and not ult_tierra_lns:
            aviso("Sin datos", "Primero calcula Acometida o Puesta a Tierra.")
            return
        if v_rep.controls:
            # Quitar anexos previos si ya existian para actualizarlos
            v_rep.controls = [x for x in v_rep.controls if not str(getattr(x, "key", "")).startswith("anexo_")]
            for tit_ax, lns_ax in [("5. ACOMETIDA Y CAÍDA DE TENSIÓN", ult_acometida_lns), ("6. SISTEMA DE PUESTA A TIERRA", ult_tierra_lns)]:
                if lns_ax:
                    v_rep.controls.append(ft.Card(key=f"anexo_{tit_ax}", content=ft.Container(padding=12, content=ft.Column([
                        ft.Text(tit_ax, weight=ft.FontWeight.BOLD, size=14, color="#60A5FA"),
                        *[ft.Text(x, size=13, color="#F1F5F9") for x in lns_ax]
                    ], spacing=4))))
            if "cuadros" in estado:
                estado["cuadros"] = [q for q in estado["cuadros"] if not q[0].startswith(("5. ACOMETIDA", "6. SISTEMA"))]
                if ult_acometida_lns: estado["cuadros"].append(("5. ACOMETIDA Y CAÍDA DE TENSIÓN", list(ult_acometida_lns)))
                if ult_tierra_lns: estado["cuadros"].append(("6. SISTEMA DE PUESTA A TIERRA", list(ult_tierra_lns)))
            aviso("Guardado en Reporte", "Acometida y Puesta a Tierra se anexaron al Reporte y al PDF.")
            ver_rep()
        else:
            aviso("Calcula el proyecto primero", "Ve a Datos, calcula la obra y luego anexa el Panel.")

    def calc_pt_click(_e=None):
        lns = calcular_puesta_tierra(pt_amp.value, pt_suelo.value, pt_meta.value)
        ult_tierra_lns[:] = lns
        pt_res_col.controls = [
            ft.Card(content=ft.Container(padding=12, content=ft.Column([
                ft.Text("RESULTADO SISTEMA PUESTA A TIERRA", weight=ft.FontWeight.BOLD, size=14, color="#60A5FA"),
                *[ft.Text(x, size=13, color="#F1F5F9") for x in lns]
            ], spacing=5)))
        ]
        page.update()

    v_subpanel = ft.Column([
        ft.Row([ft.Text("ACOMETIDA Y CAÍDA DE TENSIÓN", weight=ft.FontWeight.BOLD, size=16)], alignment=ft.MainAxisAlignment.CENTER),
        sp_dist,
        sp_carga,
        sp_unidad,
        sp_volt,
        ft.Button("Calcular Panel y Caída", on_click=calc_sp_click, expand=True),
        sp_res_col,
        ft.Divider(height=20),
        ft.Row([ft.Text("CÁLCULO DE PUESTA A TIERRA", weight=ft.FontWeight.BOLD, size=16)], alignment=ft.MainAxisAlignment.CENTER),
        pt_amp,
        ft.Row([ft.Text("Tipo de terreno", weight=ft.FontWeight.BOLD)], alignment=ft.MainAxisAlignment.CENTER),
        pt_suelo,
        ft.Row([ft.Text("Resistencia objetivo", weight=ft.FontWeight.BOLD)], alignment=ft.MainAxisAlignment.CENTER),
        pt_meta,
        ft.Button("Calcular Puesta a Tierra", on_click=calc_pt_click, expand=True),
        pt_res_col,
        ft.Button("Guardar y Anexar al Reporte General", on_click=lambda _e: anexar_panel_click(), expand=True),
    ], spacing=10, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)

    v_inicio = ft.Container(
        padding=ft.Padding(0, 95, 0, 20),
        alignment=ft.Alignment(0, 0),
        content=ft.Column([
            ft.Image(src="/logo_vs.png", width=180, height=180, fit="contain"),
            ft.Text("VOLTEC SERVICE", size=26, weight=ft.FontWeight.W_900, color="#DC2626", text_align=ft.TextAlign.CENTER),
            ft.Text("INGENIERÍA Y CÁLCULOS ELÉCTRICOS", size=12, weight=ft.FontWeight.BOLD, color="#94A3B8", text_align=ft.TextAlign.CENTER),
            ft.Text(
                spans=[
                    ft.TextSpan("Al servicio ", ft.TextStyle(color="#22C55E", weight=ft.FontWeight.BOLD, size=14)),
                    ft.TextSpan("de nuestra ", ft.TextStyle(color="#FACC15", weight=ft.FontWeight.BOLD, size=14)),
                    ft.TextSpan("comunidad", ft.TextStyle(color="#EF4444", weight=ft.FontWeight.BOLD, size=14)),
                ],
                text_align=ft.TextAlign.CENTER,
            ),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=8),
    )

    vista_actual = ft.Container(content=v_inicio)
    vistas = [v_inicio, v_datos, v_rep, v_subpanel, v_hist, v_ajustes]

    c_14 = campo("Cables #14 AWG", ft.KeyboardType.NUMBER, "0")
    c_12 = campo("Cables #12 AWG", ft.KeyboardType.NUMBER, "4")
    c_10 = campo("Cables #10 AWG", ft.KeyboardType.NUMBER, "2")
    c_8 = campo("Cables #8 AWG", ft.KeyboardType.NUMBER, "0")
    c_6 = campo("Cables #6 AWG", ft.KeyboardType.NUMBER, "0")
    c_4 = campo("Cables #4 AWG", ft.KeyboardType.NUMBER, "0")
    cond_res_col = ft.Column(spacing=6)

    def calc_cond_click(_e=None):
        ok, lns = calcular_conduit({"#14 AWG": c_14.value, "#12 AWG": c_12.value, "#10 AWG": c_10.value, "#8 AWG": c_8.value, "#6 AWG": c_6.value, "#4 AWG": c_4.value})
        if not ok:
            aviso("Dato requerido", lns[0]); return
        cond_res_col.controls = []
        page.update()
        cond_res_col.controls = [ft.Card(content=ft.Container(padding=12, content=ft.Column([
            ft.Text("RESULTADO TUBERÍA CONDUIT (NEC 40%)", weight=ft.FontWeight.BOLD, size=14, color="#60A5FA"),
            *[ft.Text(x, size=13, color="#F1F5F9") for x in lns]
        ], spacing=4)))]
        page.update()

    bal_txt = campo("Amperios por circuito 120V (separados por coma)", ft.KeyboardType.TEXT, "12, 15, 8, 10, 6")
    bal_res_col = ft.Column(spacing=6)

    def calc_bal_click(_e=None):
        ok, lns = calcular_balanceo_fases(bal_txt.value)
        if not ok:
            aviso("Dato requerido", lns[0]); return
        bal_res_col.controls = []
        page.update()
        bal_res_col.controls = [ft.Card(content=ft.Container(padding=12, content=ft.Column([
            ft.Text("RESULTADO BALANCEO DE FASES (L1 / L2)", weight=ft.FontWeight.BOLD, size=14, color="#60A5FA"),
            *[ft.Text(x, size=13, color="#F1F5F9") for x in lns]
        ], spacing=4)))]
        page.update()

    def limp_cond_click(_e=None):
        for k in (c_14, c_12, c_10, c_8, c_6, c_4): k.value = ""
        cond_res_col.controls = []; page.update()

    def limp_bal_click(_e=None):
        bal_txt.value = ""; bal_res_col.controls = []; page.update()

    v_nec = ft.Column([
        ft.Row([ft.Text("TUBERÍA CONDUIT (LLENADO 40%)", weight=ft.FontWeight.BOLD, size=16)], alignment=ft.MainAxisAlignment.CENTER),
        ft.Row([c_14, c_12], spacing=8),
        ft.Row([c_10, c_8], spacing=8),
        ft.Row([c_6, c_4], spacing=8),
        ft.Row([ft.Button("Calcular Tubería", on_click=calc_cond_click, expand=2), ft.Button("Limpiar", on_click=limp_cond_click, expand=1)], spacing=8),
        cond_res_col,
        ft.Divider(height=20),
        ft.Row([ft.Text("BALANCEO DE FASES 120/240 V", weight=ft.FontWeight.BOLD, size=16)], alignment=ft.MainAxisAlignment.CENTER),
        bal_txt,
        ft.Row([ft.Button("Balancear L1 y L2", on_click=calc_bal_click, expand=2), ft.Button("Limpiar", on_click=limp_bal_click, expand=1)], spacing=8),
        bal_res_col,
    ], spacing=10, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)

    v_acerca = ft.Container(
        padding=24,
        alignment=ft.Alignment(0, 0),
        content=ft.Column([
            ft.Image(src="/logo_vs.png", width=110, height=110, fit="contain"),
            ft.Text("VOLTEC SERVICE v1.0", size=20, weight=ft.FontWeight.W_900, color="#DC2626"),
            ft.Text("Ingeniería y Cálculos Eléctricos Residenciales y Comerciales\nNormativa NEC / SIGET El Salvador", text_align=ft.TextAlign.CENTER, size=13),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=10)
    )

    v_rep_completo = ft.Column([
        v_rep,
        ft.Divider(height=16),
        ft.Text("ARCHIVOS PDF GUARDADOS EN DESCARGAS", weight=ft.FontWeight.BOLD, size=14),
        pdfs_guardados_col,
    ], spacing=10)
    vistas = [v_inicio, v_datos, v_rep_completo, v_subpanel, v_nec, v_hist, v_ajustes, v_acerca]

    def cambiar_tab(idx):
        if idx == 1: limpiar_campos_solo()
        if idx == 2: refrescar_lista_pdfs()
        if idx == 5: refrescar_hist()
        vista_actual.content = vistas[idx]
        actualizar_contraste(bool(sw_oscuro.value))
        tema_box.visible = (idx == 6)
        drawer.selected_index = idx
        page.run_task(page.close_drawer)
        page.update()

    def ver_datos(_e=None): cambiar_tab(1)
    def ver_rep(_e=None): cambiar_tab(2)
    def ver_hist(_e=None): cambiar_tab(4)
    def ver_ajustes(_e=None): cambiar_tab(5)

    sel_menu = [0]
    items_def = [
        (0, ft.Icons.HOME, "Inicio"),
        (1, ft.Icons.ADD_CIRCLE_OUTLINE, "Nuevo Cálculo Eléctrico"),
        (2, ft.Icons.DESCRIPTION, "Reporte y PDF"),
        (3, ft.Icons.ELECTRICAL_SERVICES, "Acometida y Tierra"),
        (4, ft.Icons.TUNE, "Tubería y Balanceo"),
        (5, ft.Icons.HISTORY, "Historial"),
        (6, ft.Icons.SETTINGS, "Ajustes"),
        (7, ft.Icons.INFO_OUTLINE, "Acerca de"),
    ]
    menu_col = ft.Column(spacing=2)

    def cerrar_drawer(_e=None):
        overlay_drawer.visible = False
        panel_drawer.left = -290
        _sync_back_stack()
        page.update()

    def abrir_drawer(_e=None):
        render_menu()
        overlay_drawer.visible = True
        panel_drawer.left = 0
        _sync_back_stack()
        page.update()

    def _sync_back_stack():
        abierto = bool(overlay_drawer.visible)
        en_subvista = (sel_menu[0] != 0)
        if abierto or en_subvista:
            if len(page.views) == 1:
                page.views[0].controls.clear()
                page.views.append(ft.View(route="/sub", controls=[raiz_ui], padding=0))
        else:
            if len(page.views) > 1:
                page.views.pop()
                page.views[0].controls = [raiz_ui]

    def _on_view_pop(e):
        if overlay_drawer.visible:
            cerrar_drawer()
            page.update()
            return
        if sel_menu[0] != 0:
            elegir_opcion(0)
            return

    page.on_view_pop = _on_view_pop

    def elegir_opcion(idx):
        sel_menu[0] = idx
        if idx == 1: limpiar_campos_solo()
        if idx == 2: refrescar_lista_pdfs()
        if idx == 5: refrescar_hist()
        vista_actual.content = vistas[idx]
        actualizar_contraste(bool(sw_oscuro.value))
        tema_box.visible = (idx == 6)
        cerrar_drawer()
        _sync_back_stack()

    def ver_datos(_e=None): elegir_opcion(1)
    def ver_rep(_e=None): elegir_opcion(2)
    def ver_hist(_e=None): elegir_opcion(5)
    def ver_ajustes(_e=None): elegir_opcion(6)

    def render_menu():
        osc = bool(sw_oscuro.value)
        panel_drawer.bgcolor = "#1E293B" if osc else "#FFFFFF"
        txt_col = "#FFFFFF" if osc else "#0F172A"
        act_bg = "#334155" if osc else "#E2E8F0"
        ico_col = "#F87171" if osc else "#DC2626"
        ico_inact = "#94A3B8" if osc else "#475569"
        menu_col.controls = []
        for idx, ic, lbl in items_def:
            activo = (sel_menu[0] == idx)
            menu_col.controls.append(
                ft.Container(
                    bgcolor=act_bg if activo else "transparent",
                    padding=ft.Padding(14, 11, 14, 11),
                    border_radius=8,
                    margin=ft.Margin(14, 2, 14, 2),
                    on_click=lambda _e, i=idx: elegir_opcion(i),
                    content=ft.Row([
                        ft.Icon(ic, color=ico_col if activo else ico_inact, size=22),
                        ft.Text(lbl, size=14, weight=ft.FontWeight.BOLD if activo else ft.FontWeight.W_500, color=txt_col),
                    ], spacing=12, alignment=ft.MainAxisAlignment.CENTER if idx == 0 else ft.MainAxisAlignment.START),
                )
            )
            if idx == 5:
                menu_col.controls.append(ft.Divider(height=12, color="#CBD5E1" if osc else "#E2E8F0"))

    overlay_drawer = ft.GestureDetector(
        visible=False,
        on_tap=cerrar_drawer,
        content=ft.Container(bgcolor="#80000000", expand=True),
    )

    panel_drawer = ft.Container(
        width=245,
        left=-290,
        top=0,
        bottom=0,
        bgcolor="#1E293B" if cfg.get("modo_oscuro") else "#FFFFFF",
        animate_position=200,
        content=ft.Column([
            ft.Container(
                width=245,
                bgcolor="#991B1B",
                padding=ft.Padding(14, 36, 16, 20),
                content=ft.Column([
                    ft.Image(src="/logo_vs.png", width=76, height=76, fit="contain"),
                    ft.Text("VOLTEC SERVICE", size=17, weight=ft.FontWeight.W_900, color="#FFFFFF", text_align=ft.TextAlign.CENTER),
                    ft.Text("INGENIERÍA Y CÁLCULOS ELÉCTRICOS", size=9, weight=ft.FontWeight.BOLD, color="#E2E8F0", text_align=ft.TextAlign.CENTER),
                    ft.Text(
                        spans=[
                            ft.TextSpan("Al servicio ", ft.TextStyle(color="#4ADE80", weight=ft.FontWeight.BOLD, size=11)),
                            ft.TextSpan("de nuestra ", ft.TextStyle(color="#FACC15", weight=ft.FontWeight.BOLD, size=11)),
                            ft.TextSpan("comunidad", ft.TextStyle(color="#FCA5A5", weight=ft.FontWeight.BOLD, size=11)),
                        ],
                        text_align=ft.TextAlign.CENTER,
                    ),
                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=4),
            ),
            ft.Container(height=6),
            menu_col,
        ], spacing=0, scroll=ft.ScrollMode.AUTO),
    )

    render_menu()

    tema_box = ft.Row([ft.Icon(ft.Icons.DARK_MODE, size=18, color="#94A3B8"), sw_oscuro], spacing=4, visible=False, vertical_alignment=ft.CrossAxisAlignment.CENTER)
    barra_sup = ft.Row([
        ft.Container(margin=ft.Margin(0, 0, 0, 0), content=ft.IconButton(icon=ft.Icons.MENU, icon_size=28, padding=0, icon_color="#DC2626", tooltip="Menú", on_click=abrir_drawer)),
        tema_box,
    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN, vertical_alignment=ft.CrossAxisAlignment.CENTER)

    actualizar_contraste(bool(cfg.get("modo_oscuro", False)))
    page.scroll = None
    cuerpo_scroll = ft.Container(padding=ft.Padding(16, 10, 16, 36), expand=True, content=ft.Column([barra_sup, vista_actual], scroll=ft.ScrollMode.AUTO, expand=True))
    page.padding = 0
    raiz_ui = ft.SafeArea(ft.Stack([cuerpo_scroll, overlay_drawer, panel_drawer], expand=True), expand=True)
    page.views[0].padding = 0
    page.add(raiz_ui)

ft.run(main, assets_dir="assets", view=ft.AppView.WEB_BROWSER, port=8552)
