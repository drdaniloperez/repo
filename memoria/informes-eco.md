# Informes ecográficos — lo que le gusta a Danilo y lecciones aprendidas

Se usa con la skill `informe-medico` (detalle técnico en `.claude/skills/informe-medico/`).
Nunca guardar aquí datos de pacientes (el repo es público).

## Cómo le gustan las imágenes (aprobado por Danilo el 2026-11-07)
- **Todas del mismo tamaño y uniformes**, tal como se le mostraron: 2 columnas, ~7.9 cm de ancho cada una,
  después del bloque de firma (6 por página; si son más, siguen en la página siguiente).
- **Solo la pantalla del ecógrafo**: sin marco del monitor/laptop, pared ni teclado. Encabezado (centro,
  nombre del paciente) y recuadro de medidas **completos y legibles**.
- Para igualar tamaños: rellenar con el tono oscuro de la pantalla. **Nunca estirar** (deforma la anatomía)
  ni recortar más (se pierden medidas).
- Orden abdominal: hígado → vesícula → páncreas → riñón derecho → riñón izquierdo → bazo → intestino
  (colitis) → vejiga (→ útero/ovarios o próstata).

- **Calidad de imagen** (Danilo 2026-11-21): **solo si la foto es de mala calidad o no se leen bien las letras/medidas**
  (moiré, borrosa, ruido), pasar esos recortes por
  `scripts/mejorar_imagenes.py rec/*.jpg --salida hq` (quita el moiré arcoíris de la foto a la pantalla dejando la ecografía en
  grises, conserva rótulos amarillos/verdes y barras del equipo, reduce ruido, CLAHE y enfoque; guarda PNG) y usar `hq/*.png`.
  Si las fotos se ven bien y se leen, dejarlas como están (no mejorar por defecto).

## Un solo formato para todos los centros (Danilo, 2026-12-05)
- Los informes ecográficos de **Clínicas Colina, Policlínica San José, PDVSA (Hospital Jesús Farías) y Unidad Médica Pediátrica M.A**
  llevan **el mismo formato**; solo cambian el **logo** y **dónde se realizó**. No cambiar el formato salvo que él lo pida.
  Referencia de diseño: su PDF de Colina (eco abdominal con énfasis renal, 27/11/2026) → logo arriba a la izquierda, título centrado
  en negrita, tabla Px | Ci | Edad | Fecha, introducción, hallazgos con rótulo en negrita, "Conclusión:" con ítems numerados, firma
  y sello centrados, bloque de firma (nombre, CIRUJANO PEDIATRA-ECOGRAFISTA, MPPS/CMA, RIF) e imágenes en 2 columnas.
  Sin el .docx del centro: `scripts/informe_sin_modelo.py --centro <colinas|san-jose|pdvsa|…>` con la firma extraída de un PDF suyo.

## Negritas (Danilo, 2026-12-01 — "guarda esa característica para el futuro")
- En TODOS los informes ecográficos: **negrita SOLO en los rótulos de los órganos** ("Hígado:", "Vesícula Biliar:", "Páncreas:",
  "Riñón Derecho:", "Riñón Izquierdo:", "Bazo:", "Intestino:", "Vejiga:", "Vías biliares:", "Región …:", etc.) **y en "Conclusión:"**.
  Introducción, descripciones, puntos de la conclusión, "Resto de estructuras…" y recomendaciones en texto normal ("Nota:" sigue en
  negrita como rótulo). Título, tabla de datos y bloque de firma quedan como en el modelo. Aplicar tras generar el .docx:
  `python3 scripts/negritas_organos.py "<informe>.docx"` (el modelo de San José trae todo en negrita; esto lo corrige).

## Logo personal "DP" y Unidad Médica Pediátrica M.A (Danilo, 2026-12-01)
- Danilo tiene un **logo personal "DP"** (círculo negro, "DR. DANILO PÉREZ T. · CIRUJANO PEDIATRA", bisturí). Ponerlo **SOLO en los
  informes en que él lo pida**. Va en el **extremo superior DERECHO**; el logo de la institución en el **extremo superior IZQUIERDO**,
  ambos de 3.2 cm de alto. Script: `scripts/membrete_dos_logos.py "<docx>" <logo_institucion.png> <logo_dp.png>` (tras generar el
  .docx con el modelo de San José y aplicar negritas). Recortar el borde blanco del logo DP para que el círculo iguale al otro.
- **Unidad Médica Pediátrica M.A** (C.C. Peñón del Faro): otro centro donde informa; equipo viejo (pantalla "HOSPITAL: MARIA ARR",
  sin medidas ni fecha) → medidas normales para la edad si él lo pide y fecha de hoy. Membrete: su logo redondo a la izquierda + DP.
- Las imágenes de ambos logos **no se guardan en el repo** (es público, igual que firma y sello): pedírselas al inicio si no están
  en la sesión.

## Bloque de firma (pedido por Danilo el 2026-11-08)
- "Dr. Danilo Pérez T." / "CIRUJANO PEDIATRA-ECOGRAFISTA" **pegadito**: interlineado sencillo, espacio
  antes/después 0, centrado, para que no ocupe espacio. Si no hay imagen de firma/sello ni MPPS/CMA/RIF, solo esas dos líneas.
- La imagen de firma y sello va justo después de la conclusión: está guardada en `formatos/firma/` (desde 2026-12-18) y
  `informe_sin_modelo.py` la pone sola con MPPS/CMA/RIF.

## Fotos del MediSono P12Exp (Policlínica San José), aprendido 2026-11-08
- Foto vertical 2252×4000; la pantalla ocupa todo el ancho y se sale por la izquierda. El recorte automático dejó el marco
  blanco/base del monitor en la mitad. Lo que funcionó: recorte recto por foto (x de 0 al borde derecho de la pantalla,
  y desde ~10 px sobre la barra azul "POLICLINICA SAN JOSE" hasta justo bajo la fila de miniaturas), y luego igualar.
- Medidas arriba a la derecha en **mm** ("1 D: 81.88 mm") → cm truncando (8.1). El bazo suele medirse en dos tramos
  (3 + 4) → sumar para el eje largo. Rótulos en pantalla: H, VB, P, RD, RI, B, "APENDICE CECAL".

## Mismo flujo en todos los centros (Danilo, 2026-11-08)
El flujo del eco de San José (recorte verificado de cada foto, tabla pantalla → informe, su redacción literal, modelo .docx
del centro con firma y sello, firma compacta, imágenes iguales, vista previa y PDF) es **el mismo para el Centro de
Especialidades Médicas Colina** (y los demás centros). Diferencias de Colina: logo COLINA a la izquierda con el título a
su derecha, equipo Mindray portátil que mide en **cm** ("1 Distancia 5.06 cm", abajo a la derecha) y fotos tomadas de cerca de
la laptop (≈ la mitad trae marco o pared → esquinas manuales). Pedirle un eco anterior suyo de Colina en .docx como modelo
si no lo tengo en la sesión.

## Ejemplos aprobados (usar como referencia)
- **Eco abdominal con apendicitis aguda** (aprobado 2026-11-07): mismo texto en San José y en Colina, cambiando solo
  el logo/membrete de la institución. Plantilla: `formatos/plantillas/eco-abdominal-apendicitis.json`; detalle y
  ejemplo en `formatos/eco-abdominal.md` → "Ejemplo APROBADO". 8 imágenes (6 órganos + 2 del apéndice).

- **Eco abdominopélvico de mujer** (aprobado 2026-11-08): hígado graso, vesícula con barro biliar, litiasis renal
  bilateral y enteritis moderada con abundante gas. Ejemplo y lecciones en `formatos/eco-abdominopelvico.md` →
  "Ejemplo APROBADO". 10 imágenes (H, VB, P, RD, RI, B, COLITIS, V/U, OD, OI).

- **Eco vesical con descripción ampliada** (aprobado 2026-11-08): forma, capacidad, contornos, paredes, trabeculaciones/
  divertículos, contenido (detritos, litos, coágulos, masas), piso vesical, meatos y uréteres distales, medidas en 3 ejes y
  volumen. Texto y valores de referencia en `formatos/eco-vesical.md` → "Descripción ampliada". Usarla siempre en vesicales.

- **Eco tiroideo** (aprobados 2026-11-08): rótulos LTD / LTI / I (istmo); en la foto de lóbulos los números 1-3 y 4-6
  van al lóbulo cuyo rótulo está debajo (mirar el rótulo, no el lado de la pantalla), 7 = istmo. En tiroides las medidas van
  con 2 decimales (no truncar) e istmo en cm. Quistes simples: "Se evidencian quistes simples de paredes delgadas, de
  contenido anecoico… de bordes definidos, que no deforman anatomía del órgano" + doppler "con flujo doppler positivo con
  flujo laminar sin alteraciones" → `Tirads 2`. Hashimoto: patrón pseudo nodular difuso, bordes irregulares poco definidos,
  parénquima heterogéneo hipoecogénico moteado con septos ecogénicos "en manchas de jirafa", doppler con aumento difuso de
  la vascularidad; ganglios en "Nota:" (dispersos bilaterales < 1 cm, ovalados, hilio graso conservado) → `Tirads 3`.
  Si pide la imagen de la tiroides "más grande": 14 cm de ancho sola arriba en la página de imágenes, el resto debajo.
- **Eco de mama** (aprobado 2026-11-08): fotos panorámicas "MAMA DER"/"MAMA IZQ" (4 cuadrantes) + foto de cada lesión con
  rótulo y hora ("QUISTE MAMARIO HORA 12"). Varios quistes: "se evidencian 2 quistes simples… Quiste 1: a x b cm Quiste 2: …".
  Ganglio axilar reactivo: ovalado, hilio graso conservado, no doloroso. `Birads 2.` + (si lo pide) "Se sugiere realización
  de mamografía complementaria." Orden de imágenes: panorámica der → lesión der → panorámica izq → lesión izq.
  Normal (aprobado 2026-11-21, San José): plantilla corta de `formatos/eco-mamario.md` + `1) Estudio ecográfico sin hallazgos
  patológicos.` + **Birads 1** (negrita). Con solo 2 fotos (MAMA DER / MAMA IZQ de 4 cuadrantes) todo cabe en 1 página:
  **imágenes más grandes (9 cm) y separadas de la firma** → `scripts/agrandar_imagenes.py "<docx>" 9.0`.
- **Eco mamario de varón con lipoma en pezón** (aprobado 2026-12-14, San José, 57 años, L742/Breast): fotos "PECTORAL DER" y
  "PECTORAL IZQ" (4 cuadrantes) + "PEZON IZQ HORA 12" con 3 calipers (mm → cm, 3 ejes). Mamas con "tejido glandular mamario escaso
  acorde a sexo y edad"; lesión: "A nivel del complejo areola pezón, en hora 12, se evidencia lesión de forma ovalada, hiperecogénica,
  de bordes poco definidos, de medidas a x b x c cm, sugestiva de lipoma." → `1) Lesión tipo lipoma en pezón izquierdo hora 12 de …
  cm.` `2) Sin ganglios patológicos en axila ipsilateral.` + **Birads 2** + UNA sola `Nota:` "paciente oncológico de 1 año de data,
  con diagnóstico de liposarcoma en glúteo, quien acude por presentar aumento de volumen en pezón izquierdo, por lo que se sugiere
  control ecográfico en 3 meses." (quiere antecedente, motivo y control juntos en una nota, no en notas separadas).
  **Imágenes:** la de la lesión sola y centrada (8.5 cm) en la pág. 1 bajo la firma; las 2 panorámicas juntas en la pág. 2
  (salto de página tras la imagen de la lesión).
- **Varios estudios del mismo paciente** (renal + vesical + prostático): un informe y un PDF por estudio, cada uno con sus
  fotos. Prostático: medidas y volumen tomados del cálculo del equipo ("Vol 70.94 cm³" → 70.9), IPP de otra foto; grado III
  si > 60 cm³. Renal con edema: "con edema perirenal leve" en cada riñón ("perineal" dictado = perirrenal).

- **Apendicitis aguda en evolución en adulta, San José** (aprobado 2026-12-18, 35 años, emergencia, 5 fotos: H+VB, RD, APENDICE CECAL,
  RI+B, V). Pidió en Intestino **todas las características ecográficas de apendicitis**: "…apéndice cecal como imagen tubular de fondo
  ciego, aperistáltica y no compresible, de medidas long: [L] cm, diámetro transverso: [D] cm (normal < 0.6 cm), con paredes engrosadas
  de [P] cm, que en corte transversal adopta imagen en diana, grasa pericecal y periapendicular hiperecogénica, con congestión vascular
  local al doppler, íleo local y escaso líquido inflamatorio periapendicular, doloroso a la compresión y a la movilización del
  transductor, hallazgos sugestivos de apendicitis aguda en evolución, no se observan colecciones ni plastrón apendicular…" (en la foto:
  7 = largo, 8 = pared, 9 = diámetro, mm → cm). Conclusión `1) Apendicitis aguda en evolución.` `2) Litiasis renal bilateral, RD…, RI….`
  y **la recomendación AL FINAL de la Nota**, no como línea tras la conclusión: `Nota:` "paciente quien acude por presentar dolor
  abdominal de severa intensidad en fosa ilíaca derecha. Se sugiere valoración por cirugía general." (adulto → cirugía general).
  Sin foto de páncreas pidió **medidas normales de adulto** (cabeza 2.5, cuerpo 1.5, cola 2.0 cm). Texto largo → `--compacto`.
- **Eco testicular + eco prostático del mismo adulto** (aprobados 2026-12-18, San José, 71 años; un PDF por estudio).
  Testicular (L742, fotos "TEST DER", "TEST DERECHO HIDROCELE NO COMUNICANTE", "TEST IZQ"): "Bolsa escrotal derecha y testículo: capas
  testiculares indemnes, con presencia de líquido anecoico que rodea al testículo, sin tabiques en su interior, de aproximadamente [N] cc,
  sin comunicación con la cavidad abdominal, sugestivo de hidrocele no comunicante, testículo derecho de tamaño acorde a la edad, de
  medidas [L] cm x [AP] cm…" → `1) Hidrocele no comunicante derecho de [N] cc aprox.` `2) Testículo izquierdo sin hallazgos patológicos.`
  + "Se sugiere valoración por urología y tratamiento oportuno." **El volumen del hidrocele lo da él** (pantalla 16.4 cc → dictó 35 y luego
  45 cc): manda su cifra. Sin doppler si no lo dicta. 3 fotos: `--ancho-img 5.8` + 3.ª centrada → 1 página.
  Prostático HPB grado III (Vol 102.3 cm³, IPP 1.8 cm): "Próstata: de tamaño aumentado para la edad, **de forma irregular** (no
  "globulosa"), de medidas long… trans… oblicua…, de contornos y bordes irregulares, parénquima heterogéneo e hipoecogénico a expensas de
  la zona de transición (glándula central), con escasas calcificaciones en su interior, que deforma piso de vejiga con protrusión
  intravesical." + "Vol prostático: [N] cm³    IPP: [N] cm" → `Conclusión: Hiperplasia prostática grado III.` (sin número) + "Se sugiere
  valoración por urología." Grado dictado manda aunque el volumen sea > 100 cm³. Imágenes a 8.5 cm (`agrandar_imagenes.py`).
- **Hipoplasia renal izquierda pediátrica** (aprobado 2026-12-18, San José, 12 años, eco renal, 4 fotos RD/RD/RI/RI): RD normal con la
  descripción de énfasis renal + "con presencia de microlitiasis en seno renal" (sin medida en pantalla → sin medida). RI: "hipoplásico,
  de tamaño disminuido para la edad y en comparación con el riñón contralateral (diferencia de [X] cm en su eje longitudinal), de medidas
  long… transv…, de contornos irregulares y bordes mal definidos, parénquima heterogéneo con áreas hipoecogénicas y pérdida de la relación
  córtico-medular, con dilatación pielocalicial moderada. Al eco doppler se evidencia escaso flujo vascular parenquimatoso." Conclusión
  dictada `1) Microlitiasis renal derecha.` `2) Riñón izquierdo hipoplásico con pérdida de relación córtico-medular.` (la dilatación y el
  doppler solo en la descripción) + UNA `Nota:` antecedente (hipoplasia desde el nacimiento, gammagrama con riñón disminuido, sin
  controles) + "Se sugiere valoración por nefrología pediátrica para decidir conducta." Dos largos del mismo riñón en fotos distintas →
  usar el de la foto con long × transv y preguntar.
- **Abdominal + partes blandas en niño con microlitiasis y defecto umbilical con epiplón** (aprobados 2026-12-18, San José, 8 años, Ci
  "menor"; un PDF por estudio). Abdominal con medidas de pantalla, microlitiasis sin medida, Intestino normal, sin Vejiga (sin foto) →
  `1) Microlitiasis renal bilateral.` + **"Resto de estructuras dentro de límites normales."** (lo pidió). Partes blandas (L742, foto
  "DEFECTO APONEUROTICO UMBILICAL"): "Región umbilical: piel de eco patrón normal, tejido celular subcutáneo de ecogenicidad conservada,
  músculos rectos anteriores de patrón fibrilar conservado, se explora región umbilical en donde se evidencia defecto aponeurótico
  umbilical de [X] cm de diámetro, de bordes bien definidos, con contenido en su interior (epiplón), el cual protruye al aplicar maniobra
  de Valsalva, sin colecciones ni signos inflamatorios en tejidos adyacentes." → `1) Defecto aponeurótico umbilical de [X] cm con epiplón
  en su interior.` + "Se sugiere valoración por cirugía pediátrica y conducta oportuna." + `Nota:` "paciente con dolor moderado a la
  palpación." (al final). Medida dictada (0.5) manda sobre la de pantalla (0.58). Una imagen: centrada a 10.5 cm, 16 pt antes → 1 página.
- **Partes blandas: absceso perianal / quiste pilonoidal recidivante** (aprobado 2026-12-18, San José, 15 años, L742, 4 fotos
  "REGION SACRA" ×2, "SUTURA", "TEJIDO DE GRANULACION"; moiré → `mejorar_imagenes.py`): "Región sacrococcígea: piel en donde se evidencia
  cicatriz de cirugía anterior en región sacra, con orificio permeable en piel, sin secreción al momento de la evaluación, TCS con aumento
  difuso de su ecogenicidad por cambios inflamatorios, donde se evidencian múltiples trayectos fistulosos perilesionales (3 o más), cortos,
  hipoecogénicos, de bordes mal definidos, de [a], [b] y [c] cm de longitud respectivamente, con escaso líquido en su interior, con
  movimiento de secreciones perilesionales al presionar con el transductor, que se dirigen hacia la superficie cutánea, ubicados a [X] cm
  de la superficie de la piel, rodeados de tejido de granulación perilesional de aspecto hipoecogénico heterogéneo, se evidencian escasas
  calcificaciones correspondientes a material de sutura o restos pilosos, sin extensión a fascia presacra ni compromiso de la cortical ósea
  de sacro y cóccix, hallazgos sugestivos de quiste pilonoidal recidivante." (pidió quitar "sin colecciones organizadas ni abscesos").
  Conclusión sin número: `Absceso perianal con múltiples trayectos fistulosos y escaso líquido, con posible origen de quiste pilonoidal
  recidivante.` (quitó "quiste pilonoidal" como diagnóstico principal) + `Nota:` "paciente en tratamiento por cirugía general, con
  antecedente de 2 intervenciones quirúrgicas por quiste pilonoidal, con recidiva del mismo. Se sugiere valoración por cirugía general o
  coloproctología." 4 imágenes: 2 en pág. 1 bajo la firma, 2 en pág. 2.
- **Ecodoppler testicular pediátrico: orquiepididimitis + hernia inguinal reductible + hidrocele reactivo** (aprobado 2026-12-19, San José,
  5 años, Ci "menor", L742/Testicular, 4 fotos TD, TEST DER/HIDROCELE REACT (doppler), TI, "HERNIA INGUINAL DER REDUCTIBLE"). Título
  "INFORME ECOGRÁFICO DOPPLER TESTICULAR"; intro "…con doppler color, examinando bolsas escrotales y regiones inguinales…". "Bolsa
  escrotal derecha y testículo: piel escrotal engrosada con edema de tejidos blandos, se evidencia hidrocele reactivo de aproximadamente
  [N] cc (volumen dictado), con líquido anecoico que rodea al testículo, testículo derecho en fondo de bolsa escrotal, de tamaño
  aumentado en comparación con el contralateral, de medidas [a x b] cm…, parénquima heterogéneo e hipoecogénico, con edema
  peritesticular, epidídimo engrosado y heterogéneo, con congestión vascular local. Al eco doppler color el testículo presenta señal
  doppler positiva con congestión vascular local, hallazgos sugestivos de orquiepididimitis." "Región inguinal derecha: … anillo
  inguinal permeable de [X] cm, con protrusión de epiplón…, que reduce a cavidad abdominal con la compresión del transductor…".
  Contralateral normal con doppler conservado. Conclusión `1) Orquiepididimitis derecha.` `2) Hernia inguinal derecha complicada,
  reductible.` (él la llamó complicada) `3) Hidrocele reactivo derecho.` + UNA `Nota:` motivo (aumento de volumen, dolor, flogosis;
  al momento sin dolor, aumento leve) + "Se explora pared abdominal evidenciando hernia umbilical de gran tamaño, con defecto
  aponeurótico umbilical de aproximadamente [X] cm, reductible." (hernia umbilical solo en la Nota) + "Se sugiere valoración por cirugía
  pediátrica para conducta y tratamiento oportuno, y cumplir antibioticoterapia acordada con la madre por valoración pediátrica."
  Texto y firma en pág. 1, 4 imágenes en pág. 2. ("flebosis" dictado = flogosis.)
- **Abdominopélvico de mujer joven con litiasis renal bilateral y colitis moderada** (aprobado 2026-12-21, San José, 28 años, 11 fotos
  H, VB, P, RD, RI, B (dos tramos), COLITIS (pared 0.4 cm), V (vol. de pantalla, 43 cc → "semiplenificada"), U, OD, OI). Útero y ovarios
  normales con medidas de pantalla. Conclusión `1) Litiasis renal bilateral, RD: [X] cm, RI: [Y] cm.` (medidas dictadas, 1 decimal, mandan
  sobre la pantalla) `2) Colitis moderada.` + "Resto de estructuras dentro de límites normales." + `Nota:` "se sugiere valoración por
  ginecología oportuna." (la pidió aunque útero y ovarios sean normales). **11 imágenes en 3 columnas** en la pág. 2
  (`informe_sin_modelo.py --ancho-img 5.6 --compacto` + `scripts/imagenes_tres_columnas.py "<docx>" 5.6`, tabla de ancho fijo para que
  no se corten las medidas). Para que el RIF quede en pág. 1 se quitaron frases de plantilla ("adecuadamente visible con movilidad
  respiratoria normal", "a su alrededor", "sin ganglios… ni masas…"). Fotos .jpg del teléfono pueden venir rotadas por EXIF →
  `ImageOps.exif_transpose` antes de recortar.
- **Partes blandas: absceso occipital drenando** (aprobado 2026-12-21, San José, adulto, L742, 2 fotos "ABSCESO REGION OCCIPITAL" con
  D1/D2/D3 + V): "Región occipital: piel engrosada, TCS con aumento difuso de su ecogenicidad por cambios inflamatorios, donde se evidencia
  colección líquida hipoecogénica heterogénea, de bordes irregulares mal definidos, con detritos en su interior, de aproximadamente [N] cc,
  de medidas [a x b x c] cm, sugestiva de absceso, el cual al momento de la evaluación se encuentra drenando escasa secreción purulenta,
  sin relación con planos musculares profundos, tabla ósea occipital indemne." (el volumen lo dictó él: 5 cc aunque la pantalla daba
  0.12 cc; se le avisó y dejó ambos). Conclusión sin número `Absceso en región occipital de [a x b x c] cm.` + `Nota:` "se sugiere
  continuar con curas y cumplir antibioticoterapia." ("acceso" dictado = absceso.) 2 fotos → 1 página.
- **Abdominal geriátrico: esteatosis leve, barro biliar escaso, quistes renales simples bilaterales y colitis** (aprobado 2026-12-21,
  San José, 89 años, 8 fotos H, VB, P, RD ×2, RI, RI+B, COLITIS). Hígado con la descripción de esteatosis leve + "sugestivo de
  esteatosis hepática leve"; Vesícula "de paredes engrosadas… con presencia de escaso barro biliar en su porción declive, sin litos…, sin
  líquido perivesicular" (sin cifra de pared si no la mide); cada riñón con un quiste: "se evidencia imagen quística de forma redondeada,
  contenido anecoico, paredes finas y bordes bien definidos, con reforzamiento acústico posterior, de medidas a x b cm, sugestiva de
  quiste renal simple". Conclusión `1) Esteatosis hepática leve.` `2) Vesícula de paredes engrosadas con escaso barro biliar.`
  `3) Quistes renales simples bilaterales Bosniak I, RD: a x b cm, RI: c x d cm.` `4) Colitis moderada.` Sin Nota ni recomendación,
  sin vejiga (sin foto). Aprobó sin responder dudas (RD 7.9 cm sin calificar, bazo 4+5 tramos = 10.0 cm). `--ancho-img 6.6 --compacto`.
- **Doppler testicular de adulto: orquitis postraumática + hidrocele reactivo + varicocele bilateral** (aprobado 2026-12-22, San José,
  36 años, L742/Testicular, 6 fotos TEST IZQ, HIDROCELE REACTIVO IZQ, VARICOCELE IZQ GRADO 2 (doppler y escala de grises), TEST DER,
  VARICOCELE DER GRADO 1). Intro "…con doppler color, examinando bolsas escrotales y cordones espermáticos…"; lado afectado primero:
  "Bolsa escrotal izquierda y testículo: piel escrotal engrosada con edema de tejidos blandos, se evidencia hidrocele reactivo de
  aproximadamente [N] cc (volumen dictado manda; en pantalla daba ~0.3 cc), …, testículo izquierdo en fondo de bolsa escrotal, de medidas
  [a x b] cm, …, túnica albugínea íntegra, parénquima heterogéneo e hipoecogénico, con edema peritesticular, sin evidencia de hematoma ni
  fractura testicular. Al eco doppler color el testículo presenta señal doppler positiva con congestión vascular local, hallazgos
  sugestivos de orquitis postraumática. Plexo venoso pampiniforme con dilatación de estructuras venosas tubulares, serpiginosas y
  anecoicas, con flujo venoso al doppler color, sugestivo de varicocele izquierdo grado II." Contralateral normal + "Plexo venoso
  pampiniforme con discreta dilatación…, sugestivo de varicocele derecho grado I." (sin calibre de venas si no lo da). Conclusión
  `1) Orquitis postraumática izquierda.` `2) Hidrocele reactivo izquierdo de [N] cc aprox.` `3) Varicocele izquierdo grado II.`
  `4) Varicocele derecho grado I.` + UNA `Nota:` motivo (traumatismo, aumento de volumen) + "Se sugiere valoración por urología,
  crioterapia y analgésico." Texto y firma en pág. 1, 6 imágenes en pág. 2 (ancho por defecto).
- **Gastroenteritis pediátrica con microlitiasis renal bilateral** (aprobado 2026-12-22, San José, 6 años, Ci "menor", 7 fotos H, VB, P,
  RD, RI+B, COLITIS, V). Riñones "con presencia de microlitiasis menor de 0.25 cm en seno renal" (dictó "< 0.25"; en pantalla 0.24 y
  0.253 cm → conclusión sin medidas). Intestino: "peristaltismo aumentado, con presencia de abundantes gases y heces semilíquidas en
  lumen intestinal, con edema interasa moderado sugestivo de gastroenteritis, sin evidencia de líquido libre…" (aunque la foto diga
  COLITIS, corrigió la conclusión de "Colitis moderada…" a edema interasa). Conclusión `1) Microlitiasis renal bilateral.` `2) Edema
  interasa moderado sugestivo de gastroenteritis.` + `Nota:` "se sugiere valoración pediátrica oportuna." Vejiga con volumen de pantalla
  (32.6 cc → "semiplenificada"). `--ancho-img 6.6 --compacto`. ("subjetivo" dictado = sugestivo.)
- **Tiroides con patrón de hipotiroidismo + quiste derecho + nódulo mixto izquierdo** (aprobado 2026-12-22, San José, 46 años, L742/Thyroid,
  2 fotos: LTD/LTI con 3 medidas por lóbulo + istmo "I", y QT/NT). Pidió "describirlo lo mejor posible" según la base: cada lóbulo
  "imagen transversal de forma piramidal con base superior, de contornos regulares y bordes poco definidos, parénquima heterogéneo,
  difusamente hipoecogénico respecto a la musculatura pretiroidea, con múltiples áreas hipoecogénicas mal definidas y finos tractos
  ecogénicos en su interior, de medidas A x B x C cm" (patrón de tiroiditis autoinmune/Hashimoto, causa más frecuente de hipotiroidismo).
  Quiste: "quiste simple de forma ovalada, de paredes finas y contenido anecoico, de bordes bien definidos, sin calcificaciones, de medidas
  a x b cm, que no deforma la anatomía del órgano". Nódulo: "nódulo tiroideo mixto, hipoecogénico, de forma ovalada, de bordes definidos,
  con escasas calcificaciones en su interior, de medidas a x b cm, con escasa vascularidad al doppler color, que no deforma la anatomía del
  órgano" + "Relación conservada con tráquea y paquete vascular carotídeo-yugular." Medidas con 2 decimales redondeando (1.89 mm → 0.19).
  Conclusión `1) Quiste tiroideo simple derecho de a x b cm.` `2) Nódulo tiroideo izquierdo mixto de a x b cm.` `3) Parénquima heterogéneo
  con áreas hipoecogénicas sugestivo de hipotiroidismo.` + **Tirads 3** (él lo fija aunque ACR daría 4 si es sólido hipoecoico; se le avisó)
  + "Se sugiere realización de hormonas tiroideas y valoración por endocrino oportuna." (alineada con `fix.py`). Sin volumen (solo cortes
  transversales). 2 fotos a 8.5 cm en pág. 2. ("subjetiva" = sugestiva; "T-RAX" = Tirads.)
- **Abdominal de adulta: esteatosis grado I, litiasis RD y colitis moderada** (aprobado 2026-12-23, San José, 36 años, 7 fotos H, VB,
  P, RD (con lito 4.78 mm), RI, B (dos tramos), COLITIS). Dictó "microlitiasis renal bilateral" pero el lito RD medía 0.47 cm → se escribió
  **litiasis** (regla < 0.25 cm) y se le avisó; aprobó `2) Litiasis renal derecha de 0.47 cm y microlitiasis renal izquierda.` (RI sin
  medida). Hígado graso: él dice **"grado 1"** → "sugestivo de esteatosis hepática grado I" y `1) Esteatosis hepática grado I.` (con la
  descripción de esteatosis leve). `3) Colitis moderada.` Sin Nota ni recomendación, sin vejiga (sin foto). `--ancho-img 6.6 --compacto`.
- **Tiroides con lesión derecha sugestiva de CA + nódulo izquierdo** (aprobado 2026-12-23, San José, adulta mayor, L742/Thyroid, 4 fotos
  "REGION CERVICOLATERAL DER", "LESION CERVICOLATERAL DER", LTI con N e I, "NODULO"). Pidió explicar "lo mejor posible" la pérdida de
  configuración. Istmo: "engrosado, de bordes poco definidos, de parénquima heterogéneo, de medidas [X] cm de grosor." Lóbulo derecho: "con
  pérdida completa de su configuración anatómica normal, sin identificarse parénquima tiroideo de morfología habitual, a expensas de lesión de
  gran tamaño en relación con el lóbulo tiroideo derecho que ocupa la región cervicolateral derecha, de forma irregular, ecomixta, con septos en
  su interior y abundantes calcificaciones, con áreas quísticas anecoicas y áreas hipoecogénicas, de bordes poco definidos, de medidas a x b cm
  y c x d cm en sus distintos cortes, con flujo doppler positivo en sus áreas hipoecogénicas, que comprime parcialmente el paquete vascular
  carotídeo derecho, indolora a la compresión con el transductor y no móvil, sugestiva de CA." (en la descripción solo "sugestiva de CA").
  Lóbulo izquierdo: "de tamaño aumentado, con pérdida parcial de su forma piramidal habitual, deformado a expensas de nódulo tiroideo, de
  contornos irregulares y bordes poco definidos, parénquima heterogéneo, de medidas …" + nódulo sin calificativos (no los dictó) "que deforma
  parcialmente el lóbulo tiroideo izquierdo". Conclusión `1) Lesión ecomixta tiroidea derecha de gran tamaño sugestiva de CA de tiroides.`
  `2) Lóbulo tiroideo izquierdo aumentado y deformado por nódulo de a x b cm.` (unió lóbulo aumentado + nódulo) `3) Istmo tiroideo engrosado.`
  + **Tirads 5** + UNA `Nota:` "paciente quien acude por presentar aumento de volumen en región cervicolateral derecha de evolución de larga
  data, con ingurgitación yugular, indoloro, no móvil. Se sugiere valoración por cirugía de cabeza y cuello con conductas oportunas según
  condición del paciente." Apellidos dictados con sonido b/v: confirmar la grafía contra el nombre de la pantalla.
- **Partes blandas: herida abierta con exposición ósea en región cubital distal** (aprobado 2026-12-23, San José, adulta mayor, L742, 3 fotos
  sin medidas, una rotulada "BRAZO DERECHO REGION CUBITAL DISTAL"). Intro "…examinando brazo derecho en su región cubital distal…" (él lo
  llama así: no cambiar a "antebrazo"). "Región cubital distal derecha: se evidencia herida abierta con solución de continuidad de piel, escaso
  tejido celular subcutáneo, con exposición ósea, con escaso líquido inflamatorio perilesional, lecho con tejido de granulación de aspecto
  hipoecogénico heterogéneo, rodeado de áreas hiperecogénicas circundantes que corresponden a tejido neoformado y fibrosis, tejido perilesional
  con inflamación local moderada, sin colecciones ni abscesos al momento de la exploración." → `1) Herida abierta con exposición ósea en región
  cubital distal derecha.` `2) Escaso líquido inflamatorio perilesional con tejido de granulación y fibrosis.` + `Nota:` "se sugiere curas
  diarias y revisión médica oportuna." Pidió **mejorar la calidad y agrandar** las 3 imágenes sin pasar a 2 páginas: `mejorar_imagenes.py`
  → hq/*.png, `--ancho-img 6.2` + `imagenes_tres_columnas.py … 6.2` (una fila) y 12 pt tras "RIF:" para separarlas de la firma.
- **Tiroides normal en lactante de 1 mes con T4 baja** (aprobado 2026-12-23, San José, Ci "menor", L742/Superficial, 2 fotos: LTD/LTI con
  3 medidas cada uno + istmo "7", y panorámica sin rótulo). Pidió "describirla lo mejor posible en condiciones normales para su edad": istmo
  "de ubicación central entre ambos lóbulos, delgado, de bordes bien definidos, parénquima homogéneo, de medidas [X] cm de grosor"; cada lóbulo
  "imagen transversal de forma piramidal con base superior, de tamaño acorde a la edad, de contornos regulares y bordes finos bien definidos,
  cápsula íntegra, parénquima homogéneo de patrón granular fino, de ecogenicidad conservada, discretamente hiperecogénico respecto a la
  musculatura pretiroidea, acorde a la edad, de medidas A x B x C cm, sin evidencia de nódulos, quistes ni calcificaciones en su interior. Con
  flujo doppler positivo, vascularidad parenquimatosa habitual con flujo laminar sin alteraciones." (+ en el izquierdo "Relación conservada con
  tráquea y paquete vascular carotídeo-yugular, sin adenopatías cervicales."). Conclusión `1) Glándula tiroidea de forma, tamaño y
  ecogenicidad conservados para la edad.` Sin Tirads. Le pidió dar lenguaje técnico a su sugerencia → `Nota:` "paciente con perfil tiroideo
  que reporta niveles de T4 por debajo del percentil normal para la edad. Se sugiere repetir perfil tiroideo (TSH y T4 libre) y control
  evolutivo, y en caso de persistir alterado, valoración oportuna por endocrinología pediátrica." Lóbulos de ~0.5–0.7 cm en transversal
  (límite bajo): se le avisó y aprobó "acorde a la edad". Sin volumen (sin corte longitudinal). 2 imágenes a 8.5 cm en pág. 2.
- **Ictericia obstructiva por lesión en cabeza de páncreas** (aprobado 2026-12-24, San José, adulto mayor, 8 fotos H, VB, páncreas (rotulada
  "COLEDOCO" en pantalla pero era la lesión de cabeza: 7 y 8 = medidas de la lesión), RD, QUISTES RENALES DER, RI ×2, B). Pidió **releer todo
  para que sea coherente con el diagnóstico**: hígado "…de tamaño aumentado… sugestivo de hepatomegalia leve" (LD 14.0 cm < 15.5: se le avisó
  y la sostuvo); Vesícula "no distendida, de paredes marcadamente engrosadas de forma difusa, con halo hiperecogénico que rodea la misma, con
  presencia de barro biliar en su porción declive, sin presencia de litos…"; **Vías biliares:** "conducto colédoco dilatado, de [X] cm de
  calibre (normal < 0.6 cm), vías biliares intrahepáticas congestivas con dilatación leve, sin evidencia de imágenes litiásicas en su trayecto
  visible, secundaria a compresión en cabeza pancreática." ("0.9 milímetros" dictado = 0.9 cm). **Páncreas:** "cabeza pancreática aumentada de
  volumen, de contornos irregulares, donde se evidencia imagen redondeada, de bordes poco definidos, de medidas a x b cm, con congestión
  vascular localizada, que comprime la porción intrapancreática del colédoco con dilatación retrógrada de la vía biliar, sugestiva de neoplasia
  de cabeza de páncreas. Cuerpo y cola de forma conservada, de medidas cuerpo… cola…, parénquima homogéneo…, conducto pancreático principal
  (Wirsung) no dilatado, sin colecciones ni líquido peripancreático." (pidió "medidas del páncreas en general": sin foto → cuerpo 1.5 y cola
  2.0 normales de adulto, cabeza sin cifra). Riñones con quistes simples + "con dilatación pielocalicial leve" del izquierdo. Conclusión por
  importancia clínica: `1) Imagen en cabeza de páncreas sugestiva de neoplasia que comprime vía biliar.` `2) Colédoco dilatado de X cm con
  dilatación leve de vía biliar intrahepática.` `3) Vesícula de paredes marcadamente engrosadas con barro biliar.` `4) Hepatomegalia leve.`
  `5) Quistes renales simples bilaterales Bosniak I.` `6) Dilatación pielocalicial leve izquierda.` + `Nota:` "paciente quien acude por
  presentar ictericia generalizada, con hallazgos sugestivos de obstrucción de vía biliar distal. Se sugiere TAC o colangioresonancia y
  valoración por cirugía general oportuna." ("Windsor" dictado = Wirsung; "subjetiva" = sugestiva.) `--ancho-img 6.6 --compacto` y quitar
  frases repetidas de plantilla para que el RIF quede en pág. 1.
- **Colecistitis aguda litiásica con microlitiasis renal** (aprobado 2026-12-24, San José, adulta, 7 fotos H, VB (1-2 = long × transv,
  3-6 = litos), VB "LITOS", P, RD, RI, B (dos tramos)). Pidió "signo de Murphy ecográfico positivo" ("múltiplo gráfico" dictado) y una
  vesícula "patológica obviamente" en la descripción: "de forma conservada, de medidas long… transv…, de paredes engrosadas de forma difusa,
  de contornos irregulares, con contenido heterogéneo dado por presencia de barro biliar en su porción declive y múltiples imágenes ecogénicas
  móviles en su interior que dejan sombra acústica posterior, compatibles con litos, los de mayor tamaño de [X] y [Y] cm, con signo de Murphy
  ecográfico positivo (dolor a la compresión con el transductor sobre la vesícula), hallazgos sugestivos de colecistitis aguda litiásica."
  Conclusión SOLO con lo que él dictó (sin medida de lito): `1) Vesícula biliar de paredes engrosadas con barro y litos sugestiva de
  colecistitis aguda.` `2) Microlitiasis renal bilateral.` (dictó "moderada": no se gradúa, quedó sin grado) + "Resto de estructuras dentro
  de límites normales." (lo dictó) + `Nota:` "se sugiere valoración por cirugía general." Sin vejiga ni colitis (sin foto).
  `--ancho-img 6.6 --compacto` → RIF en pág. 1.
- **Abdominopélvico geriátrico de hombre: litiasis renal con ureteropielocalectasia, colelitiasis, HPB III, ITU y colitis** (aprobado
  2026-12-28, San José, adulto mayor, 9 fotos H, VB, RD, RI (9 = lito), B (dos tramos), "COLITIS SEVERA", V, P (D1-D3 + V 87.5 cm³), PI
  (2 = IPP)). Páncreas sin foto por gases: "no visible, de difícil valoración por interposición de abundante gas intestinal." RI: "…con
  pérdida parcial de la relación córtico-medular (solo el izquierdo), con presencia de litiasis de [X] cm…, con dilatación pielocalicial
  moderada que involucra porción proximal del uréter, con uréter proximal dilatado…". Intestino "peristaltismo lento… con edema interasa
  moderado sugestivo de colitis" (la foto decía SEVERA: manda lo dictado). Vejiga "de paredes engrosadas…, con volumen de [V] cc, sugestiva
  de infección del tracto urinario. Piso vesical deformado por impronta prostática." + Próstata grado III (forma irregular) + "Vol prostático:
  [N] cm³    IPP: [N] cm" en línea aparte. Pidió **unir los puntos renales en uno** aunque ocupe 2 líneas (sangría francesa): `1) Litiasis
  renal bilateral (RI: X cm) con dilatación pielocalicial moderada izquierda que involucra uréter proximal y pérdida parcial de la relación
  córtico-medular izquierda.` `2) Litiasis vesicular múltiple con barro biliar moderado y paredes engrosadas.` `3) Vejiga de paredes
  engrosadas sugestiva de ITU.` `4) Hiperplasia prostática grado III.` `5) Edema interasa moderado sugestivo de colitis con peristaltismo
  lento.` `6) Esteatosis hepática leve.` + `Nota:` "se sugiere valoración por medicina interna y urología oportuna." (solo la sugerencia,
  sin motivo). 9 imágenes en 3 columnas (`--ancho-img 5.6 --compacto` + `imagenes_tres_columnas.py … 5.6`) → texto y firma en pág. 1.
- **Dengue pediátrico con poliserositis, edema de pared vesicular y microlitiasis** (aprobado 2026-12-29, San José, 10 años, 8 fotos H, VB,
  VB (plegada, sin medidas), P, RD, RI+B (bazo en dos tramos), V, "LIQUIDO LIBRE 15 CC"). Hígado con la plantilla de dengue "de tamaño
  aumentado para la edad… sugestivo de hepatomegalia leve" (LD 12.3 cm: se le avisó que quizá no supera el límite por edad y la sostuvo) y
  "con escaso líquido libre en espacio hepatorrenal (Morrison)" (no poner "sin líquido perihepático" si hay líquido en Morrison). Vesícula
  "de paredes engrosadas de forma difusa por edema de pared…" (0.28 cm en pantalla: **en niños lo considera engrosada**; al final
  pidió **sin la cifra**). Intestino "…escaso líquido libre en cavidad abdominal, en espacio de Morrison y fondo de saco, de aproximadamente [N] cc,
  sugestivo de poliserositis…" ("policerositis" dictado = poliserositis). Conclusión `1) Hepatomegalia leve.` `2) Vesícula biliar de
  paredes engrosadas por edema.` `3) Escaso líquido libre en cavidad (15 cc aprox.) sugestivo de poliserositis.` (pidió los cc en la
  conclusión; la ubicación Morrison/fondo de saco queda en la descripción para que quepa en una línea) `4) Microlitiasis renal bilateral.` (lito RD de 0.31 cm en pantalla: se le avisó, pero **mandó
  microlitiasis** → descripción también sin medida) + `Nota:` "paciente con diagnóstico de dengue, con hallazgos ecográficos atribuibles
  al mismo cuadro." Sin recomendación. `--ancho-img 6.6 --compacto`.
- **Gastroenteritis leve + adenitis mesentérica + microlitiasis en preescolar** (aprobado 2026-12-29, San José, 8 fotos H, VB, P, RD, RI,
  B (dos tramos), "COLITIS SEVERA" (manda lo dictado: leve), V). Riñones "con presencia de microlitiasis de [X] cm en seno renal" (medida de
  pantalla **solo en la descripción**; conclusión sin medidas). Intestino: "peristaltismo moderado, con presencia de gases y abundantes heces
  en colon izquierdo, con edema interasa leve sugestivo de gastroenteritis, sin signos de obstrucción intestinal, se evidencian múltiples
  ganglios linfáticos mesentéricos aumentados de tamaño, de forma ovalada, hipoecogénicos, de bordes definidos, con hilio graso conservado,
  sugestivos de adenitis mesentérica…" (ganglios sin foto → sin medida). Conclusión SOLO con lo dictado: `1) Microlitiasis renal bilateral.`
  `2) Edema interasa leve sugestivo de gastroenteritis.` `3) Adenitis mesentérica.` + `Nota:` "se sugiere valoración por pediatría."
  (pidió **no** poner "Resto de estructuras…"). Nombre compuesto dictado separado que en pantalla va junto → escribirlo en una palabra.
- **Mamario normal prequirúrgico con descripción detallada** (aprobado 2026-12-30, San José, adulta joven, L741/Breast, 2 fotos de 4
  cuadrantes "MAMA DERECHA" / "MAMA IZQUIERDA"). Intro "…transductor LINEAL de alta frecuencia…, examinando los 4 cuadrantes de ambas mamas,
  complejo areola pezón y regiones axilares…". Cada mama: "piel de grosor y ecogenicidad conservados, tejido celular subcutáneo sin
  alteraciones, ligamentos de Cooper conservados, tejido glandular mamario heterogéneo con ecoestructura fibroglandular conservada acorde a la
  edad, sin presencia de nódulos, quistes, calcificaciones ni distorsión de la arquitectura de acuerdo con los 4 cuadrantes examinados.
  Conductos galactóforos no dilatados. Complejo areola pezón sin alteraciones, sin retracciones. Plano muscular pectoral de patrón fibrilar
  conservado. Cola de Spence de configuración normal, sin ganglios patológicos en región axilar." → `1) Mamas dentro de límites normales, sin
  hallazgos patológicos.` + **Birads 1**, **sin Nota** (pidió quitar la del motivo "previo a cirugía estética"). Si una foto de 4 cuadrantes
  no trae rótulos y la otra sí, **rotularla igual** con `scripts/rotular_cuadrantes.py` (CSE/CSI arriba, CIE/CII abajo, amarillo como el
  equipo: "quedó perfecto"). 2 imágenes a 9 cm (`agrandar_imagenes.py`) → 1 página.
- **Microlitiasis escasa + dilatación pielocalicial leve en preescolar** (aprobado 2026-12-30, San José, 2 años, Ci "menor", 8 fotos H, VB,
  P, RD ×2 (3 = microlito), RI (3 = microlito), B (3 calipers: 1+2 = largo, 3 = transv), V con volumen de pantalla). Cada riñón: "de forma y
  contornos regulares, de medidas…, parénquima heterogéneo de grosor conservado, ecogenicidad conservada, conservando la relación médula corteza,
  con presencia de escasa microlitiasis en seno renal de [X] cm, [con dilatación pielocalicial leve | sin presencia de Pielocalectasia], uréter
  proximal no dilatado, sin líquido perirrenal." Vejiga **sin nada que suene patológico** (quitar "semiplenificada"): "de forma conservada, de
  contornos regulares, de paredes delgadas, de contenido anecoico, sin hallazgos patológicos, de medidas…, con volumen de [V] cc." Conclusión
  `1) Microlitiasis renal bilateral escasa.` `2) Dilatación pielocalicial leve derecha.` + "Resto de estructuras dentro de límites normales para
  la edad." + `Nota:` "al examen físico se evidencia defecto aponeurótico umbilical. Se sugiere valoración oportuna según edad por cirujano
  pediatra." (pidió **quitar el motivo de referencia del pediatra**). `--ancho-img 6.6 --compacto`.
- **Abdominal de adulta gestante: esteatosis grado I, colecistectomizada, litiasis RD + microlitiasis RI** (aprobado 2026-12-31, San José,
  adulta joven, 5 fotos H, P (sin nombre en pantalla, código de estudio), RD (5 = lito 3.64 mm), RI+B (bazo 2+3 = largo, 4 = transv), V).
  Hígado: "…parénquima homogéneo con aumento difuso leve de la ecogenicidad respecto a la corteza renal, **sugestivo de esteatosis hepática
  grado I** (justo después de la ecogenicidad, no al final), con adecuada visualización de las paredes de los vasos portales y del
  diafragma…". Sin foto de vesícula → él dijo "Vesícula Biliar: no posee por antecedente quirúrgico previo." Dictó microlitiasis bilateral
  pero el lito RD medía 0.36 cm → `2) Litiasis renal derecha de 0.36 cm y microlitiasis renal izquierda.` (se le avisó y aprobó sin
  cambiarlo). `1) Esteatosis hepática grado I.` + `Nota:` "paciente gestante de 20 semanas de embarazo aproximadamente." (sin sugerencia,
  sin "Resto de estructuras…", sin útero). Vejiga 49 cc "semiplenificada". Tras el PDF pidió **imágenes más grandes y con mayor
  definición** → `mejorar_imagenes.py` (hq/*.png) + `--ancho-img 7.6 --compacto`: las 5 caben en la pág. 2.
- **Partes blandas: hernia inguinal pediátrica sin imágenes** (2026-11-12, PDVSA): introducción "… examinando región
  inguinal bilateral:", un párrafo por lado ("Region inguinal derecha:" con Valsalva, protrusión de epiplón por anillo
  permeable que no alcanza bolsa escrotal y regresa a cavidad; lado sano con anillo no permeable; testículos en bolsa) →
  `1) Hernia inguinal derecha no complicada.` `2) Región inguinal izquierda sin hallazgos patológicos.` Sin imágenes cabe en
  una página; dejar un párrafo de separación antes de la firma para que la imagen del sello no toque la conclusión.
- **Hernia umbilical hallada en un eco abdominal** (2026-11-12): no como conclusión aparte sino en una `Nota:` tras la
  conclusión: "se explora pared abdominal encontrando hernia umbilical no complicada, con defecto aponeurótico de [X] cm.
  Se sugiere valoración por cirugía pediátrica."
  Variante aprobada 2026-11-21 (foto "DEFECTO APONEUROTICO", transductor L742): `Nota:` "se evidencia defecto aponeurótico
  umbilical de [X] cm, motivo por el cual se sugiere valoración por cirugía pediátrica. Control ecográfico en 3 meses."
- **Sin foto de vejiga → quitar el párrafo de Vejiga** en el eco abdominal (Danilo, 2026-11-21), no describirla normal.
- **Intestino va SIEMPRE**, aunque no haya foto (normal: "peristaltismo conservado, con presencia de gases y heces…"), y es
  el último párrafo de hallazgos (antes de Vejiga si la hay) (Danilo, 2026-11-21).

- **Tiroides pequeña / tiroiditis crónica atrófica en obeso** (aprobado 2026-11-13): lóbulos "de tamaño disminuido, de
  bordes regulares poco definidos, parénquima heterogéneo, discretamente hipoecogénico, de ecogenicidad similar a la
  musculatura pretiroidea… sin quistes ni nódulos"; `Nota:` "glándula sin efecto compresivo, tráquea central, sin extensión
  retroesternal. Estudio con limitación técnica por abundante tejido adiposo cervical en paciente con obesidad mórbida."
  (no "hábito corporal"). Conclusión: "Glándula tiroidea de tamaño disminuido con parénquima heterogéneo, hallazgos
  ecográficos sugestivos de tiroiditis crónica, a correlacionar con perfil tiroideo (TSH, T4 libre, anticuerpos anti-TPO)."
  + "Sin signos de bocio ni compresión de la vía aérea." (útil si hay apnea del sueño) → `Tirads 1`. Sin longitud no hay volumen.

- **ITU alta pediátrica** (aprobado 2026-11-20, San José, niña de 8 años): microlitiasis y edema perirrenal en cada riñón;
  vejiga "de paredes ligeramente engrosadas de 0.3 cm" (pared ~3 mm). Conclusión `1) Microlitiasis renal bilateral.`
  `2) Edema perirenal bilateral.` `3) Vejiga de paredes ligeramente engrosadas.` y debajo, en UNA línea:
  "Hallazgos sugestivos de ITU alta, se sugiere valoración pediátrica."
- **ITU en lactante de 2 meses, abdominal con énfasis renal** (aprobado 2026-12-14, San José, Ci "menor", 10 fotos): órganos "acorde a la
  edad" con medidas de pantalla (H 6.7/3.1, riñones ≈ 5 × 2.5–3 cm, bazo 5.5 cm en dos tramos); cada riñón con la descripción de énfasis
  renal + "sin presencia de litiasis ni Pielocalectasia… con edema perirrenal y congestión vascular local leve"; Intestino con "edema de
  asas colónicas leve sugestivo de colitis"; Vejiga "de paredes semi engrosadas" (sin medida de pared). Conclusión `1) Edema perirrenal
  bilateral con congestión vascular local leve sugestivo de ITU.` `2) Vejiga de paredes semi engrosadas.` `3) Colitis leve.` +
  **"Resto de estructuras dentro de límites normales."** (lo pidió **aunque haya varios hallazgos**: preguntarle en cada informe) +
  "Se sugiere valoración pediátrica con tratamiento oportuno." Si falta la foto del hígado, pedirla (la mandó después).
- **Eco renal de adulta con pielonefritis, quistes simples y litiasis** (aprobado 2026-12-15, San José, 76 años, hospitalizada por ITU):
  pidió describir ambos riñones "como pielonefritis": "parénquima heterogéneo con áreas hipoecogénicas mal definidas y pérdida parcial
  de la diferenciación córtico-medular, con engrosamiento de la pared de la pelvis renal … con edema perirrenal y congestión vascular
  local. Al eco doppler se evidencian escasas áreas de bajo flujo." (riñón de 12.1 × 5.3, AP 5.7 cm → "de tamaño aumentado, de aspecto
  globuloso"). Quistes: "Se evidencian 2 imágenes quísticas de forma redondeada, contenido anecoico, paredes finas y bordes bien
  definidos, con reforzamiento acústico posterior, sugestivas de quistes renales simples, Quiste 1: … Quiste 2: …". Conclusión
  `1) Quistes renales simples derechos Bosniak I de [a x b] cm y [c x d] cm.` `2) Litiasis renal bilateral, RD…, RI….` `3) Edema
  perirrenal bilateral sugestivo de infección del tracto urinario.` + UNA `Nota:` "paciente hospitalizada por infección del tracto
  urinario, se sugiere valoración por medicina interna y tratamiento oportuno." Sin foto de vejiga → sin párrafo.
  **Bosniak** (él dice "Wozniak"): versión 2019 (Silverman, Radiology 2019), definida para TC/RM con contraste; en eco, quiste simple
  ≈ Bosniak I (él lo quiere escrito en la conclusión). Con septos gruesos, calcificaciones o sólido → no clasificar en eco, sugerir TC/RM.
- **Eco renal y vesical de adulta con ITU, litiasis y vejiga de gran capacidad** (aprobado 2026-12-16, San José, 78 años): riñones y
  vejiga en el MISMO informe, título "INFORME ECOGRÁFICO RENAL Y VESICAL". Cada riñón con la descripción de pielonefritis (sin doppler si
  no lo dicta) + litiasis + edema perirrenal y congestión vascular local. Vejiga "plenificada, distendida, de gran capacidad…, de
  paredes engrosadas de [X] cm de grosor, con presencia de detritos ecogénicos en suspensión…, de medidas…, con volumen de [V] cc"
  (V de pantalla). Conclusión `1) Litiasis renal bilateral, RI: [Y] cm.` (lito sin medida en pantalla → se omite ese lado)
  `2) Edema perirrenal bilateral con áreas hipoecogénicas renales sugestivo de ITU.` `3) Vejiga de paredes engrosadas con detritos en
  su interior.` + `Nota:` "paciente con infección del tracto urinario, quien al momento del estudio presenta aumento de volumen en zona
  pélvica que corresponde a vejiga de gran capacidad (590 cc aprox.)." Sin recomendación. Aprobó sin responder dudas → dejar defaults.
- **Gastroenteritis/colitis pediátrica con esteatosis leve y microlitiasis** (aprobado 2026-12-16, San José, 12 años): hígado con la
  descripción de esteatosis leve ("aumento difuso leve de la ecogenicidad respecto a la corteza renal…"); cada riñón "con presencia de
  microlitiasis de [X] cm en seno renal" (medida dictada manda sobre la de pantalla); Intestino "peristaltismo aumentado, con abundantes
  gases y heces semilíquidas intraluminales… con edema interasa moderado sugestivo de colitis". Conclusión `1) Esteatosis hepática leve.`
  `2) Microlitiasis renal bilateral, RD: [X] cm, RI: [Y] cm.` `3) Edema interasa moderado sugestivo de colitis con heces intraluminales
  semilíquidas y abundante gas.` (pidió unir en un punto aunque ocupe 2 líneas → sangría francesa para alinear la 2.ª línea con el
  texto). `Nota:` "se sugiere valoración pediátrica, paraclínicos y tratamiento oportuno." **No poner que está hospitalizado** ni el
  motivo si solo pide la sugerencia. 8 fotos: `--ancho-img 6.6 --compacto`.
- **Tubulopatía renal pediátrica** (aprobado 2026-11-21, San José, niño de 10 años): en cada riñón "con microlitiasis, con
  Pielocalectasia leve"; conclusión `1) Microlitiasis renal bilateral.` `2) Dilatación pielocalicial leve bilateral sugestiva de
  tubulopatía renal.` + "Resto de estructuras dentro de límites normales." + "Se sugiere valoración por nefrología pediátrica
  oportuna." Defecto umbilical en `Nota:` "se explora pared abdominal donde se evidencia un defecto aponeurótico umbilical.
  Se sugiere valoración por cirugía pediátrica." ("subjetiva" dictado = sugestiva).
- **Énfasis renal / hepático / hepatorrenal** (aprobado por Danilo 2026-11-21, "excelente"): cuando diga "con énfasis renal",
  "con énfasis hepático" o "hepatorrenal", describir el órgano(s) con un poco más de detalle, sin exagerar ni inventar medidas:
  - **Medidas que no están en las fotos** (calibre de la porta, grosor cortical, etc.): no inventarlas por defecto; SOLO
    cuando Danilo lo pida y el órgano esté normal, usar valores normales para la edad (Danilo, 2026-11-21).
  - Hígado: "forma y tamaño habitual, de medidas LD: [X] cm y LI: [Y] cm, de contornos regulares y superficie lisa, bordes bien
    definidos, parénquima homogéneo de ecogenicidad conservada, sin presencia de lesiones focales o expansivas, vena porta de
    calibre y trayecto normal, venas suprahepáticas sin alteraciones, vías biliares intra y extrahepáticas no dilatadas, sin
    líquido perihepático." (adaptar si hay hígado graso u otro hallazgo).
  - Cada riñón: "adecuadamente visible con movilidad respiratoria normal, de medidas long: [L] cm, transv: [T] cm, de tamaño dentro
    del rango normal, de forma y contornos regulares, parénquima heterogéneo de grosor conservado, ecogenicidad conservada,
    conservando la relación médula corteza, [con presencia de litiasis de X cm en seno renal con sombra acústica posterior], sin
    presencia de Pielocalectasia, uréter proximal no dilatado, sin líquido perirrenal." (énfasis renal: ambos riñones; hepático:
    solo el hígado; hepatorrenal: ambos).
- **Partes blandas: quiste epidermoide** (aprobado 2026-11-21, Colina): "Región [zona]: piel sin alteraciones con ligero aumento
  de volumen, tejido celular subcutáneo donde se evidencia quiste hipoecogénico heterogéneo de forma ovalada, de bordes regulares
  bien definidos, semimóvil, no doloroso, con focos de detritos en su interior, de medidas [a] x [b] cm, sin relación con planos
  profundos, sugestivo de quiste epidermoide." → `1) Quiste epidermoide de [a] x [b] cm en región [zona].` Con UNA sola
  imagen: va sola, centrada, de 12 cm, separada 16 pt de la firma (todo en 1 página).
- **Sin vesícula** (Danilo, 2026-11-21): "Vesícula Biliar: no posee por antecedente quirúrgico previo." (sin agregar
  "colecistectomía"). Cierre que pidió en ese caso: "Resto de estructuras dentro de límites normales al momento de la exploración."
- **Dengue con signos de alarma** (aprobado 2026-11-23, San José, 16 años): lo que importa es hígado y bazo → describirlos con
  detalle (plantilla de "énfasis hepático") y dejar constancia de lo negativo: sin líquido perihepático ni periesplénico, sin líquido
  libre, vesícula de paredes delgadas. Hepatomegalia: "forma conservada, de tamaño aumentado para edad y estatura, de medidas LD…"
  → `Hepatomegalia leve.` (antes "grado I"; ver regla siguiente) Bazo: "de forma y tamaño normal… de contornos regulares, parénquima homogéneo de ecogenicidad
  conservada… sin líquido periesplénico." Diarrea: Intestino "con presencia de gases y heces semilíquidas en lumen intestinal".
  `Nota:` "se sugiere valoración por pediatría." (Hepatomegalia/esplenomegalia: comprobar con LD/bazo de la foto.)
- **Dengue con hepatoesplenomegalia y microlitiasis** (aprobado 2026-12-12, San José, 16 años): hígado con la plantilla de dengue
  (LD 16.5 cm) → Danilo sostuvo `Hepatomegalia moderada.` por clínica aunque por medida sería leve (se le avisó: su decisión manda).
  Bazo 12.2 cm (dos tramos sumados) → "de forma conservada, de tamaño ligeramente aumentado para la edad… sin líquido periesplénico"
  → `Esplenomegalia leve.` Conclusión `1) Hepatomegalia moderada.` `2) Esplenomegalia leve.` `3) Microlitiasis renal bilateral, RD: [X]
  cm, RI: [Y] cm.` + "Se sugiere valoración por medicina interna oportuna." + `Nota:` "paciente con diagnóstico de dengue, con descenso
  de plaquetas característico de la enfermedad." Sin foto de vejiga → sin párrafo. Bazo ≥ 12 cm en adolescente: preguntar si es
  esplenomegalia.
- **Clasificación de la hepatomegalia** (Danilo pidió verificarlo, 2026-11-29): en ecografía **no existe una clasificación
  estandarizada por "grados" para la hepatomegalia**; los grados I–III son de la **esteatosis** (hígado graso). Se escribe
  `Hepatomegalia leve / moderada / severa` (o solo "Hepatomegalia" con la medida). Criterio en adultos y adolescentes con talla
  adulta: diámetro longitudinal del lóbulo derecho en línea medioclavicular **> 15.5 cm** sugiere hepatomegalia (Gosink y
  Leymaster, J Clin Ultrasound 1981; valores normales en Kratzer et al., J Ultrasound Med 2003); en niños tablas por edad (Konuş et al., AJR 1998).
  Orientación práctica: leve ≈ hasta 2 cm sobre el límite, moderada 2–4 cm, severa > 4 cm (convención, no norma). Si la medida
  de pantalla no supera el límite, **avisar a Danilo** antes de poner hepatomegalia (puede sostenerla por clínica: hígado palpable).
- **Control de fístula perianal en lactante** (aprobado 2026-11-25, San José, partes blandas): párrafos "Región inguinoescrotal
  izquierda:" (trayecto fistuloso perianal obliterado, sin colecciones ni absceso), "Bolsa escrotal izquierda y testículo:" (formato
  testicular, "sin absceso peritesticular ni líquido perilesional") y "Región inguinal izquierda:" (ganglios ovalados de tamaño
  adecuado para la edad, medidas, hilio graso conservado, sin colecciones). Conclusión dictada: `1) Testículo izquierdo dentro de
  límites normales, sin líquido perilesional.` `2) Ganglios inguinales de tamaño adecuado para la edad, sin colecciones líquidas ni
  fístulas para el momento de la evaluación.` + `Nota:` antecedente de fístula perianal, control tras antibioticoterapia con mejoría.
  ("acceso" dictado = absceso.)
- **Cólico nefrítico / lito en unión ureteropiélica** (aprobado 2026-11-28, San José, adulto): en el riñón "con presencia de
  litiasis de [X] cm a nivel de unión ureteropiélica que deja sombra acústica posterior, con dilatación pielocalicial moderada";
  conclusión `Litiasis en unión ureteropiélica izquierda con dilatación pielocalicial moderada.`; `Nota:` "paciente con dolor en
  flanco izquierdo de [N] día(s) de evolución, con hallazgos sugestivos de cólico nefrítico izquierdo." (sin recomendación si no la dicta).
- **Gastroenteritis pediátrica** (aprobado 2026-11-29, San José, 7 años): Intestino "peristaltismo aumentado, con presencia de
  abundantes gases y heces semisólidas, con edema interasa a predominio de asa delgada sugestivo de gastroenteritis, sin evidencia
  de líquido libre…" → `Edema interasa a predominio de asa delgada sugestivo de gastroenteritis.` + `Nota:` "se sugiere valoración
  pediátrica." San José corta el nombre en pantalla a 13 letras (ADRIANAREINOZ): confirmar el apellido completo.
- **Prostático HPB grado I detallado** (aprobado 2026-11-30, Colina, 59 años): "Próstata: de tamaño ligeramente aumentado para la
  edad, de forma ovoidea y simétrica, de medidas long… trans… oblicua…, de contornos regulares y bordes bien definidos, cápsula
  íntegra, parénquima heterogéneo a expensas de la zona de transición (glándula central), sin imágenes nodulares ni calcificaciones
  en su interior. Ecogenicidad conservada, sin signos de infiltración de la grasa periprostática, que no deforma piso de vejiga."
  + "Vol prostático: [N] cm³" + "IPP: [N] cm" debajo del volumen (2.ª foto, medida pequeña) → `Conclusión: Hiperplasia prostática
  grado I.` (sin número). Consona N9: D1/D2/D3 = long/trans/oblicua + Vol. Sin línea vacía entre IPP y Conclusión (uniforme);
  imágenes a 8.5 cm con `agrandar_imagenes.py` para separarlas de la firma; todo en 1 página.
- **Abdominopélvico de hombre con próstata** (aprobado 2026-11-30, Colina, 56 años): orden H → VB → P → RD → RI(+B en la misma
  foto) → COLITIS → V → próstata → IPP. Vejiga con pared medida 0.7 cm: "de paredes semi engrosadas de 0.7 cm" **solo en la
  descripción, no en la conclusión**. Próstata con la descripción detallada del prostático (grado II: "de tamaño aumentado para la edad,
  de forma redondeada…, que deforma levemente piso de vejiga") y **"Vol prostático: [N] cm³    IPP: [N] cm" en la misma línea**.
  Litos: **si hay varios en un riñón, poner solo el más grande con 2 decimales como en pantalla (0.45 cm)**. `Nota:` "se sugiere
  valoración por urología." Para que firma y RIF quepan en la pág. 1 con tanto texto: interlineado sencillo, 2 pt después, margen
  inferior 0.8 cm, sello al 80 %, y suprimir frases secundarias de plantilla (no hallazgos).
- **Renal pediátrico con ureteropielocalectasia** (aprobado 2026-11-30, Colina, 13 años, asintomático): riñón con descripción de
  "énfasis renal" + "con presencia de microlitiasis de [X] cm, con dilatación pielocalicial moderada que involucra porción proximal
  del uréter, con pelvis renal de [P] cm de diámetro anteroposterior y uréter proximal de [U] cm de calibre" (fotos rotuladas "U").
  Conclusión `1) Microlitiasis renal bilateral, RD: [X] cm, RI: [Y] cm.` `2) Dilatación pielocalicial moderada derecha que involucra
  porción proximal de uréter.` + `Nota:` "paciente asintomático. Se sugiere eco control en 6 meses." Medida dictada de lito manda
  sobre la de pantalla. El grado (leve/moderada) se pregunta si no lo dicta.
- **Eco VESICAL en hombre con HPB** (Danilo, 2026-11-30, Colina): **no poner párrafo de Próstata** (el eco es vesical); mencionarla
  de forma somera dentro de Vejiga: "Piso vesical con deformidad parcial por impronta de próstata aumentada de tamaño (vol. [N] cm³,
  IPP: [N] cm)." + "Medidas: L x T x AP cm.    Vol. Pre Miccional: [N] cc aprox.    Vol. Post Miccional: [N] cc aprox. (residuo no
  significativo)." (foto "V POST MICCIONAL"). Conclusión `1) Vejiga de características normales con deformidad parcial del piso
  vesical.` `2) Hiperplasia prostática grado II.` + "Se sugiere valoración por urología oportuna." (solo en el vesical, no en el renal
  del mismo paciente).
- **Defecto aponeurótico umbilical en adolescente** (aprobado 2026-11-30, Colina, 15 años, partes blandas, transductor LINEAL 7.5MHz):
  "Región umbilical: piel de eco patrón normal, tejido celular subcutáneo con escaso tejido adiposo, ecogenicidad conservada, músculos
  rectos anteriores de patrón fibrilar conservado, con elementos vasculares indemnes, se explora región umbilical en donde se evidencia
  defecto aponeurótico umbilical de [X] cm de diámetro, de bordes bien definidos, doloroso a la palpación, con protrusión de estructuras
  abdominales al aplicar maniobra de Valsalva, sin colecciones ni signos inflamatorios en tejidos adyacentes." → `1) Defecto
  aponeurótico umbilical de [X] cm con protrusión de estructuras abdominales al aplicar maniobra de Valsalva.` + `Nota:` "se sugiere
  valoración por cirugía general." (adolescente/adulto; pediátrica si es niño). Preguntar dolor y contenido/Valsalva si no lo dicta.
  Una sola imagen: quitar la tabla de imágenes y ponerla en párrafo centrado de 10.5 cm, 16 pt antes, en la pág. 1. Conclusión
  que ocupa 2 líneas: sangría francesa 2.54 cm para que la 2.ª línea quede alineada.
- **Abdominal con énfasis renal — título** (Danilo, 2026-11-30): cuando dicte "con énfasis renal", el título va
  **"INFORME ECOGRÁFICO ABDOMINAL CON ÉNFASIS RENAL"** (y la introducción "…en múltiples proyecciones, con énfasis renal,…").
  Tubulopatía pediátrica con dilatación asimétrica (aprobado, Colina, 8 años): `1) Microlitiasis renal bilateral.`
  `2) Dilatación pielocalicial moderada derecha sugestiva de tubulopatía renal.` `3) Dilatación pielocalicial leve izquierda
  sugestiva de tubulopatía renal.` + "Se sugiere valoración por nefrología o urología pediátrica."
- **Eco abdominal neonatal normal** (aprobado 2026-11-30, San José, 5 días, Ci "menor"): órganos "de tamaño y forma acorde a la
  edad" con las medidas de pantalla (mm → cm); hígado con "vías biliares intra y extrahepáticas no dilatadas"; vesícula "visible…
  de paredes delgadas… colédoco de calibre conservado"; riñones "con adecuada diferenciación córtico-medular (pirámides medulares
  hipoecogénicas propias del neonato), sin presencia de litiasis ni Pielocalectasia"; bazo en dos tramos sumados. Conclusión dictada
  `1) Estudio ecográfico dentro de límites normales, sin dilatación de vía biliar.` Si las fotos tardan, ofrecer borrador sin
  medidas mientras llegan (no inventar medidas).
- **Colelitiasis para cirugía — énfasis hepático y de vías biliares** (aprobado 2026-11-30, San José, 21 años): lo que pide el
  cirujano: **grosor de pared vesicular, tamaño de los litos y estado de la vía biliar intra/extrahepática**. Título "INFORME
  ECOGRÁFICO ABDOMINAL CON ÉNFASIS HEPÁTICO Y DE VÍAS BILIARES". Vesícula: "de medidas long… trans…, de paredes engrosadas de forma
  difusa, con grosor de pared de [a], [b], [c] y [d] cm en sus distintos segmentos (normal < 0.3 cm), con presencia de barro biliar en
  su porción declive y múltiples imágenes ecogénicas… que dejan sombra acústica posterior, compatibles con litos, los de mayor tamaño
  de [X] y [Y] cm, sin líquido perivesicular, sin signos ecográficos sugestivos de colecistitis." + párrafo propio **"Vías biliares:"**
  ("vías biliares intrahepáticas no dilatadas, conducto colédoco con dilatación parcial, de [N] cm de calibre, sin evidencia de
  imágenes litiásicas en su trayecto visible"). Conclusión (cada punto en UNA línea): `1) Litiasis vesicular múltiple (lito mayor X cm)
  con barro biliar y paredes engrosadas.` `2) Conducto colédoco con dilatación parcial de 0.5 cm.` `3) Vía biliar intrahepática no
  dilatada, sin signos ecográficos sugestivos de colecistitis.` + "Se sugiere valoración por cirugía y conducta oportuna."
  Colédoco: normal adulto ≤ ~0.6 cm; si dicta "0.5 milímetros" es 0.5 cm (confirmar). No inventar calibre si no lo dicta/mide.
- **Conclusiones en una sola línea** (Danilo, 2026-11-30): que ningún punto de la conclusión se parta dejando "cm." suelto en la
  línea siguiente; acortar/reordenar o separar en puntos, y llevar los detalles a la descripción.
- **Colitis con heces en colon** (Danilo, 2026-12-01): escribir **"heces sólidas"**, no "heces duras" (Intestino: "…con presencia
  de gases y heces sólidas en colon derecho, con engrosamiento de pared y edema de asas colónicas moderado sugestivo de colitis…" →
  `Colitis moderada con heces sólidas en colon derecho.`).
- **Partes blandas: lipoma** (aprobado 2026-12-01, San José, adulto, L742): "Región [zona]: piel de eco patrón normal, tejido celular
  subcutáneo donde se evidencia lesión de forma ovalada y alargada, paralela a la piel, isoecogénica a ligeramente hiperecogénica
  respecto a la grasa subcutánea, con finas estriaciones ecogénicas lineales en su interior, de bordes regulares bien definidos, de
  medidas [a] x [b] cm, no dolorosa, semimóvil, sin flujo al doppler al momento de la evaluación, sin relación con planos musculares
  profundos, sin colecciones ni signos inflamatorios en tejidos adyacentes, sugestiva de lipoma." → `1) Lesión tipo lipoma en región
  [zona] de [a] x [b] cm.` + "Se sugiere valoración por cirugía general y conducta oportuna." Preguntar dolor/movilidad/doppler si no
  los dicta. 2 fotos (LIPOMA + región) a 7.6 cm, todo en 1 página.
- **Abdominopélvico de niña prepuberal** (aprobado 2026-12-01, San José, 5 años): "Útero y ovarios: se evidencia útero de configuración
  prepuberal acorde a la edad, de bordes regulares, miometrio homogéneo, de medidas [L] x [AP] cm; ovario derecho de forma ovalada,
  bordes bien definidos, de medidas [a] x [b] cm, parénquima homogéneo; ovario izquierdo …" (foto "U … OI" + foto "OD"). La foto
  rotulada "INTESTINO" puede ser solo de muestra (no implica hallazgo): preguntar si se ve algo raro. Tubulopatía: `1) Microlitiasis
  renal derecha de [X] cm.` `2) Dilatación pielocalicial leve bilateral sugestiva de tubulopatía renal bilateral.` + `Nota:` "se sugiere
  valoración pediátrica." Si Danilo se refiere a un "segundo hallazgo" que no dictó, pedirle los hallazgos antes de armar.
- **Lactante de 3 meses, equipo sin medidas (Unidad M.A, aprobado 2026-12-01)**: cuando pida "medidas normales para la edad":
  abdominal → H LD 6.5 / LI 3.5, VB 2.0 × 0.7, P 1.0 × 0.6 × 1.0, riñones ≈ 5.0 × 2.5, bazo 4.5 × 2.0 cm; testículos 1.4 × 0.8 × 0.7 cm
  (≈ 0.4 mL; volumen medio 0.27→0.44 cm³ en los primeros 5 meses). Gastroenteritis: `1) Hallazgos sugestivos de gastroenteritis.` +
  "Resto de estructuras dentro de límites normales." + `Nota:` "se explora región umbilical evidenciando defecto aponeurótico
  umbilical de [X] cm, sin estructuras en su interior." Testicular doppler con hidrocele: en cada bolsa "capas testiculares indemnes,
  con presencia de líquido anecoico que rodea al testículo, sugestivo de hidrocele, testículo … en fondo de bolsa escrotal … con efecto
  doppler positivo, flujos regulares sin artefactos." → `1) Hallazgos sugestivos de hidrocele bilateral.` `2) Testículos sin hallazgos
  patológicos.`
- **Tiroides con quistes simples, descripción detallada** (aprobado 2026-12-03, San José, 17 años, L741 con doppler color): cada lóbulo
  "imagen transversal de forma piramidal con base superior, de contornos regulares y bordes finos bien definidos, cápsula íntegra,
  parénquima de patrón granular fino, homogéneo, isoecogénico respecto a la musculatura pretiroidea, de medidas [A] x [B] x [C] cm,
  con volumen aproximado de [V] cm³ (A×B×C×0.52) … Con flujo doppler positivo, vascularidad parenquimatosa habitual con flujo laminar
  sin alteraciones. Relación conservada con tráquea y paquete vascular carotídeo-yugular." Quistes: "Se evidencian 2 quistes simples
  … Quiste 1: a x b cm, Quiste 2: c x d cm." → `1) Quistes tiroideos simples derechos de … cm y … cm.` + **Tirads 2** + `Nota:` "se
  sugiere eco tiroideo control en 1 año." **No poner "Volumen tiroideo total"** (lo pidió quitar): con medidas solo transversales
  (sin longitud craneocaudal) el volumen sale falsamente bajo → avisar a Danilo si pide volumen sin corte longitudinal.
- **Partes blandas: granuloma postraumático retroclavicular** (aprobado 2026-12-05, Colina, adulta, L13-3Ns): "Región clavicular
  izquierda: piel de eco patrón normal, TCS de ecogenicidad conservada, planos musculares de patrón fibrilar conservado. Se explora
  región clavicular y supraclavicular… posterior a la clavícula, imagen ovalada de predominio hipoecogénico, de bordes definidos, con
  borde periférico ecogénico que deja sombra acústica posterior y reforzamiento acústico posterior, de medidas [a] x [b] cm, levemente
  dolorosa a la compresión, sin flujo al doppler, sin colecciones… cortical clavicular sin solución de continuidad, sugestiva de
  granuloma postraumático." → `1) Granuloma postraumático retroclavicular izquierdo de [a] x [b] cm.` + `Nota:` antecedente traumático
  y clínica + "Se sugiere tomografía computarizada con reconstrucción 3D o resonancia magnética de región clavicular izquierda y
  valoración por especialista en miembro superior." (Danilo prefiere TC 3D/RM a rayos X aquí; diferencial que él maneja: miositis
  osificante vs granuloma; siempre preguntar doppler por la cercanía del paquete subclavio.)
- **Partes blandas: granulomas por sutura tras toracotomía en niño** (aprobado 2026-12-15, San José, 8 años, Ci "menor", L742):
  "Región intercostal derecha: piel con cicatriz quirúrgica de toracotomía anterior, planos musculares de patrón fibrilar conservado.
  A nivel del 5to espacio intercostal derecho, en ambos extremos de la incisión, en tejido celular subcutáneo, en relación con el
  material de sutura intercostal, se evidencian 2 imágenes ecomixtas, con centro ecogénico correspondiente al nudo de sutura, rodeado
  de halo hipoecogénico de tejido de granulación, de bordes poco definidos, de medidas [a x b] cm y [c x d] cm, no dolorosas…, sin flujo
  al doppler, sugestivas de granulomas por sutura, sin colecciones líquidas perilesionales ni signos inflamatorios…" → conclusión
  dictada `1) Granuloma intercostal a extremos de incisión producto de sutura anterior.` + `Nota:` "paciente en postoperatorio tardío
  de toracotomía abierta derecha con sutura intercostal. Se sugiere ingesta de vitamina C y proteínas." Lesiones milimétricas: medidas
  con 2 decimales. 3 fotos: `--ancho-img 5.8`, la 3.ª centrada debajo (se quita la última fila de la tabla) → todo en 1 página.
- **Abdominal de adulto con quiste renal y cólico** (aprobado 2026-12-05, San José, 74 años): riñón izquierdo con lito, dilatación
  pielocalicial leve y "imagen quística de forma redondeada, contenido anecoico, paredes finas y bordes bien definidos, con
  reforzamiento acústico posterior, de medidas [a] x [b] cm, sugestiva de quiste renal simple" (foto rotulada "QUISTE") →
  `Quiste renal simple izquierdo de [a] x [b] cm.` como punto aparte de la conclusión. Hígado graso grado I descrito como "aumento
  difuso leve de la ecogenicidad respecto a la corteza renal, con adecuada visualización de las paredes de los vasos portales y del
  diafragma". Sin recomendación (la pidió quitar); `Nota:` "paciente quien refiere dolor tipo cólico en flanco izquierdo."
  Con 7 imágenes: `--ancho-img 6.6` para que quepan todas en la pág. 2 (a 7.6 cm la 7.ª pasaba sola a una 3.ª página).
- **Defecto aponeurótico umbilical con epiplón dentro de un eco abdominal** (aprobado 2026-12-05, San José, 16 años, dolor umbilical):
  la pared va como `Nota:` **en los hallazgos, justo después de Intestino** (no como párrafo "Región umbilical:"): "se explora pared
  abdominal con transductor lineal, en donde se evidencia defecto aponeurótico umbilical de [X] cm, doloroso a la exploración, el cual
  contiene epiplón en su interior, con protrusión del mismo al aplicar maniobra de Valsalva." (foto L742 "DEFECTO APONEUROTICO
  UMBILICAL"; "transductor recto" dictado = lineal). Conclusión `1) Microlitiasis renal bilateral.` `2) Defecto aponeurótico umbilical
  de [X] cm con epiplón en su interior, doloroso.` (acortado para que quepa en una línea) + "Se sugiere valoración por cirugía
  general." Microlitiasis sin medida en pantalla → sin medida en la conclusión.
- **Abdominal pediátrico con litiasis, colitis parasitaria y hernias con criptorquidia** (aprobado 2026-12-05, San José, 11 años):
  riñones "con presencia de litiasis… con dilatación leve de cálices renales"; varios litos en un riñón → "múltiples litiasis en seno
  renal, la de mayor tamaño de [X] cm" (medida de pantalla). Intestino con colitis moderada "de probable origen parasitario". Pared como
  `Nota:` tras Vejiga: "se explora pared abdominal y regiones inguinales con transductor lineal, evidenciando hernia umbilical y hernia
  inguinal bilateral asociada a criptorquidia bilateral, con testículos no visibles en bolsas escrotales, presumiblemente en cavidad
  abdominal, por lo cual se sugiere resonancia magnética y valoración por cirugía pediátrica oportuna." Conclusión de 4 puntos, el 4.º
  `Hernia umbilical e inguinal bilateral con criptorquidia bilateral.` Sin fotos de H y P → medidas normales para 11 años (lo pidió).
  Texto largo: `informe_sin_modelo.py --compacto` (2 pt tras hallazgos, margen inferior 0.8 cm, sello 4.5 cm) → firma y RIF en pág. 1.
- **Partes blandas: plastrón adenomegálico cervical con miositis en lactante** (aprobado 2026-12-07, San José, 9 meses, L742):
  "Región laterocervical izquierda: piel de eco patrón normal, TCS con aumento difuso de su ecogenicidad por edema perilesional, donde
  se evidencia conglomerado de múltiples ganglios linfáticos de forma ovalada, hipoecogénicos, de bordes definidos, con hilio graso
  parcialmente conservado, que conforman un plastrón adenomegálico, el de mayor tamaño de [a x b] cm, otros de …, con edema perilesional.
  Musculatura adyacente engrosada e hipoecogénica, con pérdida parcial de su patrón fibrilar, sugestiva de miositis local. Al doppler
  color se evidencia congestión vascular perilesional. Sin colecciones líquidas perilesionales ni intramusculares…" + párrafos de
  región cervical posterior y derecha (contralateral normal). Conclusión `1) Plastrón adenomegálico laterocervical izquierdo con
  múltiples ganglios.` `2) Edema perilesional y miositis local.` + "Se sugiere valoración pediátrica con antibioticoterapia y
  paraclínicos complementarios (perfil TORCH)." + `Nota:` "paciente presenta movilidad limitada en región cervical." Preguntar doppler,
  colecciones e hilio si no los dicta. 4 fotos: salto de página antes de la tabla de imágenes para separarlas de la firma.
- **Abdominal de adulto con litiasis renal y colitis, dolor en flanco** (aprobado 2026-12-12, San José, 56 años): riñón con varios litos
  → "múltiples litiasis en seno renal con sombra acústica posterior, la de mayor tamaño de [X] cm, con dilatación pielocalicial leve";
  Intestino "peristaltismo aumentado, con presencia de abundantes gases…, con engrosamiento de pared y edema de asas colónicas moderado,
  con edema interasa, sugestivo de colitis, sin evidencia de líquido libre…". Conclusión `1) Litiasis renal bilateral a predominio
  izquierdo, RD: [X] cm, RI: [Y] cm.` `2) Dilatación pielocalicial leve izquierda.` `3) Colitis moderada con abundantes gases y edema
  interasa.` + "Se sugiere valoración por medicina interna y tratamiento sintomático." + "Se sugiere eco prostático oportuno." (hombre
  sin foto de próstata: sin párrafo de próstata) + `Nota:` motivo y antecedentes. **Vejiga que él da por normal** aunque en pantalla
  esté poco llena: "plenificada, de forma conservada, de medidas, paredes y contornos normales…" sin medidas.
- **Paciente geriátrica en UCI: colelitiasis con pared calcificada, litiasis renal con ITU y colitis** (aprobado 2026-12-12, San José,
  95 años, 10 fotos): Vesícula "distendida…, de paredes engrosadas y calcificadas, con presencia de múltiples imágenes ecogénicas… que
  dejan sombra acústica posterior, compatibles con litos, los de mayor tamaño de [X] y [Y] cm" (**no** poner "vesícula en porcelana").
  Riñones con lito + "con edema perirrenal y congestión vascular local" (+ "con dilatación pielocalicial moderada" del lado afectado).
  Intestino "…edema de asas colónicas moderado, con edema interasa sugestivo de colitis…, aorta y vasos abdominales semicalcificados,
  acorde a la edad de la paciente" (la aorta **solo en la descripción, no en la conclusión**). Vejiga con sonda: "**no plenificada**,
  de contornos regulares, de paredes engrosadas de [X] cm de grosor, con globo de sonda vesical en su interior." Conclusión `1) Litiasis
  vesicular múltiple (lito mayor X cm) con paredes engrosadas y calcificadas.` `2) Litiasis renal bilateral, RD…, RI….` `3) Dilatación
  pielocalicial moderada izquierda.` `4) Edema perirrenal bilateral y congestión vascular local sugestivos de ITU.` `5) Edema interasa
  sugestivo de colitis moderada.` + `Nota:` "paciente hospitalizada en unidad de cuidados intensivos." Sin recomendación.
  10 imágenes: `--ancho-img 5.6 --compacto` → texto en pág. 1 e imágenes todas en pág. 2. ("subjetivo" dictado = sugestivo.)
- **Microlitiasis vs litiasis** (Danilo, 2026-12-18): microlitiasis es SIEMPRE **< 0.25 cm**; un lito de 0.25 cm o más se escribe
  **litiasis** (con su medida). Si no hay medida en pantalla, "Microlitiasis renal bilateral." sin medida.
- **Vejiga poco llena** (Danilo, 2026-12-05): escribir **"semiplenificada"**, nunca "semirrepleta". Pared vesical pediátrica normal
  ≤ 0.3 cm distendida y ≤ 0.5 cm vacía o poco llena (Jequier y Rousseau, AJR 1987); capacidad esperada (edad + 2) × 30 mL. Con poco
  volumen: "con paredes de [X] cm de grosor, dentro de límites normales para su grado de plenificación".
- **Coherencia del párrafo Intestino** (Danilo, 2026-11-14): si hay una masa o imagen quística abdominal, NO escribir
  "ni otras masas ocupantes de espacio patológicas"; poner "con presencia de imagen tipo quística en [región] de probable
  origen [X] ya descrita". Revisar siempre que las frases normales de plantilla no contradigan los hallazgos.
- **Quiste de epigastrio** (2026-11-14): párrafo propio "Epigastrio:" (forma, paredes finas, anecoico, refuerzo posterior,
  indoloro, medidas, relación con hígado) y conclusión "Imagen quística de paredes finas en epigastrio de a x b x c cm, de
  probable origen pancreático, a descartar origen hepático." + TAC con doble contraste e interconsulta por cirugía.
  Páncreas no visible: "de difícil valoración por interposición de imagen quística en epigastrio y abundante gas intestinal."
  Histerectomía: "Útero y ovarios: no posee por antecedente quirúrgico previo (histerectomía radical)."
  Condición que limita el estudio (p. ej. Alzheimer severo): `Nota:` tras la recomendación: "paciente con diagnóstico de
  [X], lo cual dificultó la exploración y la realización del estudio ecográfico." ("Nota:" en negrita, texto normal).

## Resumen de ingreso (Colina), aprendido 2026-11-15
- Modelo: un resumen de ingreso suyo de Colina en .docx (logo COLINA + logo personal "DP", firma y sello): pedirlo si no está.
  Se arma con `informe_desde_modelo.py --modelo <docx> --texto <txt>` (formato en `formatos/resumen-ingreso.md`).
- Tras generarlo: las líneas de "Amerita" heredan interlineado 0.5 (w:line=120) y se encimán → poner interlineado sencillo;
  la firma/sello anclada tapa "_____"/"Dr. Danilo Pérez T." → espacio antes ≈ alto de la imagen y offset ≈ -0.2 × alto.
- Signos vitales "estables para la edad" si no los dicta (11 años: Fc 88, Fr 20, Temp 37 c°, SO2 99 %) → afebril e hidratado.
- Firma del resumen: "Cirujano Pediatra/Ecografista Integral." (en ese orden). Logo "DP" negro a la misma altura que el de
  COLINA: alto 2.4 cm, posOffset vertical ≈ 2.35 cm desde la página (tocar SOLO ese anclaje, no el de la firma).
- Al reemplazar texto con python-docx: `r.text = …` solo si el texto está en ese run; si se asigna en todos, se borran los
  logos y la firma (los dibujos viven dentro de runs).

## PROCEDIMIENTO: apendicitis aguda en Clínicas Colina (Danilo, 2026-11-15) — SIEMPRE, sin que lo pida
**Regla:** a TODO paciente que ingrese con apendicitis aguda en Clínicas Colina se le hacen SIEMPRE los dos documentos:
eco abdominal + resumen de ingreso, aunque solo mencione uno. Ambos con la fecha que indique:
1. **Resumen de ingreso** idéntico al modelo de Colina, cambiando solo los datos del niño:
   - Nombre, edad, "escolar Masculino/Femenino de N años", "el día de hoy dd/mm/aaaa", fecha y hora de ingreso (preguntar la hora;
     la del eco en pantalla orienta), signos vitales normales para la edad (7 años: Fc 95, Fr 22, Temp 37 c°, SO2 99 %; 11 años: 88/20).
   - Concordancia de género en niñas: hidratada, eupneica, normotérmica, colaboradora, "normoconfigurado femenino".
   - IDX `1) Abdomen agudo quirúrgico infeccioso:` / `1.1: apendicitis aguda.`; Plan "*. Apendicectomía apico basal o baso apical";
     Amerita (laboratorios pre operatorios, rx de tórax P-A, evaluación pediátrica pre operatoria, ecosonograma abdominal);
     "Horas quirúrgicas: 1 hora", "Ayudante: 1 ayudante.", "Hospitalización 24 horas."
   - Lo más rápido: copiar el .docx del resumen anterior aprobado de la sesión y reemplazar los datos.
2. **Eco abdominal** con la plantilla de apendicitis (`formatos/plantillas/eco-abdominal-apendicitis.json`), con este Intestino:
   "peristaltismo positivo con disminución del mismo en FID con presencia de gases, se evidencia apéndice cecal como imagen tubular
   no compresible, de medidas long: [L] cm diámetro transverso: [D] cm, con paredes engrosadas, grasa periapendicular hiperecogénica,
   congestión vascular local e íleo local, con escaso líquido inflamatorio periapendicular, doloroso a la movilización de
   transductor, no se observan ganglios linfáticos aumentados de tamaño ni otras masas ocupantes de espacio patológicas, aorta y
   cava inferior sin alteraciones." Conclusión `1) Apendicitis aguda.` + "Se sugiere evaluación por cirugía pediatrica."
   - Ci: si no tiene cédula → "menor". Riñones con parénquima heterogéneo.
   - Medidas: las de las fotos (apéndice "apendice cecal": largo × diámetro en mm → cm; "rd" = riñón derecho). En emergencia suele
     mandar solo 2 fotos: **los órganos sin foto llevan medidas estándar para la edad** (lo pidió así):
     | Edad | Hígado LD/LI | Vesícula | Páncreas cab/cuer/cola | Riñón (long×transv) | Bazo |
     |---|---|---|---|---|---|
     | 7 años | 10.0 / 5.0 | 2.5 × 1.2 | 1.5 / 0.9 / 1.4 | ≈ 6.2 × 3.2 | 7.5 × 3.0 |
     | 11 años | 11.5 / 5.8 | 3.0 × 1.6 | 1.8 / 1.0 / 1.6 | ≈ 8.0 × 3.9 | 9.0 × 3.5 |
   - Equipo de emergencia de Colina: tablet en maletín ("GOCFCH065", mide en **mm**, "Largo: 35.31mm"); fotos 2252×4000:
     recorte recto desde la barra azul superior hasta justo encima de la fila de botones.
3. Vista previa de ambos → PDF de ambos cuando apruebe → fila en `clinicas-colina.csv` (estudio "Abdominal") + Excel con nombres.
4. Después de operarlo puede pedir el **informe de extensión** (`formatos/extension-hospitalizacion.md`): armarlo sobre el resumen
   de ingreso aprobado (mismo membrete, logo DP y firma) con `--texto`; **sin "Fecha de egreso"**; examen = signos vitales +
   abdomen somero + "Nota de cura:"; firma en línea (inline) antes de "_____" para que no tape el nombre.
   Aprobado 2026-11-15: IDX "POI de apendicectomía abierta por apendicitis aguda."; nota de cura "previa asepsia y antisepsia
   con solución de yodopovidona … herida sin signos de flogosis y puntos de sutura indemnes, se seca y se cubre con apósitos
   estériles."; "En vista de paciente con tolerancia de vía oral apenas a líquidos y postoperatorio de menos de 24 horas se
   solicita:" + indicaciones (progresar a dieta blanda y al tolerar, dieta completa / Recibir ATB y analgésico / Cura de herida
   quirúrgica el día de mañana) y **"Extensión de hospitalización por 24 horas." AL FINAL**. Todo en **una sola hoja**
   (espacio después 1 pt, interlineado sencillo, margen inferior 1.5 cm, sin párrafos vacíos antes de la firma).

## Resumen/informe de egreso (Colina), aprobado 2026-11-16
- **Receta completa para postoperado de apendicitis aguda** (Danilo, 2026-11-16: "guarda para el futuro"): plantilla
  `formatos/plantillas/egreso-apendicitis.txt` + `scripts/egreso_estilo.py` (acabado) — pasos en `formatos/hospitalizacion.md`
  → "Ejemplo APROBADO … POSTOPERADO DE APENDICITIS AGUDA". Secuencia del paciente: ingreso → eco → extensión → egreso.
- Formato en `formatos/hospitalizacion.md` (plantilla A). Se arma con `--texto` sobre el resumen de ingreso aprobado del
  paciente (mismo membrete, logo DP, firma). Fecha de ingreso dd/mm/aa y de egreso dd/mm/aaaa; Ci solo si tiene cédula.
- Apendicitis aguda: "Quién fue llevado/a a mesa operatoria el día [F] donde se realizó apéndicectomía abierta ápico basal,
  obteniendo como hallazgo un apéndice cecal de localización [X] en fase [Y]…"; "El/La cual permanece hospitalizado/a por 48 h
  recibiendo ATB y analgésico…"; IDX "POM de apéndicectomía abierta por apendicitis aguda en fase [Y]."
- Encabezado del plan: **"Se indica el siguiente plan médico:"** (no "Solicitando el siguiente tratamiento médico:").
  Plan pedido para una niña: Ampicilina/sulbactam suspensión, Ibuprofeno jarabe, Acetaminofen jarabe, "Curas diarias con
  alcohol 70%. Deambulación.", Biopsia de apéndice cecal, "Reevaluación por cirugía pediátrica en 12 días para retiro de
  puntos.", "Ameritando reposo médico por 14 días y reposo físico por 2 meses." + "Reposo por cuidados maternos por 14 días.
  Favor colaboración." **Preguntar el antibiótico** (no asumir trimetoprim/sulfametoxazol).
- **Estilo que le gustó** (no todo pegado ni todo en negrita; 2 hojas está bien): negrita solo en datos del paciente,
  signos vitales, diagnóstico del IDX y títulos de sección (subrayados) + rótulos del examen (Piel:, Abdomen:…); el resto
  normal. Espacio después 2 pt, interlineado 1.15, 6–8 pt antes de cada sección y tras los párrafos narrativos, 18 pt
  antes de la firma; cada dato en su línea (no juntar líneas para que quepa en una hoja).
- **Documentos de 2 hojas: firma y sello completos (con rúbrica) pequeños (~4.2 cm) en la esquina inferior derecha de la
  hoja 1**, "para que se vea que firmé ambas hojas" (aprobado 2026-11-16). Imagen = la firma del modelo, ampliada ×4 con
  Lanczos + enfoque suave para buena calidad; anclada a la página (x = ancho − 1.3 cm − w, y = alto − 0.6 cm − h) en el
  párrafo del título, así solo sale en la hoja 1.

## Base de datos de pacientes operados (Clínicas Colina, creada 2026-11-16)
- Carpeta **`base-de-datos-pacientes-operados/`** → `clinicas-colina.csv` (sin nombres). Al terminar el egreso de cada
  operado en Colina: añadir fila (fechas de ingreso/cirugía/egreso, edad, sexo, diagnóstico, procedimiento, hallazgo, días),
  commit y push; y actualizar el Excel con nombres que guarda Danilo (nunca en el repo).

## Base de datos de informes realizados (creada 2026-11-14)
- En el cerebro: carpeta **`base-de-datos-de-informes-realizados/`**, un CSV por clínica: `clinicas-colina.csv` y
  `policlinica-san-jose.csv` y `unidad-medica-pediatrica-ma.csv` (n, fecha, estudio; SIN nombres porque el repo es público). Danilo dice en cada informe
  si es Clínicas Colina o San José. **Después de cada informe final, añadir la fila en el CSV de su clínica, commit y push.**
  Los reportes salen de estos CSV.
- Excel con nombres "Base de datos de informes realizados.xlsx" (una hoja por clínica + Resumen): lo guarda Danilo;
  se genera/actualiza con `scripts/registro_informes.py` (crear / agregar). **Nunca en el repo.**

## Rótulos en la pantalla (dictado por Danilo el 2026-11-08) — identificar cada foto por su rótulo
| Rótulo | Órgano | Medidas que toma en esa foto |
|---|---|---|
| **H** | Hígado | 1 = LD, 2 = LI |
| **VB** | Vesícula biliar | long × transv |
| **P** | Páncreas | cabeza, cuerpo, cola (1, 2, 3) |
| **RD** | Riñón derecho | long × transv (+ litos: medidas extra, p. ej. "3 Distancia 0.55 cm") |
| **RI** | Riñón izquierdo | long × transv (+ litos) |
| **B** | Bazo | long × transv (a veces en dos tramos → sumar) |
| **COLITIS** | Intestino | siempre pone una imagen rotulada "COLITIS" cuando hay colitis → va en Intestino y en la conclusión |
| **V** | Vejiga | 3 diámetros → volumen = × 0.52 (± grosor de pared) |
| APENDICE CECAL | Apéndice | grosor/diámetro (San José) |
Tomar SIEMPRE las medidas de los órganos de estas fotos. Si falta la foto de un órgano del informe (p. ej. no hay "B"),
avisar y pedirla; no inventar la medida. Sin foto "COLITIS" → intestino normal salvo que lo dicte.

## Flujo que funcionó
0. Si no tengo en la sesión el modelo .docx del centro (Colina, San José…), pedírselo **al empezar**, junto con las fotos
   (los modelos no se guardan en el repo público; ver `memoria/aprendizajes.md`).
1. Danilo manda el informe (.docx) y las fotos del teléfono → recortar todas, **revisar cada recorte a la
   vista** y corregir con esquinas manuales los que traigan marco o pared (≈ la mitad en fotos de cerca de
   la laptop Mindray).
2. Leer las medidas de cada pantalla y hacer una **tabla órgano → pantalla → informe**; señalar las que no
   coinciden (los informes suelen partir de una plantilla anterior y quedan medidas viejas).
3. Entregar el informe con imágenes y una versión con las medidas de pantalla; preguntar lo dudoso en una
   sola lista numerada con opciones. Si responde "sí" a una pregunta con dos opciones, aplicar la primera y
   no inventar calificativos (p. ej. escribir el grosor medido en vez de "delgada/engrosada").
4. **Mostrar siempre la vista previa** (páginas como imagen).
5. **Entregar en PDF** (pedido por Danilo el 2026-11-07), y el Word solo si quiere editarlo:
   `soffice --headless --convert-to pdf "<informe>.docx"`. La fuente Carlito sustituye a Calibri con las mismas
   medidas, así que el PDF queda igual que el Word (comprobar con `pdffonts`). Nombre:
   "<Paciente> - Eco <tipo> - <fecha>.pdf". Un abdominal con 8 imágenes pesa ≈ 1 MB, apto para WhatsApp.

## Revisiones que siempre hay que hacer
- **Hallazgos uterinos/ováricos** (mioma, quiste, etc.): cerrar con "Se sugiere valoración por ginecología oportuna." (aprobado 2026-11-14).
  Mioma: la medida va en el párrafo de Útero y ovarios, **no** en la conclusión ("Útero con imagen sugestiva de mioma que eleva fondo vesical.").
- **Primero vista previa, PDF después** (Danilo, 2026-11-14): enviar solo las páginas como imagen para que corrija;
  el PDF final únicamente cuando diga "sí"/apruebe.
- **Abdominopélvico**: siempre incluir Vejiga y Útero y ovarios (anexos pélvicos), aunque no los dicte.
- Colina tiene **dos equipos**: la laptop Mindray (C5-2s) y un **Mindray Consona N9** (SC5-1N, pantalla gris oscura,
  medidas en recuadro abajo a la derecha, en cm). En el mismo estudio pueden venir fotos de ambos.
- **Riñones: parénquima HETEROGÉNEO por defecto** (Danilo, 2026-11-13) en ambos riñones, salvo que dicte otra cosa.
- **Fecha = la que aparece en el equipo** (Danilo, 2026-11-21): usar SIEMPRE la fecha de la pantalla (San José "20/11/2026 …";
  Colina en el código del estudio AAAAMMDD-…, p. ej. 20261120-141901 → 20/11/2026), no la de hoy ni preguntarla.
- **Nombre**: el que dicta Danilo manda sobre la grafía de la pantalla; si solo da el apellido, tomar el nombre de la pantalla.
- Lo que no está en las fotos ni dictado (lito sin medir, ganglio sin foto, medidas de próstata): preguntar en una sola ronda
  y, si quiere avanzar, entregar borrador con [___] y completar cuando responda.
- Al final de la jornada puede pedir "borrar todo y dejar solo los finales": dejar PDF+Word finales en una carpeta
  `informes-<fecha>` y reenviar todos los PDF finales juntos.
- **No añadir "Se sugiere valoración por…" si Danilo no la dicta** (2026-11-08: pidió quitar una de urología
  pediátrica que puse por defecto). "Resto de estructuras dentro de límites normales." **solo** cuando hay un único hallazgo o hallazgos de poca
  importancia (Danilo, 2026-11-14); con varios hallazgos relevantes no se pone
- Medidas del texto vs. pantalla; diagnóstico coherente con la medida (p. ej. LD 15 cm sí es hepatomegalia).
- **Vesícula según el diagnóstico** (Danilo, 2026-11-08): por defecto "plenificada, de paredes delgadas". Solo se escribe
  "de paredes engrosadas" (± distendida) cuando hay **barro biliar o litos** en su interior, y entonces van también en el
  párrafo y en la conclusión. Si el borrador dice "engrosadas" sin barro ni litos → preguntar o poner la frase normal.
- Órganos fotografiados que no tienen párrafo (p. ej. vejiga) y rótulos en pantalla que no están en la
  conclusión (p. ej. "COLITIS" → "Colitis moderada").
- Unidades en la conclusión ("RD: 0.4 cm, RI: 0.5 cm"), numeración seguida.
- Calipers en varios tramos (p. ej. bazo 5.70 + 6.84): el eje largo es la suma (12.5 cm).
- Volumen vesical = L × T × AP × 0.52; decimales de pantalla a 1 decimal truncando (10.26 → 10.2).

## Problemas técnicos ya resueltos (no repetir)
- (2026-11-08) Abdominopélvico con útero y ovarios: el texto es largo y la firma se pasaba a la página 2. Bajar el
  espacio después de cada párrafo de hallazgos a 2 pt y quitar el párrafo vacío antes de la conclusión: firma y RIF
  quedan en la página 1. Comprobar con `pdftotext -f 1 -l 1` que "RIF" está en la página 1.
- Rótulos de pelvis en pantalla: U = útero, OD / OI = ovario derecho / izquierdo (orden de imágenes: … COLITIS → V/U → OD → OI).
- Imágenes de 8.3 cm en 2 columnas no caben en carta → Word recorta el borde derecho y se pierden las
  medidas. Usar 7.9 cm.
- La firma/sello está anclada a la página: si el texto crece, tapa la conclusión → anclarla al párrafo
  previo a "Dr. …".
- Al editar un .docx suyo, cambiar solo los fragmentos de texto con números para no perder el formato.
- (2026-11-08) `informe_desde_modelo.py` ya corrige solo (probado con un abdominal de San José): imágenes ≤ 7.6 cm
  (las celdas miden 8.26 cm y a 7.9 se cortaba la columna de medidas), todas igualadas de tamaño, borra las imágenes
  viejas del modelo (antes quedaban las de < 7 cm de ancho), firma/sello en línea y centrada, bloque de firma compacto.
- Danilo puede mandar como "modelo" su propio informe ya redactado del paciente: sus hallazgos de texto (p. ej. detalles del
  apéndice, vejiga) mandan; sus medidas suelen ser de plantilla vieja → usar las de pantalla y señalar las diferencias.
