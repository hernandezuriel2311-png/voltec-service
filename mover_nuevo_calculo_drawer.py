c = open("app_flet.py").read()

c = c.replace('            ft.Container(height=16),\n            ft.Button("NUEVO CÁLCULO ELÉCTRICO", on_click=lambda _e: cambiar_tab(1), width=260),\n', '')
c = c.replace('(1, ft.Icons.EDIT_NOTE, "Datos del Proyecto"),', '(1, ft.Icons.ADD_CIRCLE_OUTLINE, "Nuevo Cálculo Eléctrico"),')
c = c.replace('        if idx == 4: refrescar_hist()', '        if idx == 1 and sel_menu[0] == 1: limpiar_click()\n        if idx == 4: refrescar_hist()')

open("app_flet.py", "w").write(c)
print("NUEVO CALCULO MOVIDO AL MENU LATERAL OK")
