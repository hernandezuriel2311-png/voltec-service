with open("app_flet.py", "r") as f:
    c = f.read()

c = c.replace('page.bgcolor = "#F8FAFC"', 'page.bgcolor = "#DC2626"')

viejo_add = '    page.add(ft.Text("VOLTEC SERVICE", size=20, weight=ft.FontWeight.BOLD, color="#DC2626"), nav, vista_actual)'
nuevo_add = '''    barra_sup = ft.Container(
        bgcolor="#1E3A8A",
        padding=12,
        border_radius=8,
        content=ft.Row([ft.Text("VOLTEC SERVICE", size=20, weight=ft.FontWeight.BOLD, color="#FFFFFF")], alignment=ft.MainAxisAlignment.CENTER),
    )
    cuerpo = ft.Container(bgcolor="#F8FAFC", padding=10, border_radius=8, content=ft.Column([nav, vista_actual], spacing=10))
    barra_inf = ft.Container(
        bgcolor="#DC2626",
        padding=8,
        border_radius=8,
        content=ft.Row([ft.Text("INGENIERÍA ELÉCTRICA • EL SALVADOR", size=11, weight=ft.FontWeight.BOLD, color="#FFFFFF")], alignment=ft.MainAxisAlignment.CENTER),
    )
    page.add(barra_sup, cuerpo, barra_inf)'''

c = c.replace(viejo_add, nuevo_add)
with open("app_flet.py", "w") as f:
    f.write(c)
print("MARCO SUPERIOR AZUL E INFERIOR ROJO OK")
