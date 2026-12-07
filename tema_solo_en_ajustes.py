c = open("app_flet.py").read()

c = c.replace(
    'ft.Row([ft.Icon(ft.Icons.DARK_MODE, size=18, color="#94A3B8"), sw_oscuro], spacing=4, vertical_alignment=ft.CrossAxisAlignment.CENTER),',
    'tema_box,'
)
c = c.replace(
    '    barra_sup = ft.Row([',
    '    tema_box = ft.Row([ft.Icon(ft.Icons.DARK_MODE, size=18, color="#94A3B8"), sw_oscuro], spacing=4, visible=False, vertical_alignment=ft.CrossAxisAlignment.CENTER)\n    barra_sup = ft.Row(['
)
c = c.replace(
    '        vista_actual.content = vistas[idx]',
    '        vista_actual.content = vistas[idx]\n        tema_box.visible = (idx == 5)'
)

open("app_flet.py", "w").write(c)
print("MODO OSCURO SOLO EN AJUSTES (ARRIBA DERECHA) OK")
