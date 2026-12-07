with open("app_flet.py", "r") as f:
    c = f.read()

inicio = c.index("    nav = ft.Row([")
nuevo = '''    sw_oscuro = ft.Switch(label="Modo Oscuro", value=bool(cfg.get("modo_oscuro", False)))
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
        ft.Text("AJUSTES DE VOLTEC SERVICE", weight=ft.FontWeight.BOLD, size=16),
        sw_oscuro,
        ft.Text("Datos de contacto en PDF", weight=ft.FontWeight.BOLD),
        cfg_tel, cfg_correo, cfg_ciudad, cfg_asunto,
        ft.Text("Tarifas predeterminadas ($)", weight=ft.FontWeight.BOLD),
        cfg_plum, cfg_ptoma, cfg_pdv, cfg_pt220, cfg_pbomba, cfg_paire,
        ft.Button("Guardar Ajustes", on_click=guardar_ajustes_click, expand=True),
    ], spacing=10, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)

    def ver_ajustes(_e=None): vista_actual.content = v_ajustes; page.update()
    encabezado = ft.Row([
        ft.Text("VOLTEC SERVICE", size=20, weight=ft.FontWeight.BOLD, color="#DC2626", expand=True),
        ft.IconButton(icon=ft.Icons.SETTINGS, tooltip="Ajustes", on_click=ver_ajustes),
    ])
    nav = ft.Row([
        ft.Button("1. DATOS", on_click=ver_datos, expand=True),
        ft.Button("2. REPORTE", on_click=ver_rep, expand=True),
        ft.Button("3. HISTORIAL", on_click=ver_hist, expand=True),
    ])
    page.add(encabezado, nav, vista_actual)

ft.run(main, assets_dir="assets", view=ft.AppView.WEB_BROWSER, port=8552)
'''

with open("app_flet.py", "w") as f:
    f.write(c[:inicio] + nuevo)
print("BOTON AJUSTES INSTALADO OK")
