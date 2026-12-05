# La fábrica de personajes y entornos: qué hace, cuánto tarda y dónde se acaba

- **Pidió:** el dueño (2026-12-05), textual: «Necesito que sistematices la creación de sheets, nuevos personajes y nuevos
  entornos investiga que es lo maximo que puedes hacer hasta el momento en temas de creación de diseños capcitate para
  que entocontres tus limites y sistematiza porque esto lo tenes que estar haciendo solo estamos creando los elemntos
  para un motor de generación asi que debes crear en masa y lo mas barato posible».
- **Qué es:** `herramientas/fabrica.py`. De una ficha de datos a su lámina, por código. **0 créditos en todo.**
- **Cómo se usa:** `metodo/3_creador_de_personajes.md`, sección 5.
- **Todo lo de esta carpeta es candidato o prueba.** Nada está en el elenco ni en un video.
- **Estadísticas:** ninguna del canal dice qué diseño funciona. La fábrica abarata producir; qué producir lo sigue
  diciendo la demanda medida.

## Qué se probó y cuánto tardó

Medido el 2026-12-05 en la PC del dueño (4 núcleos), con otras conversaciones dibujando a la vez. Con la máquina libre
tarda menos; no lo medí.

| Prueba | Resultado | Tiempo |
|---|---|---|
| 24 candidatos de personaje (forma de cabeza, color, ojos, accesorios al azar con semilla) | `candidatos_1.jpg`; fichas en `fichas/candidatos_1.json` | 4,5 min los 24 |
| Lámina completa de 6 candidatos a la vez, con cabezas para el motor | `lamina_cand_1_03.jpg`, `lamina_cand_1_05.jpg` (dos de las seis) | 8 min las seis; 2 a 6 min cada una |
| Lámina de los 3 entornos que ya existen | `lamina_entorno_tienda_de_videojuegos.jpg`, `…patio_tienda_de_computadoras.jpg`, `…ciudad_de_carton.jpg` | 35, 39 y 73 s |
| 3 entornos nuevos desde una ficha (observatorio, tienda de teléfonos, centro de datos) | `lamina_entorno_prueba_*.jpg`; fichas en `fichas/entornos_prueba.json` | 30, 34 y 43 s |
| Entorno de carga máxima: 60 piezas | `lamina_entorno_prueba_carga_maxima.jpg` | 48 s |
| Tin, Tan y el rival en 4 universos | `../2026-12-05_universos_y_fondos_reales/` | 11 min los cuatro (3,5 a 7,5 min cada uno) |
| El elenco de cada universo sobre 4 fotos reales | la misma carpeta | 52 s las cuatro |

## Lo que la revisión automática comprueba

- Contraste de la cabeza y de la línea contra el fondo de las tres paletas del motor.
- Que el color de cabeza no quede a menos de 25° de tono del de Tin, Tan o el rival, ni del de otro candidato, y cuánto
  se parecen las siluetas a 90 px de alto (la miniatura). Más de 80 % de parecido con el elenco es error.
- Dos accesorios en lo alto de la cabeza; cabeza redonda sin accesorios.
- En entornos: piezas repetidas, fuera del ancho, que tapan la marca de Tin y Tan o la franja de subtítulos, y que haya algo que se rompa.

No sustituye mirar la lámina: no sabe si un personaje es feo, si da miedo o si se parece a uno ajeno.

## Mis límites hoy

**Personajes**
1. **Solo la familia de palitos:** cabeza de una forma (10 formas), cuerpo de palitos, 5 tipos de ojos, 31 accesorios.
   Un animal, un objeto con cara, una mascota con volumen o una persona no salen de aquí.
2. **Los tipo Tiky, Lumi o Spike** (orgánicos, con volumen) piden generación con IA: créditos, cotización y el sí del
   dueño. Higgsfield no está conectado en esta conversación: hoy no puedo ni cotizar.
3. **Cuatro estilos** (tinta, papel, collage, neón). Bloque e isométrico están escritos a mano solo para Tin, Tan y el rival.
4. **El estilo oficial de `palitos.py` no es de ficha:** «tinta» es el más cercano, no es idéntico.
5. **Vistas:** frente, perfil y espalda. No hay tres cuartos ni cenital.
6. **Poses:** las de `palitos_variantes.py`. Una pose nueva es código, no dato.
7. **En el motor:** las cabezas por paleta se generan, pero no las probé dentro del motor; y dar de alta un personaje
   nuevo pide editar `escena.html` a mano (Producción). Las expresiones de la fábrica (feliz, curiosidad, sorpresa,
   duda) no son las mismas que usa el motor (eureka, risa, concentrado).
8. **Lento para lo que es:** cada celda tarda segundos. La lámina completa, minutos.
9. **Defectos vistos y no corregidos:** las orejas de perfil dibujan una sola; los auriculares de perfil son una mancha;
   uno de cada tres candidatos sale con una varita en la mano, que se confunde con el lápiz de Tin: hay que cambiarle la forma.

**Entornos**
1. **Solo cajas:** 21 piezas de utilería hechas de cajas. Nada curvo, nada con textura dibujada, nada con letrero.
2. **Una sola disposición:** piso, pared de fondo, piezas a los lados. No hay interiores con techo ni desniveles.
3. La revisión no mide todavía el contraste de cada pieza contra los personajes.
4. Necesita Node y un navegador (Edge) en la máquina.

**Fondos reales**
1. Imagen fija. Video de fondo, cámara que se mueve y pasar detrás de un objeto: Producción.
2. Piso, escala y dirección del sol se ponen a ojo en la fila de la foto.
3. La figura no toma la luz del lugar.

**Método**
1. Ningún candidato pasó por `afinador-de-personajes` ni `revisor-de-atencion`: la fábrica da la primera vuelta, no la ficha.
2. Los tokens de cada paso no están medidos.
