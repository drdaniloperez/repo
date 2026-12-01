#!/usr/bin/env python3
"""Membrete con DOS logos para informes de eco (Danilo, 2026-12-01):
logo de la institución en el extremo superior IZQUIERDO y logo personal "DP" (Cirujano Pediatra) en el
extremo superior DERECHO, ambos del mismo alto. Reemplaza el logo ancho del modelo (p. ej. San José) por el
logo izquierdo y añade el derecho en el mismo párrafo con tabulación derecha.
Las imágenes de los logos NO se guardan en el repo (es público): Danilo las envía en la sesión.
Uso: python3 membrete_dos_logos.py "<informe>.docx" <logo_izq.png> <logo_der.png> [alto_cm=3.2]
"""
import sys
from docx import Document
from docx.shared import Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT

def main(ruta, izq, der, alto=3.2):
    d = Document(ruta); s = d.sections[0]
    ancho = s.page_width - s.left_margin - s.right_margin
    for p in d.paragraphs[:4]:
        for dr in p._p.xpath('.//w:drawing'):
            ext = dr.xpath('.//wp:extent')[0]
            w = int(ext.get('cx')) / 360000; h = int(ext.get('cy')) / 360000
            if w > 5 and h < 5:  # logo ancho y bajo del modelo
                rid = dr.xpath('.//a:blip/@r:embed')[0]
                d.part.related_parts[rid]._blob = open(izq, 'rb').read()
                H = int(alto * 360000); ext.set('cx', str(H)); ext.set('cy', str(H))
                for e in dr.xpath('.//a:xfrm/a:ext'): e.set('cx', str(H)); e.set('cy', str(H))
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                p.paragraph_format.tab_stops.add_tab_stop(ancho, WD_TAB_ALIGNMENT.RIGHT)
                p.add_run('\t').add_picture(der, height=Cm(alto))
                d.save(ruta); print('Membrete: logo izquierdo + logo DP derecho'); return
    sys.exit('No encontré el logo del modelo en los primeros párrafos.')

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]) if len(sys.argv) > 4 else 3.2)
