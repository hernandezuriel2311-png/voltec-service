c = open("app_flet.py").read()

c = c.replace(
    'color="#FFFFFF" if sw_oscuro.value else "#0F172A"',
    'color="#0F172A"'
).replace(
    'weight=ft.FontWeight.BOLD, size=14, color="#0F172A"',
    'weight=ft.FontWeight.W_900, size=15, color="#0F172A"'
).replace(
    'color="#CBD5E1" if sw_oscuro.value else "#334155"',
    'color="#334155"'
)

open("app_flet.py", "w").write(c)
print("TEXTO NEGRO NEGRITA EN TARJETAS OK")
