# Cotización: el video del universo (TIN-EN-L-001 v2) como Short

Pedido del Motor del 2026-12-22 (commit 3ccb681). Dueño, textual: «Necesito que elimines el video del universo y lo publiques como short». Después eligió «Privado». Esta es solo la cotización; no se produce nada sin el sí del dueño.

Pieza de origen: `Canal YouTube/entregas/TIN-EN-L-001/video.mp4`, sha `2fe6e91d2bd3`, 1920x1080, 88,4 s (2652 fotogramas).

## Formato elegido: 9:16 (1080x1920), pieza entera de 88,4 s

- **Por qué vertical y no cuadrado:** el Short ocupa la pantalla completa del teléfono. Un cuadrado deja dos franjas vacías en el feed. Además ya tenemos el método probado con TIN-EN-S-011, el Short del océano: ventana cuadrada que sigue a Tin y Tan, gancho arriba y subtítulos abajo. Las franjas de arriba y de abajo se usan para el texto, así que no se pierde imagen.
- **Por qué entero:** dura 88,4 s, menos de 3 minutos, y el pedido es publicar esa misma pieza. No se corta la historia.
- **Lo que no se corta:** a Tin y a Tan los sigue la ventana. La firma del lápiz queda en la ventana al principio y al final. En los planos abiertos, donde el rival o la escala quedan lejos, la ventana se abre más de 1080 px y achica la imagen en vez de cortarla. El programa falla solo si un personaje se sale.
- **Subtítulos:** no se recortan los quemados, porque quedarían mochos en los costados. Se vuelven a poner desde los fotogramas limpios, en dos renglones como máximo y por encima de los botones de Shorts (nada debajo de y ≈ 1540). Las palabras son las mismas del largo aprobado.

## Qué se recorta y qué se rehace

| Parte | Qué pasa | Costo |
|---|---|---|
| Imagen de Tin, Tan, el rival y el espacio | Se recorta de los fotogramas ya pintados (`render_v2c`, más los del paso por partes). **No se repinta nada.** | 0 créditos |
| Voz, música y efectos | Se reusa la mezcla aprobada tal cual. No cambia ningún tiempo, porque la pieza va entera. | 0 |
| Subtítulos en español | Se rehace su lugar y su corte en renglones, con el mismo texto | tokens |
| Rótulos de cifras («≈ 20 km», «Heliopause»…) | Se redibujan en la franja de arriba, como en S-011, para que no queden cortados | tokens |
| Gancho de arriba | Texto nuevo, que lo da el Generador, igual que con S-011 | del Generador |
| Miniatura 1080x1920 y entrega | Nuevas | tokens |
| Paquete de publicación (título y descripción de Short) | **No es de Producción:** lo hace el Generador; publica el Manager | aparte |

Ajuste chico de herramienta: `recorte_vertical.py` hoy toma la voz de una lista de tramos. Para esta pieza tiene que poder tomar la mezcla ya hecha y unir dos carpetas de fotogramas. Va en `herramientas/`, no en la carpeta del video.

## Costo

- **Créditos: 0.**
- **Tokens: ≈ 270 mil (rango 230 a 330 mil). Tope: 330 mil.** Aviso al Motor si se llega al 80 % (≈ 265 mil).

| Paso | Tokens |
|---|---|
| A. Ajuste de herramienta (mezcla hecha, dos carpetas, rótulos a la franja) y prueba de que la pintura base coincide con la pieza aprobada | ≈ 50 mil |
| B. Plan de recorte: un bloque por parada (diez), más apertura y cierre, ancho de ventana y rótulos | ≈ 70 mil |
| C. Muestras en hoja, arreglos y render (≈ 25 min de máquina) | ≈ 45 mil |
| D. Controles automáticos (sonoridad, texto, subtítulos, color, personajes en ventana) y una sola vuelta de los cinco oficios | ≈ 85 mil |
| E. Puerta, miniatura, entrega y notas | ≈ 20 mil |

Máquina: ≈ 30 a 40 min en total.

Referencia: S-011 midió ≈ 69 mil solo en la revisión; la conversación principal no se midió. Esta vez se mide.

## Lo que queda abierto

- El gancho y el paquete de publicación del Short: Generador.
- Si la pieza de Short y el largo privado conviven, o qué se dice del largo, lo decide el Motor con el Manager.
- El remake TIN-EN-L-003 sigue aparte y sin aprobar.
