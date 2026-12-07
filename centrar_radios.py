c = open("app_flet.py").read()
col = 'color="#FFFFFF" if cfg.get("modo_oscuro") else "#0F172A"'
c = c.replace(f'ft.Text("Tipo de obra", {col}, weight=ft.FontWeight.BOLD)', f'ft.Row([ft.Text("Tipo de obra", {col}, weight=ft.FontWeight.BOLD)], alignment=ft.MainAxisAlignment.CENTER)')
c = c.replace(f'ft.Text("Sistema de voltaje", {col}, weight=ft.FontWeight.BOLD)', f'ft.Row([ft.Text("Sistema de voltaje", {col}, weight=ft.FontWeight.BOLD)], alignment=ft.MainAxisAlignment.CENTER)')
c = c.replace('ft.Row([ft.Radio(', 'ft.Row([ft.Radio(')
c = c.replace(')], spacing=16)', ')], spacing=16, alignment=ft.MainAxisAlignment.CENTER)')
open("app_flet.py", "w").write(c)
print("CENTRADO OK")
