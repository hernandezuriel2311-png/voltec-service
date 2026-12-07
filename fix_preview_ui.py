with open("app_flet.py", "r") as f:
    c = f.read()

c = c.replace(
    'txt_tomas_120 = campo("Total tomas 120V", ft.KeyboardType.NUMBER, "0")',
    'txt_tomas_120 = campo("Total tomas 120V", ft.KeyboardType.NUMBER, "0")\n    lbl_reparto_vivo = ft.Text("", size=12, color=ft.Colors.BLUE_900, weight=ft.FontWeight.W_500)'
)

old_ref = '    def refrescar(_e=None):'
new_ref = '''    def actualizar_preview(_e=None):
        import math
        try: l = max(0, int((txt_lum.value or "").strip() or "0"))
        except ValueError: l = 0
        try: t = max(0, int((txt_tomas_120.value or "").strip() or "0"))
        except ValueError: t = 0
        v240 = voltaje.value == "240"
        cl = max(math.ceil(l / 10.0), math.ceil((l * 60.0) / 1440.0)) if l > 0 else 0
        ct = max(math.ceil(t / 8.0), math.ceil((t * 180.0) / 1920.0)) if t > 0 else 0
        if v240:
            if l >= 2 and cl % 2 != 0: cl += 1
            if t >= 2 and ct % 2 != 0: ct += 1
        partes = []
        if cl > 0:
            p_l = [(l // cl) + (1 if i < (l % cl) else 0) for i in range(cl)]
            partes.append(f"• {cl} Circ. Lum (15A): " + ", ".join(f"C{i+1}={x}f ({x*60/1800*100:.0f}%)" for i, x in enumerate(p_l)))
        if ct > 0:
            p_t = [(t // ct) + (1 if i < (t % ct) else 0) for i in range(ct)]
            partes.append(f"• {ct} Circ. Tomas (20A): " + ", ".join(f"C{i+1}={x}t ({x*180/2400*100:.0f}%)" for i, x in enumerate(p_t)))
        lbl_reparto_vivo.value = "\\n".join(partes)
        page.update()

    txt_lum.on_change = actualizar_preview
    txt_tomas_120.on_change = actualizar_preview
    def refrescar(_e=None):'''

c = c.replace(old_ref, new_ref)
c = c.replace('        page.update()\n    tipo_obra.on_change', '        actualizar_preview()\n    tipo_obra.on_change')
c = c.replace('txt_lum, txt_tomas_120,', 'txt_lum, txt_tomas_120, lbl_reparto_vivo,')

with open("app_flet.py", "w") as f:
    f.write(c)
print("PREVIEW EN VIVO OK")
