#!/usr/bin/env python3
"""Pone los rótulos de cuadrantes (CSE, CSI, CIE, CII) en amarillo sobre una foto recortada de mama en 4 cuadrantes
(MediSono P12Exp, San José), imitando los rótulos del equipo. Aprobado por Danilo el 2026-12-30.
Uso: rotular_cuadrantes.py entrada.jpg salida.jpg [--tam 56]
Posiciones relativas (recorte de ~2252 px de ancho, divisor "MAMA DERECHA" a ~53 % del alto):
arriba-izq CSE, arriba-der CSI, abajo-izq CIE, abajo-der CII (mismo orden que la mama izquierda del equipo)."""
import sys, argparse
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ap=argparse.ArgumentParser(); ap.add_argument('entrada'); ap.add_argument('salida'); ap.add_argument('--tam',type=int,default=56)
a=ap.parse_args()
im=Image.open(a.entrada).convert('RGB'); W,H=im.size; k=W/2252
col=(243,232,130)
f=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',int(a.tam*k))
pos={'CSE':(760,815),'CSI':(1610,815),'CIE':(614,1425),'CII':(1590,1425)}
capa=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(capa)
for t,(x,y) in pos.items():
    d.text((x*k,y*H/1807),t,font=f,fill=col+(255,),anchor='mm',stroke_width=1,stroke_fill=col+(255,))
capa=capa.filter(ImageFilter.GaussianBlur(0.9)); im.paste(capa,(0,0),capa); im.save(a.salida,quality=92)
