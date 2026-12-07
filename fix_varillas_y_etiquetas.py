s = open("subpanel.py").read()
s = s.replace(
    "    while (r_1var / varillas) * 1.15 > ohm_meta and varillas < 8:",
    "    factor_terreno = 0.55 if rho >= 250 else 1.0\n    while ((r_1var * factor_terreno) / varillas) * (1.0 if varillas == 1 else 1.15) > ohm_meta and varillas < 6:"
)
open("subpanel.py", "w").write(s)

a = open("app_flet.py").read()
a = a.replace('label="Residencial (<= 25 Ω)"', 'label="Casa <= 25 Ω"')
a = a.replace('label="Comercial (<= 10 Ω)"', 'label="Comercial <= 10 Ω"')
a = a.replace('label="Equipos Sensibles (<= 5 Ω)"', 'label="Sensible <= 5 Ω"')
a = a.replace('label="Subpanel"', 'label="Acometida"')
open("app_flet.py", "w").write(a)
print("VARILLAS REALISTAS Y ETIQUETAS OK")
