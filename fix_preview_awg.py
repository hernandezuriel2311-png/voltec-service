with open("app_flet.py", "r") as f:
    c = f.read()

c = c.replace("Circ. Lum (15A):", "Circ. Lum (15A | #14 AWG):")
c = c.replace("Circ. Tomas (20A):", "Circ. Tomas (20A | #12 AWG):")

with open("app_flet.py", "w") as f:
    f.write(c)
print("PREVIEW AWG OK")
