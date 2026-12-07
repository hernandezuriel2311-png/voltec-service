import json
from datetime import datetime
from pathlib import Path

ARCHIVO_HIST = Path(__file__).resolve().parent / "historial_voltec.json"

def cargar_historial():
    if not ARCHIVO_HIST.is_file():
        return []
    try:
        return json.loads(ARCHIVO_HIST.read_text(encoding="utf-8"))
    except Exception:
        return []

def guardar_en_historial(datos, total_mo):
    lista = cargar_historial()
    item = {
        "id": datetime.now().strftime("%Y%m%d%H%M%S"),
        "fecha": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "cliente": (datos.get("cliente") or "Sin nombre").strip() or "Sin nombre",
        "total": float(total_mo),
        "datos": datos,
    }
    lista.insert(0, item)
    ARCHIVO_HIST.write_text(json.dumps(lista[:40], ensure_ascii=False, indent=2), encoding="utf-8")

def borrar_de_historial(item_id):
    lista = [x for x in cargar_historial() if x.get("id") != item_id]
    ARCHIVO_HIST.write_text(json.dumps(lista, ensure_ascii=False, indent=2), encoding="utf-8")
