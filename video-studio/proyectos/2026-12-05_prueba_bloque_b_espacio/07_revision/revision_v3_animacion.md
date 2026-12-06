# Revisión de animación, v3: prueba del bloque B (sha256 185abce6eca6…)

**Veredicto: APROBADO como prueba de mecanismo** (se puede mostrar al dueño; no se publica). Sin bloqueantes.

**Qué miré:** hojas `hoja_v3_00` a `hoja_v3_04` y `hoja_v3_06` (fotogramas 0-79, 80-159, 160-199 y 240-271 de las hojas, más 120-159 y 40-79). No abrí fotogramas sueltos. La hoja 05 (200-239) no la vi: el tramo 200-239 queda sin revisar (continúa el viaje Sistema solar → Vía Láctea).

## Lo que funciona
- **Anticipación del golpe de Tin (f90-f101):** ~12 fotogramas de agachada y carga antes del gancho. Se lee.
- **Gancho (f102-f107):** chispa en f102-f105, estela del despedido en f105-f107 y salida en f108. Tiene impacto, seguimiento y pose final de Tin con el brazo arriba (f108-f119). El golpe se entiende.
- **Toques de Tan (f30-f49):** dos impactos con chispa (f31-f33 y f41-f43) y partículas que se dispersan. El rival aguanta, como pide el guion.
- **Salida de Tan por arriba (f50-f80) y entrada de Tin por abajo (f55-f90):** trayectorias en arco, sin salto. Sin suelo se lee como flotación, no como caída.
- **Despedido (f108-f210):** vuelve a girar con las extremidades arrastradas y la rotación es continua, sin corte. Los cambios de escala de fondo (Tierra → sistema solar → galaxia) acompañan el viaje.

## Observaciones no bloqueantes (a mejorar antes de un video real)
1. **Tin y Tan congelados en el vuelo (f120-f210 y f240-f271).** En cada hoja, entre fotogramas, repiten la misma pose rígida (Tan con el brazo extendido, Tin horizontal); solo se mueven por traslación. Falta un vaivén mínimo (±2-3° de cabeceo, o un brazo que corrige) y pelo/ropa con arrastre. Hoy parece un recorte deslizándose.
2. **Rival muerto al final (f244-f271).** Tras el giro queda de pie con los brazos abiertos y no se mueve durante ~28 fotogramas. Falta un último temblor o un rebote del giro (sobreoscilación de 2-3 fotogramas, amortiguada) en f240-f244, y una micro-oscilación mientras se queda. Entre f240 y f244 pasa de girar a vertical sin desaceleración visible.
3. **Rival sin reacción en los toques (f30-f49).** Aguanta, pero el cuerpo no cede nada: añadir un ladeo de 1-2 px y retorno con rebote en f31, f33 y f43 para que se sienta el peso del toque sin que caiga.
4. **Tin quieto en el borde (f0-f55).** Pose idéntica durante casi 2 s mientras espera; basta una respiración lenta (1 px de subida/bajada) para que no se lea como imagen fija.
5. **Tan en la aproximación (f0-f30):** pasa de inclinación diagonal a postura de guardia sin una pose intermedia clara; más tiempo en la guardia antes del primer toque (f25-f29) daría anticipación.
6. **Hit-stop del gancho:** f102-f104 son 3 fotogramas de contacto; un congelado de 1-2 fotogramas más antes de la estela (f105) daría más fuerza.

## Cumplimiento
- Una acción por bloque (pelea, luego viaje): sin dos acciones mezcladas. No vi gestos de un personaje en otro. Interpolación lineal no se aprecia en las hojas; el giro del despedido es continuo y las transiciones del viaje son por escala.
