with open("app_flet.py", "r") as f:
    c = f.read()

c = c.replace(
    'from historial import cargar_historial, guardar_en_historial, borrar_de_historial',
    'from historial import cargar_historial, guardar_en_historial, borrar_de_historial\nfrom config_voltec import leer_config, guardar_config'
)
c = c.replace(
    '    page.title = "Voltec Service"',
    '''    cfg = leer_config()
    page.title = "Voltec Service"
    page.theme_mode = ft.ThemeMode.DARK if cfg.get("modo_oscuro") else ft.ThemeMode.LIGHT'''
)
c = c.replace(
    'page.bgcolor = "#F8FAFC"',
    'page.bgcolor = "#0F172A" if cfg.get("modo_oscuro") else "#F8FAFC"'
)
c = c.replace('campo("Precio x bajada luminaria ($)", ft.KeyboardType.NUMBER, "15")', 'campo("Precio x bajada luminaria ($)", ft.KeyboardType.NUMBER, cfg.get("p_lum", "15"))')
c = c.replace('campo("Precio x bajada toma 120V ($)", ft.KeyboardType.NUMBER, "18")', 'campo("Precio x bajada toma 120V ($)", ft.KeyboardType.NUMBER, cfg.get("p_toma", "18"))')
c = c.replace('campo("Precio punto doble vía ($)", ft.KeyboardType.NUMBER, "25")', 'campo("Precio punto doble vía ($)", ft.KeyboardType.NUMBER, cfg.get("p_dv", "25"))')
c = c.replace('campo("Precio toma 220V ($)", ft.KeyboardType.NUMBER, "25")', 'campo("Precio toma 220V ($)", ft.KeyboardType.NUMBER, cfg.get("p_t220", "25"))')
c = c.replace('campo("Precio instalación bomba ($)", ft.KeyboardType.NUMBER, "30")', 'campo("Precio instalación bomba ($)", ft.KeyboardType.NUMBER, cfg.get("p_bomba", "30"))')
c = c.replace('campo("Precio instalación aire A/C ($)", ft.KeyboardType.NUMBER, "30")', 'campo("Precio instalación aire A/C ($)", ft.KeyboardType.NUMBER, cfg.get("p_aire", "30"))')

with open("app_flet.py", "w") as f:
    f.write(c)
print("APP CFG-1 OK")
