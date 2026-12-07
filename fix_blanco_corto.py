c = open("app_flet.py").read()
st = 'ft.TextStyle(color="#FFFFFF" if cfg.get("modo_oscuro") else "#0F172A", weight=ft.FontWeight.BOLD)'
c = c.replace('border_radius=8, expand=True)', f'text_style={st}, border_radius=8, expand=True)')
c = c.replace('page.theme = ft.Theme(color_scheme_seed="#1E3A8A")', f'page.theme = ft.Theme(color_scheme_seed="#1E3A8A", text_theme=ft.TextTheme(body_medium={st}, body_large={st}, title_medium={st}))')
open("app_flet.py", "w").write(c)
print("BLANCO NEGRITA OK")
