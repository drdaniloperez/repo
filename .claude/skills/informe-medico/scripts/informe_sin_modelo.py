#!/usr/bin/env python3
"""Informe ecográfico con el diseño de los informes de Danilo SIN necesitar el modelo .docx del centro
(creado 2026-12-05, cuando se perdió el modelo de Colina al cambiar el equipo de la sesión).

Reproduce el formato aprobado (Colina / San José): logo del centro arriba a la izquierda, título centrado en
negrita, tabla Px | Ci | Edad | Fecha, introducción, hallazgos con rótulo en negrita, "Conclusión:" en negrita con
ítems numerados, líneas tras la conclusión ("**Nota:** …" admitido), imagen de firma/sello centrada, bloque de
firma compacto centrado y las imágenes del eco en 2 columnas (mismo tamaño, relleno oscuro, sin estirar).

La FIRMA/SELLO y los registros (MPPS/CMA/RIF) están en formatos/firma/ (guardados 2026-12-18 a pedido de Danilo) y se
usan por defecto; --firma otra.png la reemplaza, --sin-firma la omite. Se pueden extraer de un PDF de un informe suyo:
  pdfimages -png -f 1 -l 1 informe.pdf img   → la imagen ~284x109 (+ su máscara) es la firma/sello.

Uso: python3 informe_sin_modelo.py --datos datos.json --centro colinas --firma firma.png --salida "<informe>.docx"
datos.json: titulo, px, ci, edad, fecha, introduccion, hallazgos [[rotulo, texto]], conclusion [..],
            despues_conclusion [..], imagenes [..], firma_lineas [..] (p. ej. ["Dr. Danilo Pérez T.",
            "CIRUJANO PEDIATRA-ECOGRAFISTA", "MPPS:… CMA: …", "RIF: …"])
"""
import argparse, json, re
from pathlib import Path
from PIL import Image
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

LOGOS = Path(__file__).resolve().parent.parent / "formatos" / "logos"
FIRMA = Path(__file__).resolve().parent.parent / "formatos" / "firma"  # firma-sello.png + firma.json (guardadas 2026-12-18)


def fmt(p, antes=0, despues=0, alin=None, sangria=None, francesa=None):
    pf = p.paragraph_format
    pf.space_before = Pt(antes); pf.space_after = Pt(despues); pf.line_spacing = 1.0
    if alin is not None: p.alignment = alin
    if sangria is not None: pf.left_indent = Cm(sangria)
    if francesa is not None: pf.first_line_indent = Cm(-francesa)


def runs(p, texto, negrita=False):
    for i, t in enumerate(re.split(r"\*\*", texto)):
        if t:
            r = p.add_run(t); r.bold = negrita or (i % 2 == 1)


def bordes(tabla):
    tbl = tabla._tbl; pr = tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for lado in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{lado}"); e.set(qn("w:val"), "single"); e.set(qn("w:sz"), "4"); e.set(qn("w:color"), "000000")
        b.append(e)
    pr.append(b)


def igualar(rutas, salida):
    ims = [Image.open(r).convert("RGB") for r in rutas]
    rel = max(i.height / i.width for i in ims)
    out = []
    for k, im in enumerate(ims):
        W = im.width; H = int(W * rel)
        bg = Image.new("RGB", (W, H), im.getpixel((5, im.height - 5)))
        bg.paste(im, (0, (H - im.height) // 2))
        p = salida / f"eq_{k:02d}.jpg"; bg.save(p, quality=92); out.append(p)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--datos", required=True); ap.add_argument("--centro", required=True)
    ap.add_argument("--firma", help="por defecto formatos/firma/firma-sello.png"); ap.add_argument("--sin-firma", action="store_true"); ap.add_argument("--salida", required=True)
    ap.add_argument("--ancho-img", type=float, default=7.6)
    ap.add_argument("--compacto", action="store_true",
                    help="texto largo: 2 pt tras cada hallazgo, margen inferior 0.8 cm y sello al 85 %% para que firma y RIF quepan en la pág. 1")
    a = ap.parse_args()
    d = json.loads(Path(a.datos).read_text(encoding="utf-8"))
    info = json.loads((LOGOS / "logos.json").read_text(encoding="utf-8"))[a.centro]

    doc = Document()
    st = doc.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(11)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
    s = doc.sections[0]
    s.page_width, s.page_height = Cm(21.59), Cm(27.94)
    s.top_margin, s.bottom_margin, s.left_margin, s.right_margin = Cm(0.6), Cm(0.8 if a.compacto else 1.2), Cm(2.54), Cm(2.54)

    p = doc.add_paragraph(); fmt(p, alin=WD_ALIGN_PARAGRAPH.LEFT, sangria=-0.6)
    p.add_run().add_picture(str(LOGOS / info["archivo"]), height=Cm(2.5))
    p = doc.add_paragraph(); fmt(p, alin=WD_ALIGN_PARAGRAPH.CENTER); runs(p, d["titulo"], True)

    t = doc.add_table(rows=1, cols=4); t.alignment = WD_TABLE_ALIGNMENT.CENTER; bordes(t)
    for c, (txt, w) in enumerate(zip([f"Px: {d['px']}", f"Ci: {d['ci']}", f"Edad: {d['edad']}", f"Fecha: {d['fecha']}"],
                                     [7.0, 3.9, 3.4, 3.9])):
        cel = t.cell(0, c); cel.width = Cm(w)
        q = cel.paragraphs[0]; fmt(q); runs(q, txt, True)

    p = doc.add_paragraph(); fmt(p, antes=2, despues=6, alin=WD_ALIGN_PARAGRAPH.JUSTIFY); runs(p, d["introduccion"])
    for rot, txt in d["hallazgos"]:
        p = doc.add_paragraph(); fmt(p, despues=2 if a.compacto else 6, alin=WD_ALIGN_PARAGRAPH.JUSTIFY)
        r = p.add_run(rot); r.bold = True; runs(p, txt)
    for k, c in enumerate(d["conclusion"], 1):
        p = doc.add_paragraph(); fmt(p, antes=4 if k == 1 else 0, sangria=2.54, francesa=2.54)
        p.paragraph_format.tab_stops.add_tab_stop(Cm(2.54))
        if k == 1:
            r = p.add_run("Conclusión:"); r.bold = True
        p.add_run(f"\t{k}) "); runs(p, c)
    for x in d.get("despues_conclusion", []):
        p = doc.add_paragraph(); fmt(p, sangria=1.27 if not x.startswith("**") else 0); runs(p, x)
    fj = json.loads((FIRMA / "firma.json").read_text()) if (FIRMA / "firma.json").exists() else {}
    if not a.firma and not a.sin_firma and fj:
        a.firma = str(FIRMA / fj["imagen"])
    if a.firma:
        p = doc.add_paragraph(); fmt(p, antes=6, alin=WD_ALIGN_PARAGRAPH.CENTER)
        p.add_run().add_picture(a.firma, width=Cm(4.5 if a.compacto else 5.3))
    for x in d.get("firma_lineas", fj.get("firma_lineas", ["Dr. Danilo Pérez T.", "CIRUJANO PEDIATRA-ECOGRAFISTA"])):
        p = doc.add_paragraph(); fmt(p, alin=WD_ALIGN_PARAGRAPH.CENTER); runs(p, x, True)

    imgs = d.get("imagenes", [])
    if imgs:
        base = Path(a.datos).resolve().parent
        eq = igualar([base / r for r in imgs], Path(a.salida).resolve().parent)
        filas = (len(eq) + 1) // 2
        tb = doc.add_table(rows=filas, cols=2); tb.alignment = WD_TABLE_ALIGNMENT.CENTER
        for k, ruta in enumerate(eq):
            q = tb.cell(k // 2, k % 2).paragraphs[0]; fmt(q, antes=4, alin=WD_ALIGN_PARAGRAPH.CENTER)
            q.add_run().add_picture(str(ruta), width=Cm(min(a.ancho_img, 7.6)))
    doc.save(a.salida); print("Guardado", a.salida)


if __name__ == "__main__":
    main()
