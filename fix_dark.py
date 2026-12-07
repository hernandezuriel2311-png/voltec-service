with open("app_flet.py", "r") as f:
    c = f.read()

old = '    sw_oscuro = ft.Switch(label="Modo Oscuro", value=bool(cfg.get("modo_oscuro", False)))'
new = '''    def cambiar_tema(_e=None):
        osc = bool(sw_oscuro.value)
        page.theme_mode = ft.ThemeMode.DARK if osc else ft.ThemeMode.LIGHT
        page.bgcolor = "#0F172A" if osc else "#F8FAFC"
        guardar_config({"modo_oscuro": osc})
        page.update()
    sw_oscuro = ft.Switch(label="Modo Oscuro", value=bool(cfg.get("modo_oscuro", False)), on_change=cambiar_tema)'''

c = c.replace(old, new)
with open("app_flet.py", "w") as f:
    f.write(c)
print("MODO OSCURO INSTANTANEO OK")
