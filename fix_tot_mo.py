t = open("main.py").read()
t = t.replace("    c4 = [", "    tot_mo = (lum*p_lum) + (tomas_120*p_toma) + (doble_via*p_dv) + (tomas_220*p_t220) + (cant_b*p_bomba) + (cant_a*p_aire) + ((p_doble+p_mix)*5.0)\n    c4 = [")
open("main.py", "w").write(t)
print("TOT_MO DEFINIDO OK")
