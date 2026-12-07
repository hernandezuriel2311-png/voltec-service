c = open("app_flet.py").read()

c = c.replace(
    '    def cambiar_tema(_e=None):',
    '''    def cambiar_tema(_e=None):
        osc = bool(sw_oscuro.value)
        page.bgcolor = "#0F172A" if osc else "#F8FAFC"
        page.theme_mode = ft.ThemeMode.DARK if osc else ft.ThemeMode.LIGHT
        guardar_config({"modo_oscuro": osc})
        actualizar_contraste(osc)
        page.update()
    def _cambiar_tema_old(_e=None):'''
)

open("app_flet.py", "w").write(c)
print("MODO NOCHE (BLANCO) Y MODO DIA (NEGRO) OK")
