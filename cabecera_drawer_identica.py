c = open("app_flet.py").read()

viejo = '''                content=ft.Column([
                    ft.Image(src="/logo_vs.png", width=68, height=68, fit="contain"),
                    ft.Text("Voltec Service", size=20, weight=ft.FontWeight.BOLD, color="#FFFFFF"),
                    ft.Text("Al servicio de nuestra comunidad", size=12, color="#FECACA"),
                ], spacing=6),'''

nuevo = '''                content=ft.Column([
                    ft.Image(src="/logo_vs.png", width=76, height=76, fit="contain"),
                    ft.Text("VOLTEC SERVICE", size=17, weight=ft.FontWeight.W_900, color="#FFFFFF", text_align=ft.TextAlign.CENTER),
                    ft.Text("INGENIERÍA Y CÁLCULOS ELÉCTRICOS", size=9, weight=ft.FontWeight.BOLD, color="#E2E8F0", text_align=ft.TextAlign.CENTER),
                    ft.Text(
                        spans=[
                            ft.TextSpan("Al servicio ", ft.TextStyle(color="#4ADE80", weight=ft.FontWeight.BOLD, size=11)),
                            ft.TextSpan("de nuestra ", ft.TextStyle(color="#FACC15", weight=ft.FontWeight.BOLD, size=11)),
                            ft.TextSpan("comunidad", ft.TextStyle(color="#FCA5A5", weight=ft.FontWeight.BOLD, size=11)),
                        ],
                        text_align=ft.TextAlign.CENTER,
                    ),
                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=4),'''

open("app_flet.py", "w").write(c.replace(viejo, nuevo))
print("CABECERA MENU LATERAL IDENTICA A PORTADA OK")
