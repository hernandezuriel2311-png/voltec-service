c = open("app_flet.py").read()
inicio = c.index("    encabezado = ft.Row([")
fin = c.index("    nav = ft.Row([")
nuevo = '''    encabezado = ft.Stack([
        ft.Container(
            height=48,
            alignment=ft.Alignment(0, 0),
            content=ft.Text("VOLTEC SERVICE", size=22, weight=ft.FontWeight.W_900, color="#DC2626"),
        ),
        ft.Row([
            ft.IconButton(icon=ft.Icons.HISTORY, tooltip="Historial", on_click=ver_hist),
            ft.IconButton(icon=ft.Icons.SETTINGS, tooltip="Ajustes", on_click=ver_ajustes),
        ], alignment=ft.MainAxisAlignment.END, spacing=0),
    ])
'''
open("app_flet.py", "w").write(c[:inicio] + nuevo + c[fin:])
print("TITULO CENTRADO OK")
