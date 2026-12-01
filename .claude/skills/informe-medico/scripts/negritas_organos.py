#!/usr/bin/env python3
"""Deja en negrita SOLO los rótulos de órganos ("Hígado:", "Riñón Derecho:", …) y "Conclusión:";
introducción, descripciones, puntos de la conclusión y recomendaciones en texto normal.
Título, tabla de datos y bloque de firma no se tocan. (Pedido por Danilo, 2026-12-01.)
Uso: python3 negritas_organos.py "<informe>.docx"
"""
import sys, copy, re
from docx import Document
from docx.text.run import Run

ROT = re.compile(r'^([A-ZÁÉÍÓÚÑ][A-Za-zÁÉÍÓÚÑáéíóúñ /]{1,40}?:)')

def main(ruta):
    d = Document(ruta); ps = d.paragraphs
    i0 = next(k for k, p in enumerate(ps) if p.text.startswith('Se realiza'))
    i1 = next(k for k, p in enumerate(ps) if p.text.strip().startswith('Dr. Danilo'))
    for p in ps[i0:i1]:
        if p._p.xpath('.//w:drawing'):
            continue
        for b in p._p.xpath('./w:pPr/w:rPr/w:b|./w:pPr/w:rPr/w:bCs'):
            b.getparent().remove(b)
        runs = [r for r in p.runs if r.text]
        m = ROT.match(p.text) if not p.text.startswith('Se realiza') else None
        if not runs:
            continue
        if not m:
            for r in runs: r.bold = False
            continue
        lab, rest = m.group(1), p.text[len(m.group(1)):]
        for r in runs[1:]:
            r._r.getparent().remove(r._r)
        base = runs[0]; base.text = lab; base.bold = True
        nr = copy.deepcopy(base._r); base._r.addnext(nr)
        R = Run(nr, p); R.text = rest; R.bold = False
    d.save(ruta)

if __name__ == '__main__':
    main(sys.argv[1])
