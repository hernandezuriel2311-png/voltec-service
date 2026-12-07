s = open("subpanel.py").read()

s = s.replace("amp_dis = max(100.0, amp_nom * 1.25)", "amp_dis = amp_nom * 1.25")
s = s.replace("brk_alim = next((b for b in (100, 125, 150, 175, 200) if b >= amp_dis), 200)", "brk_alim = next((b for b in (20, 30, 40, 50, 60, 70, 80, 100, 125, 150, 175, 200) if b >= amp_dis), 200)")
s = s.replace('Servicio mínimo: {amp_dis:.0f} A (Estándar 100 A)', 'Diseño (x1.25): {amp_dis:.2f} A')
s = s.replace('"4 hilos (2 Fases + Neutro aislado + Tierra física)" if v == 240 else "3 hilos (1 Fase + Neutro + Tierra física)"', '"3 hilos de acometida (2 Fases + 1 Neutro) + Tierra física en tablero" if v == 240 else "2 hilos de acometida (1 Fase + 1 Neutro) + Tierra física en tablero"')
s = s.replace('metros_tot = d * (4 if v == 240 else 3)', 'metros_tot = d * (3 if v == 240 else 2)')
s = s.replace('"Requisito técnico: Separar barra de neutro (aislada) y barra de tierra en el panel principal."', '"Nota técnica: En el panel principal se une neutro con tierra física (puente principal)."')

open("subpanel.py", "w").write(s)

a = open("app_flet.py").read().replace('label="Acometida"', 'label="Panel"')
open("app_flet.py", "w").write(a)
print("CALIBRE REAL, HILOS DE PANEL PRINCIPAL Y ETIQUETA PANEL OK")
