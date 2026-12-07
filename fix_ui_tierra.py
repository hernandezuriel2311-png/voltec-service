c = open("app_flet.py").read()

c = c.replace('label="Comercial / Sensible (<= 5 Ω)"', 'label="Comercial (<= 5 Ω)"')
c = c.replace(
    '        page.update()',
    '        page.update()\n        try: page.scroll_to(offset=9999, duration=300)\n        except Exception: pass'
)

open("app_flet.py", "w").write(c)
print("TEXTO COMERCIAL Y SCROLL RESULTADO OK")
