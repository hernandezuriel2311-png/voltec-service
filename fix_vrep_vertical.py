c = open("app_flet.py").read()
c = c.replace("v_rep.controls[0].controls", "v_rep.controls")
c = c.replace(
    'if False:',
    'if "cuadros" in estado:'
)
c = c.replace(
    'ultimo_rep["cuadros"]',
    'estado["cuadros"]'
)
open("app_flet.py", "w").write(c)
print("TARJETAS EN VERTICAL Y PDF OK")
