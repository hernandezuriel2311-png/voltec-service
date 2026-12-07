with open("app_flet.py", "r") as f:
    c = f.read()

inicio = c.index("    def aviso(tit, msg):")
fin = c.index("    def calcular_click(_e=None):")

nuevo = '''    def aviso(tit, msg):
        sb = ft.SnackBar(content=ft.Text(f"{tit}: {msg}"), open=True, duration=5000)
        page.overlay.append(sb)
        page.update()

'''

with open("app_flet.py", "w") as f:
    f.write(c[:inicio] + nuevo + c[fin:])
print("AVISO SNACKBAR ACTIVADO OK")
