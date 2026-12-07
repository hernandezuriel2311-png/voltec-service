c = open("app_flet.py").read()

c = c.replace(
    '        page.bgcolor = "#0F172A" if osc else "#F8FAFC"',
    '        page.bgcolor = "#0F172A" if osc else "#F8FAFC"\n        vista_actual.bgcolor = page.bgcolor'
)
c = c.replace(
    '    def cambiar_tema(_e=None):\n        osc = bool(sw_oscuro.value)',
    '    def cambiar_tema(_e=None):\n        osc = bool(sw_oscuro.value)\n        page.bgcolor = "#0F172A" if osc else "#F8FAFC"'
)

open("app_flet.py", "w").write(c)
print("FONDO OSCURO/CLARO SINCRONIZADO OK")
