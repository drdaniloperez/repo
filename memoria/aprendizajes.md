# Aprendizajes y hechos a recordar

<!-- La skill `recordar` añade entradas aquí con fecha. Formato: - AAAA-MM-DD: hecho -->

- El repositorio del cerebro (drdaniloperez/repo) es **público**: nunca subir datos de pacientes ni informes reales.
  Solo plantillas/formatos anonimizados.
- 2026-12-18: **firma y sello GUARDADOS** en `.claude/skills/informe-medico/formatos/firma/` (`firma-sello.png` + `firma.json`
  con MPPS:146242 CMA: 9251 y RIF). Danilo lo pidió dos veces tras avisarle que el repo es público. `informe_sin_modelo.py`
  los pone solo: **ya no pedirle un PDF para la firma**. Siguen pendientes los logos DP y Unidad M.A (pedírselos si hacen falta).
- 2026-11-05: Danilo hace ecografías en el Centro de Especialidades Médicas Colina, la Policlínica San José
  y el Hospital Jesús Farías de PDVSA (allí pocos ecos). Del Hospital Luis Razetti ya está el logo, pero aún no hay informes de ejemplo
  (membretes en `.claude/skills/informe-medico/formatos/centros.md`).
- 2026-11-07: entrenamiento con el disco Rodolfo SSD (`D:\Alarms\Alarms`, 1.986 archivos; inventario en
  `formatos/COBERTURA.md`). Membrete REAL del Razetti tomado de su programación quirúrgica 2023 (escudo 1953-2022,
  texto azul a la derecha, carta horizontal). Los documentos clínicos (ingreso, egreso, extensión, evaluación, informe)
  los hace sobre todo en Colina, con su logo personal "DP" (no se sube al repo). No hay informes operatorios ni ecos
  obstétricos en el disco. Los .docx del disco traen las imágenes con CRC dañado: abrirlos con `abrir_reparado()`.
- 2026-11-05: Servicio de Cirugía Pediátrica del Hospital Jesús Farías (PDVSA): 4 especialistas (Pérez = Danilo,
  Santana, Marín, Arreaza). Guardias cada 4 días (Arreaza → Pérez → Santana → Marín; 1-nov-2026 = Arreaza),
  consulta fija semanal (lun Pérez, mié Marín, jue Santana, vie Arreaza), martes quirófano electivo sin
  consulta, fines de semana solo guardia. El horario mensual se hace con la skill `horario-cirugia-pediatrica`.
- 2026-11-08: **Modelos .docx de informes de eco (con firma, sello y registros):** no se guardan en este repo porque es
  público, y las sesiones en la nube empiezan de cero. Al pedir un eco, si en la sesión no hay modelo del centro
  (Colina o San José), pedirle a Danilo un eco anterior suyo en Word de ese centro **al inicio**, antes de armar el informe.
  Ya los envió una vez (Colina y San José, eco abdominal 2026) y funcionaron con `informe_desde_modelo.py`.
  Si algún día hace **privado** el repositorio, guardar un modelo por centro en
  `.claude/skills/informe-medico/formatos/modelos/` para no pedirlos más (pendiente de que él decida).
- 2026-12-05: el equipo de la sesión se reemplazó y se perdieron el modelo .docx de Colina, el Excel con nombres y los logos
  (estaban solo en la sesión). Solución sin modelo: si Danilo manda **un PDF** de un informe suyo, extraer firma/sello con
  `pdfimages -png -f 1 -l 1` (imagen ~284×109 + máscara) y registros del texto, y armar con
  `.claude/skills/informe-medico/scripts/informe_sin_modelo.py --centro colinas|san-jose --firma firma.png` (mismo diseño).
  Sigue pendiente que decida hacer **privado** el repo para guardar modelos, logos y firma y no pedirlos más.

