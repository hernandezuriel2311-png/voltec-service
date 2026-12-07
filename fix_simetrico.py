with open("main.py", "r") as f:
    c = f.read()

old = '    c_lum = max(math.ceil(lum / 10.0), math.ceil(w_lum / 1440.0)) if lum > 0 else 0\n    c_t120 = max(math.ceil(tomas_120 / 8.0), math.ceil(w_t120 / CAP_CIRC_TOMAS_20A_80PCT)) if tomas_120 > 0 else 0'
new = '''    c_lum = max(math.ceil(lum / 10.0), math.ceil(w_lum / 1440.0)) if lum > 0 else 0
    c_t120 = max(math.ceil(tomas_120 / 8.0), math.ceil(w_t120 / CAP_CIRC_TOMAS_20A_80PCT)) if tomas_120 > 0 else 0
    if voltaje == 240.0:
        if lum >= 2 and c_lum % 2 != 0: c_lum += 1
        if tomas_120 >= 2 and c_t120 % 2 != 0: c_t120 += 1'''

c = c.replace(old, new)
with open("main.py", "w") as f:
    f.write(c)
print("REPARTO PAR 240V OK")
