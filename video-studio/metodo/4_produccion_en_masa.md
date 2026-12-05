# Producción en masa — sistemas para hacer más videos, con menos errores y al menor costo

> **Origen:** pedido del dueño (2026-12-04): «Necesito que crees sistemas para que podás producir en masa; nos tardamos
> demasiado produciendo un video y cometés muchos errores; necesito producir en masa y con el menor costo posible».
> Versión 0.1, del Equipo de producción audiovisual. Lo que ya existe se dice; lo demás es plan con su medida.

## 1. Dónde se va el tiempo hoy (medido en el short 5, no estimado)

| Qué pasa | Dato | Por qué cuesta |
|---|---|---|
| Cada short es una pelea escrita a mano | Guion del short 5: 304 líneas de coordenadas, ≈ 25 planos | Cada posición, cámara y fotograma se decide de cero |
| La animática se corrige muchas veces | v0: 29 fallos · v1: 19 · v2: 22 · v3: 0 tras seis pasadas · v4: otras cinco | Mover a un personaje rompe otro plano; se descubre midiendo |
| El control pasa y la imagen está mal | v3 con 0 fallos y diez defectos a la vista en las hojas | El control no mide lo tapado por el decorado, ni si un objeto está en escena, ni el tamaño |
| Errores de mano | Un comentario se tragó la línea que metía el paquete en la escena; una lista mal armada lanzó 930 fotogramas en vez de 167 | Pasos manuales repetidos en cada vuelta |
| Las revisiones cuestan más que la imagen | Short 2: ≈ 1,3 M de tokens en firmas, perfil y renders · Short 3: ≈ 2,3 M | Cinco oficios leen cada versión completa |
| No se sabe cuánto cuesta | Shorts 4 y 5: «tokens sin medir» en `consumo.md` | Sin medida no se puede abaratar |

**Conclusión:** lo caro no son los créditos (≈ 3 por short, la voz); es el trabajo a mano y las vueltas. Producir en masa
exige dejar de escribir cada video y pasar a **armarlo con piezas ya aprobadas**.

## 2. Los sistemas, en orden de construcción

| # | Sistema | Qué ahorra | Estado |
|---|---|---|---|
| S1 | **Cadena de un comando** — `herramientas/cadena_animatica.py`: revisa el guion, pasada en seco, control y, solo si pasa, hojas y copia a `07_revision/`. Se detiene en el paso más barato que falle | Los pasos a mano de cada vuelta y sus errores; ≈ 1 min por vuelta sin hojas | **Hecho (2026-12-04)**, usado para cerrar la animática v4 del short 5 |
| S2 | **Control que ve lo que hoy solo se ve en las hojas:** personaje tapado por el decorado, objeto clave que no está en escena o no se ve, altura mínima de personaje por plano, contenido de los planos de detalle | Las vueltas de hojas (≈ 4 min y una lectura completa cada una): de varias a una | Por hacer. Regla ya vigente: defecto medible → prueba del control |
| S3 | **Molde de short por receta:** el video se describe en ≈ 40 líneas (tema, datos, entorno y una lista de escenas del banco) y el guion de coordenadas se genera solo. Cada escena del banco trae su coreografía **y su cámara** ya medidas | El grueso: escribir y depurar 300 líneas por video. Un short nuevo con escenas ya aprobadas debería pasar el control a la primera o segunda | Por hacer. Se saca del short 5 cuando pase la puerta (una pieza solo entra al banco si pasó en un video real) |
| S4 | **Lotes:** un entorno por tanda de 3 a 5 shorts; las voces de la tanda se cotizan y se generan juntas; la revisión de los oficios se hace sobre el molde y las escenas nuevas, no sobre lo que ya firmaron | Entornos (uno en vez de cinco), cotizaciones y lecturas repetidas | Por hacer; la parte de las firmas necesita el sí del dueño (sección 4) |
| S5 | **Medidor de costo:** la cadena anota tiempo por paso; cada fase anota tokens y créditos en `consumo.md` | Saber qué abaratar; hoy está «sin medir» | Tiempo: hecho en S1. Tokens: por hacer |

**Meta medible (hipótesis, se revisa a los 5 videos):** con S2 y S3, un short con escenas del banco llega a animática en PASA
en ≤ 2 pasadas (hoy: 11) y el costo de créditos se mantiene en ≈ 3 por short (solo la voz).

## 3. Reglas que salen de aquí (rigen ya)

1. Ninguna vuelta de animática se corre a mano: se corre la cadena (S1).
2. Las hojas se sacan solo con el control en PASA; para comprobar un arreglo, solo el tramo (`--tramo`).
3. Nada se escribe detrás de un comentario en la misma línea de código (lo detiene el paso 0 de la cadena).
4. Una escena nueva se escribe pensando en el banco: parámetros arriba (quién, dónde, hacia qué lado), no números sueltos.

## 4. Lo que es decisión del dueño

- **Cuánto varía cada video.** El molde abarata porque repite estructura (mismas escenas en otro orden, otro entorno,
  otros datos). El pedido en revisión `cambios/2026-12-04_menos_numeros_mas_narrativa_y_tecnicas.md` (técnicas de animación
  cambiantes) va en sentido contrario: cada técnica nueva es trabajo a medida. Las dos cosas caben si las técnicas nuevas
  entran **una por tanda** y pasan al banco; no caben si cada video estrena una.
- **Firmas por video o por molde.** Hoy los cinco oficios firman cada pieza (puerta de presentación). Firmar el molde y las
  escenas nuevas, y dejar al control automático lo ya firmado, baja el costo de revisión; no se cambia sin su sí.
