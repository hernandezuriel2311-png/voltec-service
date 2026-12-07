from config_voltec import leer_config
import os
import re
from datetime import datetime
from io import BytesIO
from pathlib import Path
from fpdf import FPDF
from pypdf import PdfReader, PdfWriter

ASUNTO_MEMBRETE_FIJO = "Cotizacion"
MARCA_TITULO = "VOLTEC"
MARCA_SUBTITULO = "ENERGIA SEGURA EN CADA CONEXION"
MARCA_UBICACION = "Usulutan, El Salvador"
MARCA_TEL = "(503) 0000-0000"
MARCA_CORREO = "voltecservice@correo.com"
MARCA_ESPECIALIDAD = "Instalaciones Electricas en General"

def limpiar_ascii_pdf(texto):
    reemplazos = {
        "–": "-", "—": "-", "“": '"', "”": '"', "‘": "'", "’": "'",
        "…": "...", "•": "*", "·": "-", "á": "a", "é": "e", "í": "i",
        "ó": "o", "ú": "u", "Á": "A", "É": "E", "Í": "I", "Ó": "O",
        "Ú": "U", "ñ": "n", "Ñ": "N", "ü": "u", "Ü": "U", "°": " deg ",
        "²": "2", "³": "3", "≈": "~", "≤": "<=", "≥": ">=", "×": "x",
    }
    limpio = str(texto or "")
    for orig, dest in reemplazos.items():
        limpio = limpio.replace(orig, dest)
    return limpio.encode("latin-1", errors="ignore").decode("latin-1")

def _slug_nombre_archivo(texto):
    base = limpiar_ascii_pdf(texto or "").strip().lower()
    base = re.sub(r"[^a-z0-9]+", "_", base).strip("_")
    return base[:30] or "cliente"

def obtener_carpeta_pdf():
    rutas_candidatas = [
        Path("/storage/emulated/0/Documents/Calculos_Electricos_PDF"),
        Path.home() / "Documents" / "Calculos_Electricos_PDF",
        Path(__file__).resolve().parent / "Calculos_Electricos_PDF",
    ]
    for ruta in rutas_candidatas:
        try:
            ruta.mkdir(parents=True, exist_ok=True)
            if os.access(ruta, os.W_OK):
                return ruta
        except OSError:
            continue
    return rutas_candidatas[-1]

def buscar_plantilla_pdf():
    carpeta_actual = Path(__file__).resolve().parent
    nombres_plantilla = [
        "Hoja_Membretada.pdf", "hoja_membretada.pdf",
        "hoja_membretada_voltec_service-v13_2.pdf",
        "hoja_membretada_voltec_service.pdf", "plantilla_voltec.pdf",
    ]
    carpetas_busqueda = [
        obtener_carpeta_pdf(), carpeta_actual,
        Path("/storage/emulated/0/Documents"),
        Path("/storage/emulated/0/Download"),
        Path("/storage/emulated/0/Downloads"),
    ]
    for carpeta in carpetas_busqueda:
        for nombre in nombres_plantilla:
            candidata = carpeta / nombre
            if candidata.is_file():
                return candidata
    for carpeta in carpetas_busqueda:
        if not carpeta.is_dir():
            continue
        try:
            for archivo in carpeta.iterdir():
                if archivo.is_file() and archivo.suffix.lower() == ".pdf":
                    n_low = archivo.name.lower()
                    if n_low.startswith("hoja_membretada") or n_low.startswith("plantilla_"):
                        return archivo
        except OSError:
            continue
    return None

def _construir_capa_contenido(membrete, lineas_pdf, usar_plantilla_externa, fecha_str):
    cliente = limpiar_ascii_pdf((membrete or {}).get("cliente") or "Sin especificar")
    direccion = limpiar_ascii_pdf((membrete or {}).get("direccion") or "Sin especificar")
    telefono = limpiar_ascii_pdf((membrete or {}).get("telefono") or "Sin especificar")
    asunto = limpiar_ascii_pdf((membrete or {}).get("asunto") or ASUNTO_MEMBRETE_FIJO)

    class HojaMembretadaPDF(FPDF):
        def header(self):
            if usar_plantilla_externa:
                self.set_y(44)
                return
            self.set_fill_color(15, 23, 42)
            self.rect(0, 0, self.w, 28, style="F")
            self.set_text_color(255, 255, 255)
            self.set_font("Helvetica", "B", 15)
            self.set_xy(15, 7)
            self.cell(110, 7, limpiar_ascii_pdf(MARCA_TITULO), ln=0)
            self.set_font("Helvetica", "", 8.5)
            self.set_xy(15, 15)
            self.cell(110, 5, limpiar_ascii_pdf(MARCA_SUBTITULO), ln=0)
            self.set_font("Helvetica", "B", 8)
            self.set_xy(125, 6)
            self.cell(70, 4.5, limpiar_ascii_pdf(MARCA_UBICACION), align="R", ln=1)
            self.set_font("Helvetica", "", 7.5)
            self.set_xy(125, 11)
            self.cell(70, 4.5, limpiar_ascii_pdf(f"Tel: {MARCA_TEL}"), align="R", ln=1)
            self.set_xy(125, 15.5)
            self.cell(70, 4.5, limpiar_ascii_pdf(MARCA_CORREO), align="R", ln=1)
            self.set_xy(125, 20)
            self.cell(70, 4.5, limpiar_ascii_pdf(MARCA_ESPECIALIDAD), align="R", ln=1)
            self.set_y(33)

        def footer(self):
            if usar_plantilla_externa:
                return
            self.set_y(-16)
            self.set_draw_color(156, 163, 175)
            self.set_line_width(0.3)
            self.line(15, self.get_y() - 1.5, self.w - 15, self.get_y() - 1.5)
            self.set_text_color(75, 85, 99)
            self.set_font("Helvetica", "", 7.2)
            pie_izq = limpiar_ascii_pdf(f"{MARCA_TITULO} SERVICE | {MARCA_UBICACION} | {MARCA_TEL} | {MARCA_CORREO}")
            pie_der = limpiar_ascii_pdf(f"Fecha: {fecha_str} | Pag. {self.page_no()}/{{nb}}")
            self.cell(125, 4.5, pie_izq, align="L")
            self.cell(55, 4.5, pie_der, align="R")

    pdf = HojaMembretadaPDF(orientation="P", unit="mm", format="Letter")
    pdf.alias_nb_pages()
    pdf.set_margins(15, 15, 15)
    pdf.set_auto_page_break(auto=True, margin=22)
    pdf.add_page()

    if not usar_plantilla_externa:
        pdf.set_text_color(226, 232, 240)
        pdf.set_font("Helvetica", "B", 34)
        pdf.set_xy(15, 118)
        pdf.cell(185, 16, limpiar_ascii_pdf(f"{MARCA_TITULO} SERVICE"), align="C")

    y_meta = 44 if usar_plantilla_externa else pdf.get_y()
    pdf.set_y(y_meta)
    pdf.set_draw_color(203, 213, 225)
    pdf.set_line_width(0.35)
    pdf.line(15, y_meta, pdf.w - 15, y_meta)
    pdf.ln(2.5)

    pdf.set_font("Helvetica", "B", 8.8)
    pdf.set_text_color(15, 23, 42)
    pdf.cell(112, 5.2, f"Cliente: {cliente[:48]}", ln=0)
    pdf.set_font("Helvetica", "", 8.5)
    pdf.cell(73, 5.2, f"Fecha: {fecha_str}", align="R", ln=1)

    pdf.cell(112, 5.2, f"Direccion: {direccion[:48]}", ln=0)
    pdf.cell(73, 5.2, f"Telefono: {telefono[:24]}", align="R", ln=1)

    pdf.set_font("Helvetica", "B", 8.8)
    pdf.cell(185, 5.2, f"Asunto: {asunto}", ln=1)

    y_after_meta = pdf.get_y() + 1.5
    pdf.line(15, y_after_meta, pdf.w - 15, y_after_meta)
    pdf.ln(3.5)

    for linea_raw in lineas_pdf or []:
        limpia = limpiar_ascii_pdf(linea_raw).strip()
        if not limpia or limpia == "---" or set(limpia) <= {"=", "-"}:
            continue
        es_titulo = limpia.isupper() and len(limpia) > 3 and not limpia.startswith("TOTAL ")
        if es_titulo:
            pdf.ln(1.5)
            pdf.set_font("Helvetica", "B", 9.5)
            pdf.set_text_color(15, 23, 42)
            pdf.cell(0, 5.5, limpia, ln=1)
            continue
        if limpia.startswith("TOTAL "):
            pdf.set_font("Helvetica", "B", 9.2)
            pdf.set_text_color(15, 23, 42)
        elif limpia.startswith("Aviso:"):
            pdf.set_font("Helvetica", "B", 8.5)
            pdf.set_text_color(180, 83, 9)
        else:
            pdf.set_font("Helvetica", "", 8.8)
            pdf.set_text_color(30, 41, 59)
        pdf.set_x(15)
        pdf.multi_cell(0, 4.8, limpia)

    salida_bytes = pdf.output(dest="S")
    if isinstance(salida_bytes, str):
        return salida_bytes.encode("latin-1")
    return bytes(salida_bytes)

def _combinar_plantilla_y_capa(ruta_plantilla, capa_pdf_bytes, ruta_salida):
    reader_capa = PdfReader(BytesIO(capa_pdf_bytes))
    writer = PdfWriter()
    for idx, pag_capa in enumerate(reader_capa.pages):
        reader_base = PdfReader(str(ruta_plantilla))
        pag_base = reader_base.pages[min(idx, len(reader_base.pages) - 1)]
        writer.add_page(pag_base)
        writer.pages[-1].merge_page(pag_capa)
    with open(ruta_salida, "wb") as f:
        writer.write(f)

def exportar_reporte_pdf(membrete, lineas_pdf, num_calculo=1):
    try:
        carpeta = obtener_carpeta_pdf()
        slug = _slug_nombre_archivo((membrete or {}).get("cliente"))
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        ruta_salida = carpeta / f"Cotizacion_{num_calculo}_{slug}_{stamp}.pdf"
        fecha_str = datetime.now().strftime("%d/%m/%Y")
        plantilla = buscar_plantilla_pdf()
        usar_externa = plantilla is not None
        capa_bytes = _construir_capa_contenido(membrete, lineas_pdf, usar_externa, fecha_str)
        if usar_externa:
            _combinar_plantilla_y_capa(plantilla, capa_bytes, ruta_salida)
            msg = "PDF generado con tu hoja membretada oficial de VOLTEC."
        else:
            with open(ruta_salida, "wb") as f:
                f.write(capa_bytes)
            msg = "PDF generado con encabezado digital VOLTEC."
        return True, str(ruta_salida), msg
    except Exception as e:
        return False, "", str(e)
