"""Pasa la tabla de imágenes (2 columnas) de un informe a 3 columnas de ancho fijo, para que 7-12 imágenes quepan en una página.
Uso: python3 imagenes_tres_columnas.py "<informe>.docx" <ancho_img_cm>   (generar antes con informe_sin_modelo.py --ancho-img 5.6)"""
import sys,copy
from docx import Document
from docx.shared import Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
d=Document(sys.argv[1]); w=float(sys.argv[2])
t=d.tables[-1]; runs=[]
for row in t.rows:
    for c in row.cells:
        for p in c.paragraphs:
            for r in p.runs:
                if r._element.xpath('.//w:drawing'): runs.append(copy.deepcopy(r._element))
nt=d.add_table(rows=(len(runs)+2)//3, cols=3); nt.alignment=WD_TABLE_ALIGNMENT.CENTER; nt.autofit=False
for i,re in enumerate(runs):
    c=nt.rows[i//3].cells[i%3]; p=c.paragraphs[0]; p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after=0; p._p.append(re)
for col in nt.columns:
    for c in col.cells: c.width=Cm(w+0.3)
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
g=nt._tbl.tblGrid
for gc in g.findall(qn('w:gridCol')): gc.set(qn('w:w'),str(int((w+0.3)/2.54*1440)))
tp=nt._tbl.tblPr
lay=OxmlElement('w:tblLayout'); lay.set(qn('w:type'),'fixed'); tp.append(lay)
t._element.addnext(nt._element); t._element.getparent().remove(t._element)
d.save(sys.argv[1])
