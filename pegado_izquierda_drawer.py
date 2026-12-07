c = open("app_flet.py").read()

c = c.replace("page.padding = 12", "page.padding = 0")
c = c.replace("margin=ft.Margin(10, 2, 10, 2),", "margin=ft.Margin(0, 2, 8, 2),")
c = c.replace("padding=ft.Padding(16, 12, 16, 12),", "padding=ft.Padding(12, 12, 12, 12),")
c = c.replace("padding=ft.Padding(20, 42, 20, 22),", "padding=ft.Padding(14, 36, 16, 20),")
c = c.replace("    page.add(ft.Stack([cuerpo_scroll, overlay_drawer, panel_drawer], expand=True))", "    page.padding = 0\n    page.add(ft.Stack([cuerpo_scroll, overlay_drawer, panel_drawer], expand=True))")

open("app_flet.py", "w").write(c)
print("MENU PEGADO A LA IZQUIERDA SIN MARGENES OK")
