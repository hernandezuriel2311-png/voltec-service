c = open("app_flet.py").read()

c = c.replace(
    'ft.Text(f"{it[\'cliente\']} — ${it[\'total\']:,.2f}", weight=ft.FontWeight.BOLD, size=14, color="#0F172A"),',
    'ft.Text(f"{it[\'cliente\']} — ${it[\'total\']:,.2f}", weight=ft.FontWeight.BOLD, size=14, color="#FFFFFF" if sw_oscuro.value else "#0F172A"),'
)
c = c.replace(
    'ft.Text(f"Fecha: {it[\'fecha\']} | {it[\'datos\'].get(\'voltaje\', \'120\')}V", size=12, color="#334155"),',
    'ft.Text(f"Fecha: {it[\'fecha\']} | {it[\'datos\'].get(\'voltaje\', \'120\')}V", size=12, color="#CBD5E1" if sw_oscuro.value else "#334155"),'
)

open("app_flet.py", "w").write(c)
print("COLORES DE HISTORIAL (BLANCO NOCHE / NEGRO DIA) OK")
