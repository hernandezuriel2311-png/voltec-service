c = open("app_flet.py").read()
st = 'ft.TextStyle(color="#FFFFFF" if cfg.get("modo_oscuro") else "#0F172A", weight=ft.FontWeight.BOLD)'
col = 'color="#FFFFFF" if cfg.get("modo_oscuro") else "#0F172A"'

c = c.replace('ft.Radio(value=', f'ft.Radio(label_style={st}, value=')
c = c.replace('ft.Switch(label=', f'ft.Switch(label_style={st}, label=')
c = c.replace('ft.Checkbox(label=', f'ft.Checkbox(label_style={st}, label=')
c = c.replace('ft.Text("Tipo de obra",', f'ft.Text("Tipo de obra", {col},')
c = c.replace('ft.Text("Sistema de voltaje",', f'ft.Text("Sistema de voltaje", {col},')
c = c.replace('ft.Text("AJUSTES DE VOLTEC SERVICE",', f'ft.Text("AJUSTES DE VOLTEC SERVICE", {col},')
c = c.replace('ft.Text("Datos de contacto en PDF",', f'ft.Text("Datos de contacto en PDF", {col},')
c = c.replace('ft.Text("Tarifas predeterminadas ($)",', f'ft.Text("Tarifas predeterminadas ($)", {col},')
c = c.replace('ft.Text("COTIZACIONES GUARDADAS",', f'ft.Text("COTIZACIONES GUARDADAS", {col},')

open("app_flet.py", "w").write(c)
print("BLANCO NEGRITA APLICADO OK")
