with open("pdf_reporte.py", "r") as f:
    c = f.read()

c = "from config_voltec import leer_config\n" + c
c = c.replace(
    '    asunto = (membrete.get("asunto") or "PRESUPUESTO DE INSTALACIÓN ELÉCTRICA").strip()',
    '    _cfg = leer_config()\n    asunto = (_cfg.get("asunto_pdf") or membrete.get("asunto") or "PRESUPUESTO DE INSTALACIÓN ELÉCTRICA").strip()'
)
c = c.replace("Usulután, El Salvador", "{_cfg.get('empresa_ciudad', 'Usulután, El Salvador')}")
c = c.replace("Tel. +503 0000-0000", "{_cfg.get('empresa_tel', 'Tel. +503 0000-0000')}")
c = c.replace("contacto@voltecservice.sv", "{_cfg.get('empresa_correo', 'contacto@voltecservice.sv')}")

with open("pdf_reporte.py", "w") as f:
    f.write(c)
print("PDF CONECTADO A AJUSTES OK")
