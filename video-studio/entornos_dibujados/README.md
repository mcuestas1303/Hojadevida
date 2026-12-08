# Entornos dibujados: lo que se produce en estilo cuaderno

> **Versión 0.1 · 2026-12-05 · Creador de personajes.** La otra mitad de «producir o integrar» (`MOTOR_DE_CONTENIDO.md`,
> 9g): lo que no se integra de un banco se dibuja aquí, con `herramientas/cuaderno_espacio.py`. 0 créditos.

## `espacio/` (piloto del universo, orden `comercial/2026-12-05_orden_piloto_universo.md`)

| Archivo | Qué es | Tamaño | Nota |
|---|---|---|---|
| `moneda.png` | La galaxia vuelta moneda (remate del piloto v2): canto estriado, un aro y una espiral de dos brazos; sin cifra, letras ni cara. **Sin borde de tijera** (va después del cruce) | 1024 × 1024 | En la mano mide ≈ 0,62 R de cabeza (`bancos/pose/emociones.json`, `GES-tan-E10-3`) |
| `caminante_1.png` … `caminante_4.png` | Pictograma a lápiz que camina, sin cara ni color: **no es un personaje**. Cuatro claves de marcha; la 1 y la 3 se ven iguales (es simétrico). Sin borde | 512 × 768 | Se usa pequeño, sobre la distancia dibujada |
| `tierra.png`, `marte.png`, `jupiter.png`, `sol.png`, `estrella_gigante.png` | Discos planos con línea de lápiz y borde de tijera | 1024 × 1024; el disco mide 956 px | Diámetros reales y razones en `escalas.json`. Se componen «lado a lado» en el motor |
| `nube_de_oort.png` | Cáscara de 1 500 puntos alrededor de un sol diminuto | 2048 × 2048 | En crema, para el negro. De puntos porque nunca se ha observado. Sin borde |
| `grupo_local.png` | Dos espirales grandes, una menor y unas cuarenta enanas como puntos | 3840 × 2160 | Esquema; **no está a escala** ni cada punto es una galaxia con nombre. Sustituye a la imagen de Commons, que no era apta |
| `laniakea.png` | Corrientes que bajan hacia un valle, límite a rayas y nuestra galaxia marcada en las afueras | 3840 × 2160 | Evoca lo que describe la fuente (Tully, Courtois, Hoffman y Pomarède, *Nature* 513, 2014); no copia su figura. Es una ilustración, no un mapa |
| `hoja_de_revision.jpg` | Los doce dibujos sobre el negro del espacio | — | Para mirar; incluye los guiños de `personajes/guinos/` |

## Reglas

- Es ilustración: el video no la presenta como foto ni como mapa medido.
- Lo que va sobre el negro sin borde (puntos y trazos) se dibuja en crema `#F3E9D2`; nunca en fucsia, que es del rival.
- Los colores de los discos son planos y apagados; el acento sigue siendo de Tin y Tan.
- Los personajes actúan en el negro, no encima del disco (`entornos_reales/README.md`, regla 0.1).

## Límites de hoy

- Todo es imagen fija; el giro, el paso y la escala los pone el motor.
- Los continentes de la Tierra son manchas, no un mapa. Los discos no tienen volumen ni sombra, a propósito.
- Ninguna pieza está probada todavía dentro de un plano con personajes: el contraste se mide al componer.
