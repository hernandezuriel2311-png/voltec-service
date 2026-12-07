c = open("app_flet.py").read()
c = c.replace(
    "        def rec(ctrl):",
    "        def rec(ctrl):\n            if isinstance(ctrl, ft.Card): return"
)
c = c.replace(
    '    def cambiar_tema(_e=None):\n        osc = bool(sw_oscuro.value)\n        page.bgcolor = "#0F172A" if osc else "#F8FAFC"\n        guardar_config({"modo_oscuro": osc})\n        actualizar_contraste(bool(cfg.get("modo_oscuro", False)))',
    '    def cambiar_tema(_e=None):\n        osc = bool(sw_oscuro.value)\n        page.bgcolor = "#0F172A" if osc else "#F8FAFC"\n        guardar_config({"modo_oscuro": osc})\n        actualizar_contraste(osc)'
)
open("app_flet.py", "w").write(c)
print("FROZEN CONTROLS CORREGIDO OK")
