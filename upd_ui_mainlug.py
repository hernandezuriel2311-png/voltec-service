c = open("app_flet.py").read()

c = c.replace(
    'tierra_rem = ft.Checkbox(label="Incluir varilla y sistema de tierra en remodelación", value=False)',
    'tierra_rem = ft.Checkbox(label="Incluir varilla y sistema de tierra en remodelación", value=False)\n    sw_ppal = ft.Checkbox(label="Incluir Breaker Principal en caja térmica", value=False)'
)
c = c.replace('"tierra_remodelacion": tierra_rem.value,', '"tierra_remodelacion": tierra_rem.value, "con_breaker_principal": sw_ppal.value,')
c = c.replace('tierra_rem.value = bool(d.get("tierra_remodelacion", False))', 'tierra_rem.value = bool(d.get("tierra_remodelacion", False))\n        sw_ppal.value = bool(d.get("con_breaker_principal", False))')
c = c.replace('        tierra_rem,\n', '        sw_ppal,\n        tierra_rem,\n')

c = c.replace('pt_amp = campo("Breaker principal (Amperios)", ft.KeyboardType.NUMBER, "100", "100")', 'pt_amp = campo("Capacidad acometida / servicio (Amperios)", ft.KeyboardType.NUMBER, "100", "100")')

old_meta = '''    pt_meta = ft.RadioGroup(value="25", content=ft.Row([
        ft.Radio(value="25", label="Residencial (<= 25 Ω)"),
        ft.Radio(value="5", label="Comercial (<= 5 Ω)"),
    ], spacing=12, alignment=ft.MainAxisAlignment.CENTER))'''

new_meta = '''    pt_meta = ft.RadioGroup(value="25", content=ft.Column([
        ft.Row([ft.Radio(value="25", label="Residencial (<= 25 Ω)"), ft.Radio(value="10", label="Comercial (<= 10 Ω)")], spacing=8, alignment=ft.MainAxisAlignment.CENTER),
        ft.Row([ft.Radio(value="5", label="Equipos Sensibles (<= 5 Ω)")], alignment=ft.MainAxisAlignment.CENTER),
    ], spacing=4))'''

c = c.replace(old_meta, new_meta)
open("app_flet.py", "w").write(c)
print("UI ACTUALIZADA PARA EL SALVADOR OK")
