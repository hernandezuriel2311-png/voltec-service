c = open("app_flet.py").read()
c = c.replace(
    "        if idx == 1 and sel_menu[0] == 1: limpiar_click()",
    "        if idx == 1: limpiar_campos_solo()"
)
c = c.replace(
    "    def limpiar_click(_e=None):",
    '''    def limpiar_campos_solo():
        editando_id[0] = None; solo_viendo[0] = False
        for k in (txt_cliente, txt_direccion, txt_telefono, txt_lum, txt_tomas_120, txt_doble_via, txt_placas_doble, txt_placas_mixtas, txt_tomas_220, txt_cant_bombas, txt_bomba_hp, txt_cant_aires, txt_acometida, txt_metros_cable, txt_tecnoducto, txt_cajas_reg):
            k.value = ""
        sw_ppal.value = False; tierra_rem.value = False; refrescar()

    def limpiar_click(_e=None):'''
)
open("app_flet.py", "w").write(c)
print("BUCLE RECURSION CORREGIDO OK")
