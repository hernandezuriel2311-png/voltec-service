c = open("app_flet.py").read()

c = c.replace("width=280,", "width=245,")
c = c.replace("margin=ft.Margin(0, 2, 8, 2),", "margin=ft.Margin(14, 2, 14, 2),")
c = c.replace("padding=ft.Padding(12, 12, 12, 12),", "padding=ft.Padding(14, 11, 14, 11),")
c = c.replace("spacing=16),", "spacing=12),")
c = c.replace("size=15,", "size=14,")

open("app_flet.py", "w").write(c)
print("MENU MAS ESTRECHO (245PX) Y CENTRADO OK")
