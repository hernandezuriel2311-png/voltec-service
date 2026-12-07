c = open("app_flet.py").read()

c = c.replace('        sw_oscuro,\n', '')
c = c.replace('    sw_oscuro = ft.Switch(label="Modo Oscuro",', '    sw_oscuro = ft.Switch(label="Oscuro",')

viejo_barra = '''    barra_sup = ft.Row([
        ft.Container(margin=ft.Margin(-8, 0, 0, 0), content=ft.IconButton(icon=ft.Icons.MENU, icon_size=28, padding=0, icon_color="#DC2626", tooltip="Menú", on_click=abrir_drawer)),
    ], alignment=ft.MainAxisAlignment.START)'''

nuevo_barra = '''    barra_sup = ft.Row([
        ft.Container(margin=ft.Margin(-8, 0, 0, 0), content=ft.IconButton(icon=ft.Icons.MENU, icon_size=28, padding=0, icon_color="#DC2626", tooltip="Menú", on_click=abrir_drawer)),
        ft.Row([ft.Icon(ft.Icons.DARK_MODE, size=18, color="#94A3B8"), sw_oscuro], spacing=4, vertical_alignment=ft.CrossAxisAlignment.CENTER),
    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN, vertical_alignment=ft.CrossAxisAlignment.CENTER)'''

open("app_flet.py", "w").write(c.replace(viejo_barra, nuevo_barra))
print("MODO OSCURO EN ESQUINA SUPERIOR DERECHA OK")
