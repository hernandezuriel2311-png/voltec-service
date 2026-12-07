with open("main.py", "r") as f:
    code = f.read()

code = code.replace(
    'm_cable = _dec(datos.get("total_metros_cable"), "Metros cable")',
    'm_cable = _dec(datos.get("total_metros_cable"), "Metros cable")\n    m_tecno = _dec(datos.get("metros_tecnoducto"), "Metros tecnoducto")'
)
code = code.replace(
    'f"Cable estimado: {m_cable:.1f} m"',
    'f"Cable estimado: {m_cable:.1f} m | Tecnoducto: {m_tecno:.1f} m"'
)
with open("main.py", "w") as f:
    f.write(code)
print("MAIN TECNODUCTO OK")
