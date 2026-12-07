c = open("app_flet.py").read()
c = c.replace(
    'elif isinstance(ctrl, ft.TextField): ctrl.text_style = st_act',
    'elif isinstance(ctrl, (ft.TextField, ft.Dropdown)): ctrl.text_style = st_act'
)
c = c.replace(
    'sp_cal = ft.Dropdown(',
    'sp_cal = ft.Dropdown(text_style=ft.TextStyle(color="#FFFFFF" if cfg.get("modo_oscuro") else "#0F172A", weight=ft.FontWeight.BOLD),'
)
open("app_flet.py", "w").write(c)
print("DROPDOWN EN BLANCO NEGRITA OK")
