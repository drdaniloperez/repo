# Evaluación de Cirugía Pediátrica sin modelo .docx: logo COLINA, datos en líneas cortas, cuerpo, IDX y firma guardada.
# Uso: python3 evaluacion_sin_modelo.py salida.docx  (lee datos.json del directorio actual: titulo, datos, cuerpo, idx, cierre)
import json, sys
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
B="/home/user/repo/.claude/skills/informe-medico/formatos/"
d=json.load(open('datos.json'))
doc=Document(); s=doc.sections[0]
s.page_width=Cm(21.59); s.page_height=Cm(27.94)
s.left_margin=s.right_margin=Cm(2.2); s.top_margin=Cm(1.2); s.bottom_margin=Cm(1.5)
st=doc.styles['Normal']; st.font.name='Calibri'; st.font.size=Pt(11.5)
def par(al=WD_ALIGN_PARAGRAPH.JUSTIFY, a=0, dp=2):
    p=doc.add_paragraph(); f=p.paragraph_format; f.alignment=al; f.space_before=Pt(a); f.space_after=Pt(dp); f.line_spacing=1.15; return p
def lab(p, rot, txt=""):
    if rot: r=p.add_run(rot); r.bold=True
    if txt: p.add_run(txt)
p=par(WD_ALIGN_PARAGRAPH.LEFT); p.add_run().add_picture(B+"logos/colinas.png", height=Cm(2.6))
p=par(WD_ALIGN_PARAGRAPH.CENTER, 4, 8); r=p.add_run(d['titulo']); r.bold=True; r.font.size=Pt(13)
for k,v in d['datos']: lab(par(WD_ALIGN_PARAGRAPH.LEFT,0,0), k+" ", v)
for k,v in d['cuerpo']:
    lab(par(a=6 if k else 0), k+(" " if k and v else ""), v)
for x in d['idx']: p=par(dp=0); p.paragraph_format.left_indent=Cm(0.6); p.add_run(x)
for x in d['cierre']: lab(par(a=6), "", x)
fj=json.load(open(B+"firma/firma.json"))
p=par(WD_ALIGN_PARAGRAPH.CENTER, 14, 0); p.add_run().add_picture(B+"firma/"+fj['imagen'], width=Cm(5.0))
for l in fj['firma_lineas']:
    p=par(WD_ALIGN_PARAGRAPH.CENTER,0,0); p.paragraph_format.line_spacing=1.0; r=p.add_run(l); r.bold=True
doc.save(sys.argv[1])
