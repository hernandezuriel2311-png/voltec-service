import math

CALIBRES_ACOMETIDA = [
    (30,  "10 AWG"), (40,  "8 AWG"), (55,  "6 AWG"), (70,  "4 AWG"),
    (95,  "2 AWG"), (125, "1/0 AWG"), (145, "2/0 AWG"), (175, "3/0 AWG"),
]

INFO_CABLE = {
    "14 AWG": {"mm2": 2.08}, "12 AWG": {"mm2": 3.31}, "10 AWG": {"mm2": 5.26},
    "8 AWG": {"mm2": 8.37}, "6 AWG": {"mm2": 13.30}, "4 AWG": {"mm2": 21.15},
    "2 AWG": {"mm2": 33.62}, "1/0 AWG": {"mm2": 53.49}, "2/0 AWG": {"mm2": 67.43},
    "3/0 AWG": {"mm2": 85.01},
}

CALIBRES_ORDEN = ["14 AWG", "12 AWG", "10 AWG", "8 AWG", "6 AWG", "4 AWG", "2 AWG", "1/0 AWG", "2/0 AWG", "3/0 AWG"]
BREAKERS_COMERCIALES = [15, 20, 30, 40, 50, 60, 70, 80, 100, 125, 150, 200]
RHO_COBRE = 1.724e-8

OPCIONES_BTU_AIRE = [
    "6,000 BTU", "9,000 BTU", "12,000 BTU", "18,000 BTU",
    "24,000 BTU", "36,000 BTU", "48,000 BTU", "60,000 BTU",
]
MAX_AIRES_SELECTOR = 12
WATTS_TOMA_120V = 180.0
CAP_CIRC_TOMAS_20A_80PCT = 1920.0
METROS_BAJADA_PUNTO = 2.5

PRECIO_TOMA_220_DEF = 25.0
PRECIO_DOBLE_VIA_DEF = 25.0
PRECIO_BAJADA_BOMBA = 30.0
PRECIO_BAJADA_AIRE = 30.0

MIN_FOCOS_DESCUENTO = 10
MIN_TOMAS_DESCUENTO = 10
PORCENTAJE_DESCUENTO = 0.10
LIMITE_W_120V_RECOMENDADO = 2400.0
LIMITE_A_120V_RECOMENDADO = 20.0
ASUNTO_MEMBRETE_FIJO = "Cotización"

def siguiente_breaker(amperios):
    if amperios <= 0:
        return 0
    req = amperios / 0.80
    return next((b for b in BREAKERS_COMERCIALES if b >= req), BREAKERS_COMERCIALES[-1])

def calibre_por_carga_y_caida(amperios, distancia_m, voltaje, minimo_awg="14 AWG", caida_max_pct=3.0):
    if amperios <= 0:
        return "N/A", 0.0
    req = amperios / 0.80
    idx_min = CALIBRES_ORDEN.index(minimo_awg)
    awg_amp = CALIBRES_ORDEN[-1]
    for amp_max, awg in CALIBRES_ACOMETIDA:
        if amp_max >= req and CALIBRES_ORDEN.index(awg) >= idx_min:
            awg_amp = awg
            break

    caida_max_v = voltaje * (caida_max_pct / 100.0)
    if caida_max_v > 0 and distancia_m > 0:
        area_min_mm2 = ((2.0 * RHO_COBRE * distancia_m * amperios) / caida_max_v) * 1e6
        awg_caida = next((c for c in CALIBRES_ORDEN if INFO_CABLE[c]["mm2"] >= area_min_mm2), CALIBRES_ORDEN[-1])
    else:
        awg_caida = minimo_awg

    idx_final = max(CALIBRES_ORDEN.index(awg_amp), CALIBRES_ORDEN.index(awg_caida), idx_min)
    awg_final = CALIBRES_ORDEN[idx_final]
    area_m2 = INFO_CABLE[awg_final]["mm2"] * 1e-6
    r_lazo = (2.0 * RHO_COBRE * distancia_m) / area_m2
    caida_pct = ((amperios * r_lazo) / voltaje) * 100.0 if voltaje > 0 else 0.0
    return awg_final, caida_pct

def calcular_potencia_aire(valor_aire):
    if valor_aire <= 0:
        return 0.0, 0.0
    if valor_aire <= 6.0:
        btu_efectivos = valor_aire * 12000.0
    elif valor_aire <= 100.0:
        btu_efectivos = valor_aire * 1000.0
    else:
        btu_efectivos = valor_aire
    watts = max((btu_efectivos / 12000.0) * 1150.0, 100.0)
    return btu_efectivos, watts

def btu_desde_etiqueta(etiqueta_btu):
    limpio = "".join(c for c in str(etiqueta_btu) if c.isdigit())
    val = float(limpio) if limpio else 0.0
    if val <= 0:
        raise ValueError("Selecciona una capacidad válida de BTU para el aire acondicionado.")
    return val
