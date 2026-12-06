# Guiños vivos: cómo se dibujan

> **Versión 0.1 · 2026-12-05.** Regla de aspecto pedida por el Motor para `MOTOR_DE_CONTENIDO.md`, 9h. La regla del
> dueño está textual en `REGLAS_CEREBRO.md`. Qué guiño va en cada video lo decide el Motor con su investigación; aquí
> solo está cómo se ve. Norma de partida: no está probada en un video ni medida con estadísticas.

Un guiño es un detalle de fondo que conecta con algo que la gente ya trae en la cabeza. Nadie lo nombra ni lo señala:
se descubre.

## 1. Dos clases, dos maneras de dibujar

| Clase | Qué es | Cómo se dibuja | Por qué |
|---|---|---|---|
| **De broma** | No está ahí de verdad (una camioneta en Marte) | **Siempre en estilo cuaderno:** cajas y línea de tinta, como la utilería. Nunca foto, nunca empalmado como si fuera real, nunca con la sombra y la luz de la foto | Si se ve real, el video afirma un hecho falso. Dibujado, se entiende que lo puso el Cuaderno |
| **Real** | Está ahí de verdad y tiene fuente (un vehículo explorador en Marte) | Recurso integrado con licencia y su fila en `entornos_reales/fondos.json`, o dibujo. Si alguien lo menciona, el dato lleva su fuente | Es parte del lugar, como el fondo |

Sobre un fondo real, el guiño de broma lleva el mismo **borde blanco de tijera** que los personajes: es otro recorte de
papel puesto encima.

**Una sola mano por video:** si en un video hay guiños de broma y reales, los reales también se dibujan en estilo
cuaderno, para que todos se lean como hechos por la misma mano. El recurso integrado queda para cuando el guiño real es
el único del video o es parte del fondo. Que sea real se sostiene con su fuente en la ficha, no con el acabado.

## 2. Marcas y personas: se evoca, no se reproduce

- **Nunca:** logotipo, nombre escrito, tipografía de la marca, cara, caricatura reconocible ni nombre de una persona real.
- **Sí:** la silueta y un rasgo. Tiene que poder leerse también como el objeto genérico.
- **Sin colores de marca:** el guiño usa los neutros de la hoja; el acento es de los personajes.
- **Nada denigrante:** el guiño no se burla de la marca ni de la persona ni la hace quedar mal. Está, y ya.
- Si solo se entiende con el logotipo, **no es un guiño: es una marca**, y no va.

Los dos ejemplos del dueño:

| Guiño | Cómo se evoca | Lo que no lleva |
|---|---|---|
| **Camioneta angular** | Una cuña de caras planas hecha con cuatro o cinco trazos rectos: techo en pico, una sola línea de la trompa a la cola, ruedas como dos círculos, una raya de luz delante. En gris de papel, sin brillo | Emblema, nombre, raya de luces copiada al detalle, proporciones calcadas |
| **Bandera de empresa de cohetes** | Un asta con bandera lisa y dentro un cohete de palitos (un triángulo y una raya de estela) o una equis hecha con dos trazos de lápiz. Clavada torcida, como la puso alguien con prisa | Letras, el logotipo, sus colores |

## 3. Tamaño y lugar

| Qué | Regla |
|---|---|
| Tamaño | Entre 0,6 y 1,2 cabezas de alto. Más chico no se lee en el teléfono; más grande deja de ser fondo |
| Lugar | En el tercio lejano del plano, al lado contrario de donde se mira. Nunca detrás de una cabeza, sobre la marca de Tin y Tan ni en la franja de subtítulos |
| Contraste | Menor que el de los personajes: se lee, pero no tira del ojo. Sin acento, sin movimiento propio, sin sonido |
| Tiempo | Visible al menos 1,5 s seguidos. Nunca en el plano del golpe ni mientras se dice el dato |
| Cantidad | Uno por plano y como mucho tres por short |
| Actuación | Nadie lo mira, lo toca ni lo nombra. El rival puede pasarle por delante |

## 3b. Guiños dibujados

Todos salen de `herramientas/cuaderno_espacio.py` (una sola mano: trazo de lápiz con temblor, relleno plano y borde de
tijera; 15 s y 0 créditos los trece dibujos). PNG con transparencia en `personajes/guinos/`.

| Guiño | Clase | Archivo | Cómo evoca | Lo que no lleva |
|---|---|---|---|---|
| Camioneta angular | broma | `camioneta_angular.png` (1024 × 512) | Cuña de caras planas con caja trasera, una línea de trompa a cola, raya de luz | Emblema, nombre, colores |
| Banderín | broma | `banderin.png` (512 × 768) | Asta torcida, bandera lisa con un cohete de palitos | Letras, logotipo |
| Descapotable con maniquí | real | `descapotable_maniqui.png` (1024 × 512) | Descapotable bajo en rojo apagado; maniquí de palitos con cabeza lisa, sin cara | Marca, emblema, traje reconocible |
| Telescopio de espejo hexagonal | real | `telescopio_hexagonal.png` (768 × 768) | Dieciocho hexágonos en mostaza apagado y parasol por capas | Insignias de agencia |
| Sonda con disco dorado | ilustración del dato (parada 5) | `sonda_disco.png` (1024 × 768) | Plato, dos brazos y un disco mostaza en el cuerpo | Nombre, insignias |

Aviso que sigue en pie (lo dio el Generador): la camioneta y el descapotable evocan a empresas de una misma persona
real. El dueño decidió que entren los dos; van en planos distintos y nadie los mira ni los nombra.

Primera prueba de empalme (Producción, 2026-12-05): la camioneta salió a 0,25 cabezas y no cumplía el tamaño; se corrige
al rango de la tabla. El tamaño se mide contra la cabeza de Tin en ese mismo plano, no contra el ancho del cuadro.

## 4. Control

- El guiño entra en la definición del plano, con su clase (de broma o real) y, si es real, su fuente.
- Pasa el filtro de políticas del motor (5b) como cualquier otro elemento: marcas, personas y controversia.
- Va al registro de continuidad si vuelve a salir: un guiño repetido se dibuja igual.
- Límite de hoy: la fábrica dibuja con cajas. La cuña y la bandera salen bien; un guiño con curvas o con textura, no.
