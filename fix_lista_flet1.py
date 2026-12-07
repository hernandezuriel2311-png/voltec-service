c = open("app_flet.py").read()
c = c.replace(
    "    def refrescar_hist():\n        lista_hist_col.controls.clear()",
    "    def refrescar_hist():\n        lista_hist_col.controls = []"
)
c = c.replace(
    "borrar_de_historial(xid), refrescar_hist()",
    "borrar_de_historial(xid), refrescar_hist(), page.update()"
)
open("app_flet.py", "w").write(c)
print("LISTA FLET 1.X CORREGIDA OK")
