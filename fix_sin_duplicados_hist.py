c = open("app_flet.py").read()

c = c.replace(
    "    ult_acometida_lns = []",
    "    ult_acometida_lns = []\n    editando_id = [None]\n    solo_viendo = [False]"
)

c = c.replace(
    "    def cargar_item_hist(d, ir_reporte=False):",
    "    def cargar_item_hist(d, ir_reporte=False, iid=None):\n        editando_id[0] = None if ir_reporte else iid\n        solo_viendo[0] = ir_reporte"
)

c = c.replace(
    "calcular_click()",
    "calcular_click(); solo_viendo[0] = False"
)

c = c.replace(
    '        guardar_en_historial(datos, res.get("total_mo", 0.0))',
    '''        if not solo_viendo[0]:
            if editando_id[0] is not None:
                borrar_de_historial(editando_id[0])
                editando_id[0] = None
            guardar_en_historial(datos, res.get("total_mo", 0.0))'''
)

c = c.replace(
    'cargar_item_hist(dc, True)',
    'cargar_item_hist(dc, True, iid)'
)
c = c.replace(
    'cargar_item_hist(dc, False)',
    'cargar_item_hist(dc, False, iid)'
)
c = c.replace(
    '    def limpiar_click(_e=None):',
    '    def limpiar_click(_e=None):\n        editando_id[0] = None\n        solo_viendo[0] = False'
)

open("app_flet.py", "w").write(c)
print("HISTORIAL SIN DUPLICADOS (VER vs MODIFICAR) OK")
