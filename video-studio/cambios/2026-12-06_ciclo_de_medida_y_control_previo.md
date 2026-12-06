# Solicitud de cambio: causa de las vueltas del piloto y ciclo de medida (2026-12-06)

- **Pidió:** el dueño, en la conversación del Equipo de producción audiovisual, al autorizar el arreglo del piloto TIN-EN-L-001.
  Textual: «Si arreglalo pero necesito que identifiques que es lo que esta causando esos problemas y sistematices los procesos o
  hagas los loops para q eso no este pasando llevas mas de 1/2 dia intentando trabajar en eso».
- **Estado:** aplicado. **Costo: 0 créditos.**

## Qué estaba causando el problema (cuatro causas, de mayor a menor)

1. **Cada medida «en seco» tardaba 48 minutos.** No grababa imágenes, pero igual pintaba el borde de papel de los tres muñecos en
   cada fotograma (28 pasadas de un lienzo de 1024 px por personaje). Con cinco medidas completas se fue medio día. **Arreglo:** en
   seco y en los fotogramas que no se graban ese borde no se pinta y la medida ensancha la silueta por su cuenta; el resultado es
   idéntico (comparado sobre 200 fotogramas) y la medida completa del piloto baja a **≈ 3,5 minutos**; una muestra de 24 fotogramas
   sueltos de todo el video, a ≈ 4 minutos.
2. **Los controles se corrían a mano, uno por uno, y los de imagen quedaban para después del render largo y de la firma.** Así,
   continuidad (174 k) encontró lo que un programa veía gratis. **Arreglo:** `herramientas/control_previo.py <proyecto> <carpeta>`
   corre todos de una vez y dice LISTO PARA EL RENDER o LISTO PARA FIRMAS; sin eso no hay render largo ni firma.
3. **Los controles tenían huecos.** Quien tenía «salida declarada» quedaba eximido de «cortado por el borde» (Tin quedó cortado
   120 fotogramas); los objetos de paso estaban eximidos de «aparece de golpe»; nada medía el tono plano final ni el rival sobre
   una lámina de su mismo tono; nada medía el lápiz suelto contra la cabeza del rival. **Arreglo:** comprobaciones 14, 15 y 16 de
   `control_de_personajes.py`, el lápiz en la 12, y `forma.json` del proyecto con el tono plano de apertura y cierre. Probadas
   contra el render fallido: dicen NO PASA donde falló.
4. **Errores de guion que esas comprobaciones habrían atrapado:** la cámara se aleja hasta el último fotograma y volvía a alcanzar
   a Tin, que había «salido» solo hasta el borde de antes; cinco objetos nacían o se apagaban dentro del cuadro, o cruzaban a más
   de 31 px por fotograma; el rival se lanzaba a través de la estrella roja; el lápiz de entrada nacía sobre la cara del rival.

## El ciclo desde ahora (va al método 2, sección 0d)

guion → medida en seco (3–4 min) → `control_previo.py` → corregir → repetir **hasta LISTO PARA EL RENDER** → muestra de fotogramas
sueltos de lo tocado → un render largo → `control_previo.py` otra vez (**LISTO PARA FIRMAS**) → componer → firmas.
**Regla que cierra el ciclo:** todo fallo que encuentre una firma o el dueño y que un programa pueda ver se convierte primero en
comprobación de `control_previo.py`, se prueba que dice NO PASA sobre la pieza fallida, y recién entonces se corrige la pieza.

## Qué toca de lo ya definido

| Qué | Efecto |
|---|---|
| `motor_de_accion/render.js`, `escena.html`, `jugadas2.js` | Medida en seco rápida; el motor mide entrada, salida, velocidad y color de cada lámina, y el lápiz contra el rival |
| `herramientas/control_de_personajes.py` | Comprobaciones 14, 15, 16 y lápiz sobre el rival; el agarre exime el solape mientras sostiene |
| `herramientas/control_empalme.py` | La estrella de un golpe no cuenta como aparición |
| `herramientas/control_previo.py` (nuevo) | Una sola orden para todos los controles |
| Puerta de presentación | **No se tocó.** Si el dueño quiere que la puerta exija además el control previo, lo dice y se cambia |
| Piezas ya firmadas (bloques A, B, C) | No se tocan |
