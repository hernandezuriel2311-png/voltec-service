c = open("app_flet.py").read()

viejo = '            ft.Text("INGENIERÍA Y CÁLCULOS ELÉCTRICOS", size=12, weight=ft.FontWeight.BOLD, color="#94A3B8", text_align=ft.TextAlign.CENTER),'
nuevo = '''            ft.Text("INGENIERÍA Y CÁLCULOS ELÉCTRICOS", size=12, weight=ft.FontWeight.BOLD, color="#94A3B8", text_align=ft.TextAlign.CENTER),
            ft.Text(
                spans=[
                    ft.TextSpan("Al servicio ", ft.TextStyle(color="#22C55E", weight=ft.FontWeight.BOLD, size=14)),
                    ft.TextSpan("de nuestra ", ft.TextStyle(color="#FACC15", weight=ft.FontWeight.BOLD, size=14)),
                    ft.TextSpan("comunidad", ft.TextStyle(color="#EF4444", weight=ft.FontWeight.BOLD, size=14)),
                ],
                text_align=ft.TextAlign.CENTER,
            ),'''

open("app_flet.py", "w").write(c.replace(viejo, nuevo))
print("LEMA TRICOLOR AGREGADO OK")
