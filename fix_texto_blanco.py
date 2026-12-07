with open("app_flet.py", "r") as f:
    c = f.read()

c = c.replace(
    '    page.theme = ft.Theme(color_scheme_seed="#1E3A8A")',
    '''    def aplicar_colores_tema():
        osc = page.theme_mode == ft.ThemeMode.DARK
        txt_c = "#FFFFFF" if osc else "#0F172A"
        page.bgcolor = "#0F172A" if osc else "#F8FAFC"
        page.theme = ft.Theme(
            color_scheme_seed="#1E3A8A",
            text_theme=ft.TextTheme(
                body_large=ft.TextStyle(color=txt_c, weight=ft.FontWeight.BOLD),
                body_medium=ft.TextStyle(color=txt_c, weight=ft.FontWeight.BOLD),
                body_small=ft.TextStyle(color=txt_c, weight=ft.FontWeight.BOLD),
                title_medium=ft.TextStyle(color=txt_c, weight=ft.FontWeight.BOLD),
                label_large=ft.TextStyle(color=txt_c, weight=ft.FontWeight.BOLD),
            ),
        )
    aplicar_colores_tema()'''
)

c = c.replace(
    '        page.bgcolor = "#0F172A" if osc else "#F8FAFC"',
    '        aplicar_colores_tema()'
)

c = c.replace(
    'return ft.TextField(label=lbl, keyboard_type=kb, hint_text=hint, value=val, border_radius=8, expand=True)',
    'return ft.TextField(label=lbl, keyboard_type=kb, hint_text=hint, value=val, text_style=ft.TextStyle(color="#FFFFFF" if cfg.get("modo_oscuro") else "#0F172A", weight=ft.FontWeight.BOLD), border_radius=8, expand=True)'
)

with open("app_flet.py", "w") as f:
    f.write(c)
print("LETRAS BLANCO NEGRITA MODO OSCURO OK")
