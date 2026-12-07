c = open("app_flet.py").read()

c = c.replace(
    '    def cambiar_tema(_e=None):',
    '''    def actualizar_contraste(osc):
        tc = "#FFFFFF" if osc else "#0F172A"
        st_act = ft.TextStyle(color=tc, weight=ft.FontWeight.BOLD)
        def rec(ctrl):
            if isinstance(ctrl, ft.Text) and ctrl.color != "#DC2626": ctrl.color = tc
            elif isinstance(ctrl, ft.TextField): ctrl.text_style = st_act
            elif isinstance(ctrl, (ft.Radio, ft.Checkbox)): ctrl.label_style = st_act
            elif isinstance(ctrl, ft.Switch): ctrl.label_text_style = st_act
            for attr in ("controls", "content"):
                h = getattr(ctrl, attr, None)
                if isinstance(h, list): [rec(x) for x in h]
                elif h is not None: rec(h)
        for v in (v_datos, v_rep, v_hist, v_ajustes): rec(v)

    def cambiar_tema(_e=None):'''
)
c = c.replace('        guardar_config({"modo_oscuro": osc})\n        page.update()', '        guardar_config({"modo_oscuro": osc})\n        actualizar_contraste(osc)\n        page.update()')
c = c.replace('    page.add(encabezado, nav, vista_actual)', '    actualizar_contraste(bool(cfg.get("modo_oscuro", False)))\n    page.add(encabezado, nav, vista_actual)')

open("app_flet.py", "w").write(c)
print("CONTRASTE AUTOMATICO CLARO/OSCURO OK")
