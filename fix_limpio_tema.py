lines = open("app_flet.py").readlines()
out = [l for l in lines if not any(k in l for k in ["aplicar_colores_tema", "body_large", "body_medium", "body_small", "title_medium", "label_large", "txt_c =", "text_theme=", "osc = page.theme_mode"])]
open("app_flet.py", "w").writelines(out)
print("LIMPIO OK")
