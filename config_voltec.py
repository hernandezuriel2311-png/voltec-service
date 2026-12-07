import json
from pathlib import Path

ARCHIVO_CFG = Path(__file__).resolve().parent / "ajustes_voltec.json"

DEF_CFG = {
    "modo_oscuro": False,
    "empresa_tel": "Tel. +503 0000-0000",
    "empresa_correo": "contacto@voltecservice.sv",
    "empresa_ciudad": "Usulután, El Salvador",
    "asunto_pdf": "PRESUPUESTO DE INSTALACIÓN ELÉCTRICA",
    "p_lum": "15",
    "p_toma": "18",
    "p_dv": "25",
    "p_t220": "25",
    "p_bomba": "30",
    "p_aire": "30",
}

def leer_config():
    cfg = dict(DEF_CFG)
    if ARCHIVO_CFG.is_file():
        try:
            cfg.update(json.loads(ARCHIVO_CFG.read_text(encoding="utf-8")))
        except Exception:
            pass
    return cfg

def guardar_config(nueva_cfg):
    cfg = leer_config()
    cfg.update(nueva_cfg)
    ARCHIVO_CFG.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")
    return cfg
