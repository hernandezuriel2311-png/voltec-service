with open("app_flet.py", "r") as f:
    c = f.read()

c = c.replace(
    'link_wa = "https://whatsapp.com" + quote(texto)',
    'link_wa = "https://whatsapp.com" + quote(texto)'
)
c = c.replace(
    'ft.Button("Abrir WhatsApp", url=link_wa, expand=True),',
    'ft.Button("Abrir WhatsApp", on_click=lambda _e, u=link_wa: page.run_task(ft.UrlLauncher().launch_url, u), expand=True),'
)

with open("app_flet.py", "w") as f:
    f.write(c)
print("URLLAUNCHER WHATSAPP LISTO")
