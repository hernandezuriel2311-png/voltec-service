c = open("app_flet.py").read()

viejo = '''    def calc_sp_click(_e=None):
        ok, lns = calcular_subpanel(sp_dist.value, sp_carga.value, sp_unidad.value, sp_volt.value, "AUTO")'''

nuevo = '''    def calc_sp_click(_e=None):
        try:
            _v_c = float(sp_carga.value or 0)
            _v_v = float(sp_volt.value or 120)
            if _v_c > 0:
                _amp_eq = _v_c if sp_unidad.value == "A" else (_v_c / _v_v)
                pt_amp.value = f"{_amp_eq:g}"
        except Exception:
            pass
        ok, lns = calcular_subpanel(sp_dist.value, sp_carga.value, sp_unidad.value, sp_volt.value, "AUTO")'''

open("app_flet.py", "w").write(c.replace(viejo, nuevo))
print("SINCRONIZACION DE AMPERIOS CON PUESTA A TIERRA OK")
