CORREGIR

# Revisión de fotografía — short 5 «GTA 6 on PC», v1 (paso A9b)

Pieza: `06_final/tin_y_tan_short05_v1.mp4`, sha256 `75ed375c3fe9…`, 930 f, 31,0 s, 1080×1920. Firma: director de fotografía, 2026-12-05.

## Qué revisé y con qué límite

- Las ocho hojas `hoja_v1_00` a `hoja_v1_07` (un fotograma de cada 6, más f702–f712 del pico), `control_encuadre_v1.md`, el comienzo de `medidas_composicion.json`, mi sección 3 y 3b de `direccion.md` y las decisiones de producción del 2026-12-05.
- **Límite:** son hojas reducidas, no video. No juzgo velocidad de movimiento, fluidez ni el parpadeo real de los destellos (me apoyo en `medidas_composicion.json`). Los hex que cito son a ojo sobre miniaturas, no medidos. Los contrastes de texto se ven altos y no los medí.

## Las siete decisiones

1. **Capa de datos en paleta B: BIEN.** Tarjeta oscura con letra papel y placa cian con letra azul noche se leen limpias en todas las hojas (f96–f180, f378–f570, f732–f798, f822–f894). El cian aparece solo en placas, barras y subrayados de marca, nunca en personajes ni en el pico. El subrayado debajo de la letra se lee bien («Rockstar», «PlayStation 5», «Xbox Series X|S»). El acento está contenido.
2. **Portada con tarjeta opaca: BIEN.** f0–f24 y f900–f924 dejan la pared y la cornisa tapadas, y la tarjeta se lee a golpe de vista. Tin y Tan quedan enteros y en sus colores. La pestaña queda casi tapada, pero el asterisco ya se estableció en f30–f700 y el segundo (f840) se reconoce.
3. **Tarjeta de medidas de dos renglones: BIEN.** En f528–f570 las dos barras, cifras y fechas se leen. La tarjeta no tapa caras de Tin ni de Tan (cabezas desde y ≈ 840). Aviso menor, f504–f522: la cabeza del rival queda detrás de la tarjeta; solo se ve la silueta abollada en la persiana (el golpe f484 ya pasó), así que no bloquea.
4. **Pico, estructura de destellos: ACEPTABLE.** f702–f703 con inversión solo sobre la caja: Tin y Tan conservan sus colores (naranja y verde azulado se ven iguales que en f700–f726). Las radiales finas de f708 y el claro con máscara circular de f709–f712 (≈ 20 % del cuadro, translúcido) respetan ≤ 30 % y ≤ 0,45. Sin blanco puro a pantalla completa. Por hoja no veo problema; el límite de 3 por segundo no lo puedo comprobar y me remito a `medidas_composicion.json` (pasa). El cuadro invertido muestra la estrella amarilla en azul (inversión); es esperable y dura 2 f.
5. **Tarjeta «not from Rockstar» sobre la cabeza del rival, f678–f696: ACEPTABLE.** La cabeza fucsia queda justo debajo del borde de la tarjeta (nace en y ≈ 680; el borde cae en ≈ 620–640). Se tapa el rizo «?», no la cabeza, y el objeto a mirar (la caja fucsia y la punta de la regla) está entero. No bloquea. Aviso: la dirección pedía sin dato ni subtítulo desde f695 (silencio de imagen antes del toque). En f696 siguen tarjeta y subtítulo, y en f726 sigue el subtítulo; en f726 la tarjeta ya no está. Es una diferencia de 1 a 2 fotogramas con la voz, no bloquea.
6. **Tamaño en generales: ACEPTABLE.** Los ocho planos de 12,9–15,6 % (en vez de ≈ 18–19 %) se ven pequeños en f230–f295, f374–f437, f726–f798 y f840–f894, pero el naranja con visera y el verde azulado con rodete se identifican por color y silueta. Los planos de reconocimiento (f300–f324 detalle, f438–f449 héroe, f450–f499) son grandes y claros. Es una mejora, no un bloqueo.
7. **Bola de fuego azul grisácea: BLOQUEA.** Ver hallazgo abajo.

## Hallazgos con fotograma

**B1 (bloquea): el fuego no tiene los colores fijados, ni siquiera cálidos.**
- f708 (radiales), f714 y f720: la explosión es un racimo de esferas azul grisáceas con borde claro, sin núcleo `#FFE45C` ni borde `#B81414`. Se lee como una pila de bolas o escombro, no como fuego. Lo mismo, pero con inversión, en f702–f703 (disco con beige y estrella azul).
- f344–f372 (plano 12, «primera luz cálida», fuego pequeño en las cajas): solo veo chispas amarillas (puntos) cayendo; no distingo ninguna llama plana en las cajas. En f378–f437 («fuego pequeño a la derecha») tampoco aparece.
- Contradice de forma visible la dirección 3.1 («el fuego es la única luz cálida del video y llega con el peligro; plano, dos tonos con escalón duro») y 3b (fuego declarado aparte como efecto). El pico es el clímax y el momento de máxima retención (f735 mide justo después): sin la luz cálida, el contraste «frío todo el video → cálido en el peligro» no existe y la tensión del pico pierde su señal.
- Por qué es bloqueo y no gusto: la regla ya estaba escrita con hex y el cambio es de color de dos constantes del fuego en `video.py`, no de animación ni de cámara.
- Corrección mínima: pintar el fuego del pico (f704–f726) y el fuego pequeño (f344–f437) con núcleo `#FFE45C` y borde `#B81414`, plano, dos tonos con escalón duro. Si el azul gris es el humo o polvo y el fuego va debajo, subir el fuego por delante. Mantener fuera del rival (sin rojo sobre su cuerpo) y el borde rojo a ≤ 1/4 del cuadro. Después correr de nuevo `comprobar_destellos` (el amarillo cálido eleva la luminosidad en f704–f712) y repasar f704–f712 en una hoja.

**Revelado, f733–f799 (no puedo confirmarlo en hojas):** no veo el humo grueso con contorno que «despeja»; solo veo un charco marrón `#9A6A45` en el suelo (que sigue hasta f894). Si el humo está en el render y es muy tenue, informar; si no está, es el mismo defecto de efectos del B1. Lo dejo como pregunta a animación, no como bloqueo.

## Lo que está bien

- Hay luz fría y plana en todo el video, sin tinte en los personajes; los colores de identidad se conservan. Tan lleva contorno claro y se separa del suelo. El rival es fucsia neón (enmienda del 2026-11-27), el único tono saturado de la escena, y se separa del cian por forma y por zona.
- El cian solo está en la capa de datos. No hay cian en el pico ni en armas.
- Reparto del short 4 (subtítulo abajo, y ≈ 1376–1552) respetado en todos los planos; el panel es opaco. Ninguna cara cae en el subtítulo (f372–f420 y f630–f696 con el rival o Tan al borde, pero sin tapar la cara).
- Sin zoom, sin whip pan ni cámara lenta en edición. El borrón de f900 afecta a la escena y no a la tarjeta. Hay motivos claros: el monitor apagado en el centro (f0, f60–f300, f726–f924) y el lápiz como regla.
- Héroe abierto en f438–f449 (≈ 47 %); detalle en f300–f324 y f678–f696; subjetivo en f30–f45; general fijo con cielo libre en f576–f599.

## Correcciones que bloquean (lista mínima)

1. **B1:** fuego plano con núcleo `#FFE45C` y borde `#B81414` en el pico f702–f726 y en el fuego pequeño f344–f437. Después, comprobar destellos y repasar f704–f712.

## Mejoras que no bloquean

- M1. Plano 22 (f733–f799) y generales de f230–f295, f374–f437 y f840–f894: Tin y Tan a ≈ 13–15 % en vez de 18–19 %. Si se rehace el plano por B1, acercar un poco (≈ 10 %).
- M2. Ajustar el corte de tarjeta y subtítulo a f694–f695 y f727 (la dirección pide silencio de imagen en f695–f727).
- M3. Caja de tinta f630–f696: sale fucsia lisa llena, en vez de `#3A4570` con contorno lila (3.4). Es más fácil de ver; solo declarar el cambio.
- M4. f504–f522: levantar la tarjeta de medidas o bajar el encuadre para que se vea la cabeza del rival; hoy solo se ve la silueta abollada.
- M5. Humo del revelado: confirmar con animación que hay humo con contorno detrás de Tan.
