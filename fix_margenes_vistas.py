c = open("app_flet.py").read()

c = c.replace(
    "    cuerpo_scroll = ft.Column([barra_sup, vista_actual], scroll=ft.ScrollMode.AUTO, expand=True)",
    "    cuerpo_scroll = ft.Container(padding=ft.Padding(16, 10, 16, 36), expand=True, content=ft.Column([barra_sup, vista_actual], scroll=ft.ScrollMode.AUTO, expand=True))"
)
c = c.replace(
    "    cuerpo_scroll = ft.Container(padding=12, expand=True,",
    "    cuerpo_scroll = ft.Container(padding=ft.Padding(16, 10, 16, 36), expand=True,"
)
c = c.replace(
    'ft.Row([ft.Radio(value="25", label="Casa <= 25 Ω"), ft.Radio(value="10", label="Comercial <= 10 Ω")], spacing=8',
    'ft.Row([ft.Radio(value="25", label="Casa <= 25 Ω"), ft.Radio(value="10", label="Comercial <= 10 Ω")], spacing=2'
)

open("app_flet.py", "w").write(c)
print("MARGENES DE PANTALLA Y BOTONES CORREGIDOS OK")
