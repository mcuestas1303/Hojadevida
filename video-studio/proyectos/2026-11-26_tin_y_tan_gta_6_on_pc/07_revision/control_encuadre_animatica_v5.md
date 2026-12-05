# Control automático de encuadre y movimiento — short 5, animática muda

Grabación: `seco` · 930 fotogramas · hecho por `herramientas/control_encuadre.py`.

**Resultado: PASA** · 0 fallos, 12 avisos.

Avisos (no bloquean; se miran en las hojas):
- E1: rival cortado en f137–f142, f343
- E2: rival alto en f500–f519
- E5: la madeja del rival contra Tin en f542–f543
- T1: rival con el cuerpo tapado en f282–f283, f571–f578, f631–f635, f781–f788
- T2: P03 el rival crece: Tin o Tan miden 278 px (14.5 % del alto)
- T2: P07 contraataque: Tin o Tan miden 299 px (15.6 % del alto)
- T2: P08 golpe 3: Tin o Tan miden 247 px (12.9 % del alto)
- T2: P09 general: Tin o Tan miden 265 px (13.8 % del alto)
- T2: P11 golpe 4: Tin o Tan miden 269 px (14.0 % del alto)
- T2: P13 general: Tin o Tan miden 282 px (14.7 % del alto)
- T2: P17 respiro: Tin o Tan miden 285 px (14.8 % del alto)
- T2: P22 revelado: Tin o Tan miden 299 px (15.6 % del alto)


## G1 · Claves del guion

Ninguna clave cruzada ni repetida.

## E1 · Personajes cortados por un borde lateral (centro de la cabeza a menos de 70 px)

- rival: f137–f142, f343

## E2 · Fuera de la zona de acción (y 705–1376)

- rival, cabeza por encima de la zona: f500–f519

## E3 · Cabezas encimadas

Ninguna.

## E4 · El cuerpo del rival sobre la cabeza de Tin o de Tan

Nunca.

## E5 · La madeja del rival contra la cabeza ampliada (visera, rodete) o el arma de Tin o de Tan

- contra Tin: f542–f543

## M1 · Carreras y caminatas

| Quién | Fotogramas | Modo | Recorre (u) | u/s | En pantalla (px) | f por paso | Pie de apoyo resbala (u, máx.) | |
|---|---|---|---|---|---|---|---|---|
| Tin | f100–f111 | corre | 1.77 | 4.4 | 527 | 5.7 | 0.05 | bien |
| Tin | f162–f172 | corre | 2.25 | 6.1 | 367 | 4.7 | 0.10 | bien |
| Tin | f272–f289 | camina | 1.33 | 2.2 | 188 | 6.0 | 0.00 | bien |
| Tin | f420–f433 | camina (diagonal) | 1.08 | 2.3 | 71 | 6.8 | 0.33 (no aplica) | bien |
| Tin | f446–f459 | corre | 2.86 | 6.1 | 1021 | 4.2 | 0.03 | bien |
| Tin | f520–f530 | corre | 1.76 | 4.8 | 355 | 5.8 | 0.01 | bien |
| Tin | f544–f565 | corre_arma | 3.37 | 4.6 | 530 | 6.2 | 0.09 | bien |
| Tin | f840–f884 | camina (diagonal) | 1.76 | 1.2 | 86 | 13.5 | 0.33 (no aplica) | bien |
| Tan | f104–f115 | corre (diagonal) | 2.23 | 5.6 | 1295 | 6.0 | 0.19 (no aplica) | bien |
| Tan | f143–f162 | corre | 4.16 | 6.2 | 604 | 4.4 | 0.09 | bien |
| Tan | f438–f451 | camina | 0.99 | 2.1 | 361 | 6.4 | 0.01 | bien |
| Tan | f458–f469 | corre_arma (diagonal) | 1.89 | 4.7 | 341 | 7.1 | 0.21 (no aplica) | bien |
| Tan | f604–f617 | corre | 2.17 | 4.6 | 516 | 5.9 | 0.02 | bien |
| Tan | f840–f857 | camina | 0.89 | 1.5 | 147 | 9.1 | 0.06 | bien |
| rival | f50–f67 | camina (diagonal) | 1.88 | 3.1 | 70 | 7.4 | 0.46 (no aplica) | bien |
| rival | f268–f291 | camina | 2.06 | 2.6 | 247 | 6.3 | 0.06 | bien |
| rival | f450–f470 | corre | 4.81 | 6.9 | 1284 | 3.6 | 0.06 | bien |
| rival | f566–f594 | camina | 3.38 | 3.5 | 588 | 3.9 | 0.07 | bien |
| rival | f624–f639 | camina (diagonal) | 1.94 | 3.6 | 199 | 3.8 | 0.32 (no aplica) | bien |
| rival | f770–f797 | camina (diagonal) | 3.30 | 3.5 | 124 | 3.4 | 0.23 (no aplica) | bien |

## M2 · Saltos de posición de Tin y de Tan (> 0,36 u en un fotograma, fuera del contacto)

Ninguno.

## M3 · Contactos

| Golpe | Con qué | Del punto de golpe al rival (u) | Diferencia de carril (u) | Estrella a la cabeza de quien pega (u) | |
|---|---|---|---|---|---|
| golpe 1 | mano | 0.23 | 0.00 | 0.67 | bien |
| golpe 2 | mano | 0.14 | 0.00 | 0.59 | bien |
| golpe 3 | pie | 0.40 | 0.00 | 0.96 | bien |
| golpe 4 | arma | 0.28 | 0.00 | 1.20 | bien |
| golpe 5 | arma | 0.26 | 0.00 | 1.20 | bien |
| bloqueo | regla sobre la muñeca de Tan | — | — | 1.22 (a la cabeza más cercana de Tin o de Tan) | bien |
| golpe 6 | arma | 0.07 | 0.00 | 1.26 | bien |

## T1 · Tapados por el decorado (rayo de la cámara a la cabeza y a la cadera)

- rival, cuerpo tapado (cabeza a la vista): f282–f283, f571–f578, f631–f635, f781–f788

## T2 · Tamaño de Tin y de Tan por plano (mínimo 240 px; aviso por debajo de 300 px)

- P03 el rival crece: 278 px (14.5 % del alto)
- P07 contraataque: 299 px (15.6 % del alto)
- P08 golpe 3: 247 px (12.9 % del alto)
- P09 general: 265 px (13.8 % del alto)
- P11 golpe 4: 269 px (14.0 % del alto)
- P13 general: 282 px (14.7 % del alto)
- P17 respiro: 285 px (14.8 % del alto)
- P22 revelado: 299 px (15.6 % del alto)

## O1 · Objetos clave que declara el guion

- paquete (f600–f701): en escena 100 % de los fotogramas; en cuadro y sin tapar 87 % · bien

## D1 · Planos de detalle: algo que mirar (una cabeza, una mano, un arma o un objeto clave dentro del cuadro)

Todos enseñan algo.

## M4 · Quietud (mano de Tin o de Tan sin moverse más de 8 f estando en cuadro)

Nadie.

## M5 · Cuerpos clavados (mano y cabeza de Tin o de Tan se mueven menos de 14 px en 24 f estando en cuadro)

Nadie.

## Encuadre por plano (px): dónde quedan las cabezas y los pies

| Plano | Fotogramas | Tin: x de la cabeza | Tan: x de la cabeza | Rival: x de la cabeza | Cabeza más alta (y) | Pies más bajos (y) | Alto de Tin o Tan (px) |
|---|---|---|---|---|---|---|---|
| P02 nace el rival | f30–f45 | 820–850 | 156–241 | 499–499 | 828 | 1340 | 319 |
| P03 el rival crece | f46–f75 | 787–843 | 166–298 | 552–650 | 848 | 1340 | 278 |
| P04 golpe 1 | f76–f99 | 602–969 | fuera | 133–587 | 763 | 1340 | 371 |
| P05 impacto pila | f100–f111 | fuera | 9–9 | 303–400 | 502 | 1934 | — |
| P06 golpe 2 | f112–f143 | fuera | 228–505 | 501–1054 | 883 | 1340 | 321 |
| P07 contraataque | f144–f185 | 476–919 | -50–42 | 125–750 | 762 | 1340 | 299 |
| P08 golpe 3 | f186–f229 | 783–955 | fuera | 162–783 | 878 | 1342 | 247 |
| P09 general | f230–f295 | 723–945 | fuera | 175–531 | 1026 | 1340 | 265 |
| P10 detalle del lápiz | f296–f329 | 284–666 | fuera | fuera | 464 | 1885 | 1395 |
| P11 golpe 4 | f330–f343 | 778–960 | fuera | 37–671 | 954 | 1340 | 269 |
| P12 chispas del farol | f344–f373 | fuera | fuera | 335–676 | 583 | 1538 | — |
| P13 general | f374–f437 | 843–947 | fuera | 242–288 | 953 | 1340 | 282 |
| P14 héroe de los dos | f438–f449 | 41–515 | 738–1097 | fuera | 792 | 1501 | 679 |
| P14b Tan se prepara | f450–f471 | fuera | 277–785 | -28–367 | 668 | 1340 | 576 |
| P15 golpe 5 | f472–f499 | fuera | 607–827 | 130–439 | 697 | 1340 | 453 |
| P16 la persiana | f500–f519 | fuera | fuera | 382–382 | 405 | 1301 | — |
| P16b el pase de la regla | f520–f540 | -28–267 | 786–897 | 288–289 | 727 | 1348 | 312 |
| P17 respiro | f541–f575 | 214–837 | fuera | 830–984 | 915 | 1340 | 285 |
| P17b el objeto que cae | f576–f599 | fuera | 752–813 | -58–67 | 725 | 1205 | 447 |
| P18 el paquete | f600–f631 | fuera | 801–1095 | 208–285 | 896 | 1336 | 425 |
| P19 bloqueo | f632–f677 | -47–206 | 699–945 | 364–449 | 915 | 1339 | 379 |
| P20 detalle del paquete | f678–f699 | fuera | fuera | 237–237 | 560 | 1054 | — |
| P21 pico | f700–f732 | 154–277 | 769–836 | 266–356 | 953 | 1338 | 258 |
| P22 revelado | f733–f799 | 173–306 | 877–930 | 417–514 | 1006 | 1340 | 299 |
| P23 golpe 6 | f800–f836 | 281–511 | fuera | 690–817 | 874 | 1340 | 454 |
| P24 remate | f837–f899 | 191–243 | 696–858 | 49–464 | 957 | 1340 | 306 |
