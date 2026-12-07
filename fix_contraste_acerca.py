c = open("app_flet.py").read()

c = c.replace(
    'for v in (v_datos, v_rep, v_subpanel, v_hist, v_ajustes): rec(v)',
    'for v in (v_datos, v_rep, v_subpanel, v_hist, v_ajustes, v_acerca): rec(v)'
)
c = c.replace(
    '        vista_actual.content = vistas[idx]',
    '        vista_actual.content = vistas[idx]\n        actualizar_contraste(bool(sw_oscuro.value))'
)

open("app_flet.py", "w").write(c)
print("CONTRASTE BLANCO/NEGRO EN ACERCA DE OK")
