s = open("subpanel.py").read()

viejo = '''    elegido = None
    for awg, amp_max, ohm_km in TABLA_AWG:
        vd = (2.0 * d * amp_nom * ohm_km) / 1000.0
        pct = (vd / v) * 100.0
        if calibre_sel == "AUTO":
            if amp_max >= amp_dis and pct <= 3.0:
                elegido = (awg, amp_max, vd, pct)
                break'''

nuevo = '''    elegido = None
    cal_por_amp = next((x[0] for x in TABLA_AWG if x[1] >= amp_dis), TABLA_AWG[-1][0])
    for awg, amp_max, ohm_km in TABLA_AWG:
        vd = (2.0 * d * amp_nom * ohm_km) / 1000.0
        pct = (vd / v) * 100.0
        if calibre_sel == "AUTO":
            if amp_max >= amp_dis and pct <= 3.0:
                elegido = (awg, amp_max, vd, pct)
                break'''

s = s.replace(viejo, nuevo)
s = s.replace(
    'f"Cable alimentador: {awg} Cobre THHN (Cap. {amp_max} A)",',
    'f"Cable alimentador: {awg} Cobre THHN (Cap. {amp_max} A)" + (f" [Subido desde {cal_por_amp} por caída > 3%]" if awg != cal_por_amp else ""),'
)

open("subpanel.py", "w").write(s)
print("MOTIVO DE CALIBRE AGREGADO OK")
