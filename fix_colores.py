with open("app_flet.py", "r") as f:
    c = f.read()

# 1. Cambiar titulo VOLTEC SERVICE a rojo calido (#DC2626)
c = c.replace("color=ft.Colors.BLUE_900", 'color="#DC2626"')

# 2. Poner barra superior e inferior de Android en azul (#1E3A8A)
c = c.replace(
    'page.title = "Voltec Service"',
    'page.title = "Voltec Service"\n    page.theme = ft.Theme(color_scheme_seed="#1E3A8A")\n    page.bgcolor = "#F8FAFC"'
)

with open("app_flet.py", "w") as f:
    f.write(c)
print("COLORES ROJO CALIDO Y AZUL APLICADOS OK")
