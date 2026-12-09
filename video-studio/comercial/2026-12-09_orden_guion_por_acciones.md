# Orden del Motor a Producción: guion por acciones (v1.0, 2026-12-09)

- **Visto del dueño (2026-12-09):** a «¿Das el sí para construir el guion por acciones y hacer con él este video?»
  respondió «Sí, construilo». Alcance: construir la herramienta y hacer con ella el video «océano profundo», a 0 USD.
  **No cubre:** pagar, instalar programas, rehacer una pieza ya presentada ni publicar.
- **Por qué:** `costos/2026-12-09_reinvestigacion_produccion_en_masa.md`. El piloto de 88 s tomó 5 días; 43 % de los
  minutos en el guion de coordenadas a mano (7 pasadas) y 55 % de los tokens en firmas.
- **Regla de la técnica (dueño, 2026-12-09):** si el oficio dice que algo de esta orden se hace mejor o más barato de
  otra manera, Producción lo dice antes de hacerlo, con cuánto ahorra. No se cumple en silencio una orden peor.

## 1. Qué se construye (en este orden; cada entrega se usa antes de pasar a la siguiente)

| # | Entrega | Qué es | Hecho cuando |
|---|---|---|---|
| E1 | Motor que pinta por partes igual | Arreglos ya probados en copia: sprite a lienzo al cargar y borde previo de los calcos; `lar`, `mano`, `pie` al cargar el banco | Una escena pintada sola sale byte a byte igual que dentro de la pieza (caso en `probar_controles`) |
| E2 | Guion por acciones | Archivo de datos por escena: quién, qué acción, hacia dónde, anclado a qué palabra o marca de la voz. Un compilador lo convierte al guion que el motor ya entiende | El compilador regenera un tramo del piloto v2 a partir de acciones y pasa sus controles |
| E3 | Biblioteca de acciones y tomas | Acciones con parámetros (caminar, señalar, mirar, caer o hundirse, nadar, asustarse, temblar, esperar, encender luz) y tomas (descenso con regla de profundidad, oscurecer por tramos, dato en pantalla). **Los verbos son generales**; se construyen solo los que este video usa | Hoja de muestra de cada acción y toma, firmada una vez por los cinco oficios (puerta por molde) |
| E4 | Tiempos desde la voz | Las anclas del guion se resuelven con las marcas de la toma (`tiempos_de_toma.py`) | Cambiar la toma de voz no obliga a tocar el guion |
| E5 | Pintado por escena con memoria | Cada escena se pinta sola; se repinta solo la que cambió; `control_de_mezcla.py` arma | Cambiar una escena repinta esa escena y nada más |
| E6 | Animática | Borrador barato con voz, poses clave y textos, sin pintar fino | El dueño la ve **antes** de pintar; sin su visto no se pinta |
| E7 | Cadena en un comando | Del guion por acciones al video con controles y puerta | Un comando, sin editar código a mano |

## 2. Lo que no cambia

Motor three.js, banco de poses, láminas, controles, puerta de presentación, voz de Gemini en nivel gratuito, línea
visual aprobada del piloto, firma del lápiz bumerán, subtítulos en español quemados, ninguna pista .srt.

## 3. La pieza con que se mide

- **Tema:** océano profundo. **Forma:** «El viaje» (un descenso), no comparación. Hechos:
  `comercial/2026-12-09_hechos_oceano_profundo.md`; solo se usan los de dos fuentes.
- **La orden de la pieza** (paradas, datos, duración, partitura) llega aparte, cuando estén las segundas fuentes y
  Studio. E1 y E2 no dependen de ella: se empieza por ahí.
- La forma «sin palabras» queda para una pieza posterior; esta lleva voz para poder comparar con el piloto.

## 4. Topes y medida

- **Tokens:** el dueño avisó el 2026-12-09 que la semana va en más del 50 % del límite. Sin agentes de firma sobre la
  pieza entera: firmas sobre las hojas de E3 y, en la pieza, solo sobre escenas con algo no firmado, más una hoja de
  contacto. Sin relevos innecesarios entre conversaciones: lo que sea cuenta fija se corre como programa.
- **Máquina:** ninguna pasada de pintado de más de 45 minutos sin avisar al Motor.
- **Registro:** una fila por paso en `costos/registro.csv` (minutos, tokens, pasadas), separando **herramienta** (se
  paga una vez) de **pieza** (se repite). Se compara contra el piloto v2: 1.392 minutos y ≈ 5,96 M de tokens.
- **Variación:** al cerrar, contar tipos de toma y acciones distintas de la pieza; es el control contra «parece hecho
  con plantilla».

## 5. Cuándo se detiene y se le lleva al dueño

1. La animática (E6): la ve y da su visto antes de pintar.
2. Cualquier pago, instalación o cuenta nueva.
3. Rehacer algo después de presentado.
4. Si E2 o E3 no bajan el trabajo a mano: se dice con el número, no se sigue por inercia.

## 6. Qué entrega Producción al Motor

Al terminar cada entrega: qué quedó, minutos y tokens, qué falló y qué propone cambiar. Al final: la tabla comparada
con el piloto y su propia lectura de si el método sirve para producir en serie.

## 7. Cambios aceptados (v1.1, 2026-12-09) — propuestos por Producción con la regla de la técnica

1. **E1 se prueba con una escena corta** (≈ 150 fotogramas con un estirón de pose y un calco): entera, sola y sola con
   vecinos, las tres byte a byte iguales. ≈ 10 min de máquina en vez de ≈ 80.
2. **E4 va dentro de E2:** el compilador lee las marcas de la voz desde el primer día. Ahorra una pasada de compilador
   (≈ 60 min y ≈ 150 mil tokens, estimado de Producción).
3. **E6 (animática) va antes de la firma de E3** y sale del motor en seco (`SECO=1`, ≈ 0,2 s por fotograma) más
   `componer_canal`; no es un programa nuevo. El dueño la ve antes de que los cinco oficios firmen la biblioteca.
4. **Aviso:** después de E1, una corrección de imagen del piloto v2 se pinta con el motor de 7c6a732 desde una copia,
   porque el arreglo del sprite cambia el filo de las cabezas una fracción de píxel. El dueño ya vio el piloto
   («Ya la vi, sigamos») y no pidió cambios.

Orden que queda: E1 → E2 con E4 → E6 → E3 → E5 → E7. Estimados de Producción (herramienta, una vez): E1 ≈ 60 min y
≈ 150 mil tokens; E2 con E4 ≈ 180 min y ≈ 450 mil tokens, probado regenerando el tramo 2 del piloto en seco.
