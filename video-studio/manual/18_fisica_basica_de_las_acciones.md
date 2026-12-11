# 18. Física básica de las acciones

Para qué: que la descripción de cada acción sea tan completa que **no quede duda al producirla** (dueño, 2026-12-11:
«la idea es que la descripción sea lo suficientemente detallada de manera que no exista duda al producir […] necesito que
busquemos una fuente donde sepas lo básico de qué sucede si vas a realizar algún tipo de acción bajo las leyes físicas,
además de todas las leyes que influyen en esta»).

Quién lo usa: el director de animación al escribir las acciones con el Generador (antes del «texto final»), Producción al
revisar (método 2, sección 0e) y el Motor al ordenar. Se lee junto con `metodo/inventario_de_produccion.md`.

## 1. Fuentes y qué tan firmes son

| Fuente | Qué aporta | Estado |
|---|---|---|
| Alejandro Garcia (físico, San José State University), curso «Principles of Animation Physics», SIGGRAPH 2012, y sus tutoriales de animationphysics.org | Tiempo y separación de una caída, inercia, fuerza y cantidad de movimiento, equilibrio y cambio de peso, cómo se crea una acción | Buscado el 2026-12-11; se leyó el temario y los resúmenes, no los tutoriales enteros |
| Michele Bousquet, «Physics for Animators» (libro, basado en los videos de Garcia) | Lo mismo, ordenado para animadores, y cuándo conviene romper la física | Buscado el 2026-12-11; no se leyó el libro |
| Cursos gratuitos «Basic Physics for Animators» y «Physics for Character Animators» (Canvas Network, de Garcia) | Presión y sustentación, ciclos y rotación, aplastar y estirar; sin matemática más allá de multiplicar | Buscado el 2026-12-11; temario |
| Science News y resúmenes de la American Physical Society sobre la entrada al agua en clavados (2020–2023); estudio de biomecánica de 2005 | Cómo nace la salpicadura: la cavidad de aire, el chorro central que sube después, por qué un clavado limpio casi no salpica | Buscado el 2026-12-11; resúmenes de congreso y prensa, no artículos revisados |
| Los doce principios de la animación (Thomas y Johnston) y Richard Williams, «The Animator's Survival Kit» | Anticipación, acción superpuesta, arcos, aplastar y estirar | De oficio; no se releyó para este capítulo. Ya están en el capítulo 04 |

Las cifras de la sección 3 salen de la fórmula de caída libre (distancia = ½ × 9,8 × tiempo²); son aproximadas («≈»).
Lo que diga «regla de oficio» no tiene fuente leída y se trata como hipótesis.

## 2. Las leyes que actúan en casi toda acción

1. **Gravedad.** Todo lo que no está apoyado cae, y cae cada vez más rápido: la separación entre fotogramas crece (1, 3,
   5, 7…). Nada baja a velocidad constante salvo dentro del agua.
2. **Apoyo y equilibrio.** Un cuerpo está quieto solo si su peso cae sobre lo que lo sostiene (pies, asiento, manos). Antes
   de moverse cambia el peso; si el peso sale del apoyo, se cae o tiene que dar un paso.
3. **Inercia.** Lo quieto tarda en arrancar y lo que se mueve tarda en frenar. Lo suelto (bufanda, brazos, lo que se lleva
   en la mano) llega tarde y se pasa de largo antes de asentarse.
4. **Acción y reacción.** Para ir hacia arriba se empuja hacia abajo; para lanzar hacia delante el cuerpo va hacia atrás.
   Todo empujón tiene de dónde empujar: sin suelo, borde o pared no hay salto.
5. **Cantidad de movimiento.** Lo pesado o rápido no se detiene de golpe: transfiere el golpe (lo que recibe se mueve, se
   dobla o suelta lo que lleva).
6. **El medio responde.** Aire, agua, polvo o papel reaccionan a lo que los atraviesa o los toca: se apartan, salpican,
   se levantan, se arrugan, y después vuelven a su sitio con retraso.
7. **Bajo el agua.** El agua frena (los movimientos son más lentos y redondos), empuja hacia arriba (lo liviano flota, lo
   suelto sube: pelo, bufanda, burbujas), aprieta más cuanto más hondo y se come la luz (primero los colores cálidos; a
   ≈ 200 m casi no queda luz y a ≈ 1 000 m, ninguna: hoja de hechos de TIN-EN-L-002).
8. **Luz y sombra.** Lo que alumbra tiene alcance y se apaga con la distancia; lo alumbrado tiene un lado claro y deja
   sombra. Una luz que no alumbra nada no se lee como luz.

## 3. Cuánto tarda una caída (a 30 fotogramas por segundo)

| Altura | Tiempo | Fotogramas |
|---|---|---|
| ≈ 0,5 m (de la mano al suelo, sentado) | ≈ 0,32 s | ≈ 10 |
| ≈ 1 m (de la mano al suelo, de pie) | ≈ 0,45 s | ≈ 14 |
| ≈ 2 m | ≈ 0,64 s | ≈ 19 |
| ≈ 3 m (trampolín bajo) | ≈ 0,78 s | ≈ 23 |
| ≈ 5 m | ≈ 1,0 s | ≈ 30 |

Dentro del agua no vale esta tabla: un objeto se frena al entrar y luego baja lento y parejo, a veces meciéndose.

## 4. La ficha de una acción: seis tiempos que se escriben siempre

Toda acción del prompt se describe con estos seis renglones. Si uno queda vacío, la acción no está descrita.

1. **Apoyo antes:** dónde está y sobre qué (de pie en la orilla, sentado en el borde con los pies colgando, flotando).
2. **Anticipación:** el movimiento contrario que la prepara (se agacha y lleva los brazos atrás; toma aire; mira el punto).
3. **Acción:** el gesto, con su trayecto (arco, no línea recta) y su duración en fotogramas.
4. **Contacto:** el fotograma exacto en que toca algo, con qué parte del cuerpo y en qué punto.
5. **Consecuencia en el medio:** qué hace el agua, el suelo, el aire o el objeto, cuánto dura y qué sonido tiene.
6. **Recuperación y reacción:** cómo queda él (pose final, lo suelto que se asienta) y qué hace el otro personaje.

## 5. Ejemplos resueltos

### 5.1 Tirarse al agua (hay que decir CUÁL)

| Manera | Anticipación | Entrada | Lo que hace el agua | Carácter |
|---|---|---|---|---|
| Clavado de cabeza | Se inclina, brazos al frente o atrás, empuja con las piernas | Manos, cabeza, cuerpo estirado; casi vertical | Corona chica de gotas, un chorro fino en el centro un momento después, anillos que se abren; burbujas en hilera | Seguro, sabe |
| De pie («soldadito») | Paso al vacío o saltito | Pies primero, cuerpo recto | Corona mediana y chorro central más alto | Decidido o resignado |
| Bomba | Corre o salta alto, se abraza las rodillas | Espalda y nalgas | Corona grande, chorro alto, olas que mojan la orilla y al de al lado | Fanfarrón, juguetón |
| Panzazo | Salta mal, de frente | Pecho y barriga, plano | Golpe ancho, salpicadura a los lados, poco chorro; duele | Torpe, cómico |
| Sentado y deslizarse | Se sienta en el borde, baja con las manos | Piernas, luego el cuerpo | Casi sin salpicar, anillos suaves | Prudente, con miedo |
| Empujado o caído | Ninguna propia: pierde el apoyo, brazos al aire | De lado o de espaldas | Salpicadura irregular | Sorpresa |

Después de CUALQUIER entrada: el cuerpo sigue bajando un poco frenado y rodeado de burbujas, las burbujas suben, la
superficie tarda en calmarse (anillos ≈ 1 a 2 s) y lo suelto (bufanda) queda arriba un instante. Regla de oficio.

Elegir la manera es elegir carácter: Tin (presumido) y Tan (metódica) no se tiran igual.

### 5.2 Un objeto chico cae al agua (un lápiz)

Apoyo: en la mano. Causa: algo lo suelta (el codazo). Caída: ≈ 14 fotogramas desde 1 m, girando. Contacto: «plop»: corona
mínima de 3 a 5 gotas, un chorrito, dos o tres anillos. Dentro: se frena, baja lento meciéndose, con un hilo de burbujas
al principio. Reacción: el dueño mira la mano vacía antes de mirar el agua.

### 5.3 Posarse en el fondo

Llega frenado (el agua sostiene), pies primero, rodillas que ceden; el sedimento se levanta en una nube baja que tarda en
asentarse (≈ 2 a 3 s) y enturbia lo que alumbra la luz. Regla de oficio.

### 5.4 Un codazo

Apoyo: los dos de pie o sentados, a un brazo de distancia. Anticipación del que lo da (aunque sea sin querer: gira al
señalar). Contacto: codo contra brazo. Consecuencia: el brazo golpeado se va en la dirección del golpe y la mano se abre;
lo que llevaba sale con ese impulso, no cae recto. Reacción: sobresalto, mirada al objeto.

### 5.5 Lanzar algo hacia arriba

Apoyo firme en los dos pies. Anticipación: baja el brazo y dobla las rodillas. Acción: extiende piernas y brazo, suelta en
lo más alto del arco. Consecuencia: el objeto sube frenándose; bajo el agua deja estela de burbujas y sube menos rápido.
Recuperación: el brazo sigue de largo y vuelve; el cuerpo se asienta.

## 6. Cuándo se rompe la física

Se puede exagerar (más aplastar y estirar, más salpicadura, una pausa en el aire) si es a propósito y comunica una emoción
(capítulo 14). No se puede **omitir**: una acción sin apoyo, sin causa o sin consecuencia no es estilo, es un hueco. Y lo
que el universo del canal cambia a propósito (el lápiz bumerán que vuelve) se dice en el prompt como regla del cuento.

## 7. Cómo crece este capítulo

Cada acción nueva que una pieza pida y no esté en la sección 5 se resuelve con los seis tiempos de la sección 4 y se
agrega aquí como ejemplo, con su fuente o marcada «regla de oficio». Pendiente: leer los tutoriales de Garcia enteros y
corregir con ellos lo que aquí está de oficio.
