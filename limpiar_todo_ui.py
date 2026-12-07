import glob

with open("app_flet.py", "r") as f:
    c = f.read()

c = c.replace('page.bgcolor = "#DC2626"', 'page.bgcolor = "#F8FAFC"')
if "barra_sup = ft.Container(" in c:
    inicio = c.index("    barra_sup = ft.Container(")
    fin = c.index("ft.run(main,")
    c = c[:inicio] + '    page.add(ft.Text("VOLTEC SERVICE", size=20, weight=ft.FontWeight.BOLD, color="#DC2626"), nav, vista_actual)\n\n' + c[fin:]

with open("app_flet.py", "w") as f:
    f.write(c)

for html in glob.glob("/data/data/com.termux/files/usr/lib/**/flet_web/**/index.html", recursive=True):
    h = open(html).read()
    h = h.replace('<style>html,body{background-color:#DC2626 !important;}</style>', '')
    h = h.replace('content="#1E3A8A"', 'content="#1E3A8A"')
    open(html, "w").write(h)

print("INTERFAZ LIMPIA RESTAURADA OK")
