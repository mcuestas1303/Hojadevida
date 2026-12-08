"""Dibujos en estilo cuaderno para el espacio: guiños y astros «que se producen» (0 créditos).

    python herramientas/cuaderno_espacio.py [carpeta_guinos] [carpeta_espacio]

Por defecto escribe en personajes/guinos/ y entornos_dibujados/espacio/. Todo es PNG con transparencia.
Una sola mano: trazo de lápiz con temblor, relleno plano de papel y borde blanco de tijera (personajes/GUINOS.md y
entornos_reales/README.md, regla 0.1). Sin texto, sin logotipos, sin marcas. Requiere Pillow.
"""
import json
import math
import random
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

S = 3                                                            # se dibuja al triple y se reduce
TINTA, PAPEL, GRIS, CREMA = (43, 36, 32, 255), (217, 214, 207, 255), (120, 118, 114, 255), (243, 233, 210, 255)
MOSTAZA, ROJO, AMARILLO, TOMATE = (201, 160, 62, 255), (176, 84, 66, 255), (242, 194, 48, 255), (200, 85, 61, 255)
AZUL, VERDE, BEIGE, MARRON = (94, 134, 168, 255), (122, 154, 120, 255), (222, 200, 160, 255), (156, 106, 68, 255)
OXIDO, OXIDO_OSCURO = (186, 112, 84, 255), (142, 82, 62, 255)
RAIZ = Path(__file__).resolve().parent.parent


class Hoja:
    def __init__(self, w, h, semilla=7):
        self.w, self.h, self.r = w, h, random.Random(semilla)
        self.im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im)

    def P(self, pts):
        return [(x * S, y * S) for x, y in pts]

    def relleno(self, pts, color):
        self.d.polygon(self.P(pts), fill=color)

    def trazo(self, pts, ancho=13, color=TINTA, cerrado=False):
        """Línea de lápiz: dos pasadas con un temblor leve."""
        pts = list(pts) + ([pts[0]] if cerrado else [])
        for k in range(2):
            j = [(x + self.r.uniform(-2.5, 2.5), y + self.r.uniform(-2.5, 2.5)) for x, y in pts]
            self.d.line(self.P(j), fill=color, width=max(int(ancho * S * (1 if k == 0 else .55)), 1), joint="curve")

    def forma(self, pts, color, ancho=13):
        self.relleno(pts, color)
        self.trazo(pts, ancho, cerrado=True)

    def disco(self, cx, cy, r, color, ancho=13, ry=None):
        ry = ry or r
        self.d.ellipse([(cx - r) * S, (cy - ry) * S, (cx + r) * S, (cy + ry) * S], fill=color)
        if ancho:
            self.trazo([(cx + r * math.cos(a / 40 * 2 * math.pi), cy + ry * math.sin(a / 40 * 2 * math.pi)) for a in range(41)], ancho)

    def rueda(self, cx, cy, r):
        self.d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], fill=TINTA)
        self.d.ellipse([(cx - r * .36) * S, (cy - r * .36) * S, (cx + r * .36) * S, (cy + r * .36) * S], fill=PAPEL)

    def sale(self, ruta, borde=10):
        """Reduce, añade el borde blanco de tijera (borde=0: sin borde) y guarda."""
        im = self.im.resize((self.w, self.h), Image.LANCZOS)
        if borde:
            a = im.getchannel("A").filter(ImageFilter.MaxFilter(borde * 2 + 1))
            base = Image.new("RGBA", im.size, (255, 255, 255, 0))
            base.putalpha(a)
            im = Image.alpha_composite(base, im)
        ruta.parent.mkdir(parents=True, exist_ok=True)
        im.save(ruta)
        return im


# ---------------------------------------------------------------- guiños
def camioneta(ruta):
    """Camioneta angular (de broma): cuña de caras planas con caja trasera. Sin emblema ni nombre."""
    h = Hoja(1024, 512)
    cuerpo = [(80, 350), (94, 286), (400, 132), (930, 206), (944, 350)]
    h.forma(cuerpo, PAPEL)
    h.relleno([(262, 226), (404, 160), (600, 190), (600, 236)], GRIS)          # ventana solo en la cabina
    h.trazo([(620, 166), (620, 290)], 9)                                         # dónde empieza la caja
    h.trazo([(94, 290), (944, 290)], 9)                                          # una sola línea de trompa a cola
    h.trazo([(100, 304), (150, 304)], 12)                                        # raya de luz
    for cx in (262, 772):                                                        # pasos de rueda en trapecio
        h.relleno([(cx - 120, 350), (cx - 86, 276), (cx + 86, 276), (cx + 120, 350)], TINTA)
        h.rueda(cx, 356, 76)
    return h.sale(ruta)


def banderin(ruta):
    """Banderín genérico clavado torcido: liso, con un cohete de palitos. Sin letras ni colores de marca."""
    h = Hoja(512, 768)
    h.trazo([(170, 740), (214, 40)], 14)
    h.forma([(216, 52), (470, 120), (208, 214)], PAPEL, 11)
    h.trazo([(262, 150), (330, 122)], 9)                                         # estela
    h.forma([(330, 104), (372, 118), (336, 140)], GRIS, 7)                       # el cohete: un triángulo
    return h.sale(ruta)


def descapotable(ruta):
    """Descapotable rojo apagado con un maniquí sin cara al volante (real: un coche lanzado al espacio en 2018)."""
    h = Hoja(1024, 512)
    h.forma([(70, 340), (84, 286), (150, 262), (420, 250), (474, 252), (880, 258), (950, 296), (952, 340)], ROJO)
    h.trazo([(408, 250), (470, 168)], 11)                                        # parabrisas
    h.relleno([(476, 252), (700, 256), (690, 286), (486, 286)], TINTA)           # hueco de la cabina
    h.trazo([(566, 258), (566, 206)], 15)                                        # torso del maniquí
    h.trazo([(566, 220), (500, 246)], 12)                                        # brazo al volante
    h.disco(566, 166, 44, (240, 238, 232, 255), 11)                              # cabeza lisa, sin cara
    for cx in (236, 800):
        h.rueda(cx, 346, 70)
    return h.sale(ruta)


def telescopio(ruta):
    """Telescopio de espejo hexagonal dorado con su parasol (real: está en el espacio desde 2021)."""
    h = Hoja(768, 768)
    h.forma([(60, 560), (384, 468), (708, 560), (612, 668), (384, 712), (156, 668)], PAPEL)
    for y in (0, 34, 68):
        h.trazo([(132, 592 + y * .6), (384, 520 + y), (636, 592 + y * .6)], 6)
    r = 60
    for q in range(-2, 3):
        for s in range(-2, 3):
            if abs(q + s) > 2 or (q, s) == (0, 0):
                continue
            cx, cy = 384 + r * 1.5 * q, 262 + r * math.sqrt(3) * (s + q / 2)
            h.forma([(cx + r * .96 * math.cos(math.radians(60 * k)), cy + r * .96 * math.sin(math.radians(60 * k))) for k in range(6)], MOSTAZA, 7)
    for x, y in ((250, 430), (518, 430), (384, 60)):                             # el trípode del espejo pequeño
        h.trazo([(x, y), (384, 262)], 5)
    h.disco(384, 262, 16, TINTA, 0)
    return h.sale(ruta)


def sonda(ruta):
    """Sonda vieja con plato y disco dorado (parada 5: ilustración del dato, no guiño)."""
    h = Hoja(1024, 768)
    h.trazo([(470, 520), (930, 640)], 9)                                         # brazo largo
    h.forma([(880, 610), (950, 628), (936, 680), (866, 662)], PAPEL, 8)
    h.trazo([(400, 520), (96, 610)], 9)                                          # el otro brazo
    h.forma([(60, 590), (130, 572), (146, 626), (76, 644)], GRIS, 8)
    h.trazo([(430, 600), (380, 742)], 5)
    h.trazo([(450, 600), (560, 736)], 5)                                         # antenas finas
    h.forma([(352, 470), (512, 470), (536, 600), (328, 600)], PAPEL)             # el cuerpo
    h.disco(432, 268, 214, (240, 238, 232, 255), 13, ry=200)                     # el plato
    h.disco(432, 268, 44, GRIS, 7)
    h.trazo([(432, 268), (300, 110)], 5)
    h.trazo([(432, 268), (566, 112)], 5)
    h.disco(432, 540, 34, MOSTAZA, 8)                                            # el disco
    return h.sale(ruta)


# ---------------------------------------------------------------- astros a escala
def _disco(ruta, color, detalle, lado=1024):
    h = Hoja(lado, lado)
    c, r = lado / 2, lado / 2 - 34
    h.disco(c, c, r, color, 0)
    capa = Image.new("RGBA", h.im.size, (0, 0, 0, 0))
    d2, guarda = ImageDraw.Draw(capa), h.d
    h.d = d2
    detalle(h, c, r)
    h.d = guarda
    mascara = Image.new("L", h.im.size, 0)
    ImageDraw.Draw(mascara).ellipse([(c - r) * S, (c - r) * S, (c + r) * S, (c + r) * S], fill=255)
    h.im.paste(capa, (0, 0), Image.composite(capa.getchannel("A"), Image.new("L", h.im.size, 0), mascara))
    h.trazo([(c + r * math.cos(a / 60 * 2 * math.pi), c + r * math.sin(a / 60 * 2 * math.pi)) for a in range(61)], 14)
    return h.sale(ruta)


def tierra(ruta):
    def det(h, c, r):
        for pts in ([(-.55, -.5), (-.15, -.62), (.05, -.3), (-.2, .0), (-.5, -.1)], [(.15, -.1), (.55, -.2), (.6, .25), (.3, .5), (.1, .2)],
                    [(-.5, .35), (-.2, .3), (-.1, .65), (-.4, .7)]):
            h.relleno([(c + x * r, c + y * r) for x, y in pts], VERDE)
        for y, x0, x1 in ((-.72, -.3, .35), (.02, -.75, -.3), (.42, .0, .7), (-.35, .3, .8)):
            h.trazo([(c + x0 * r, c + y * r), (c + x1 * r, c + (y + .04) * r)], 16, (240, 238, 232, 255))
    return _disco(ruta, AZUL, det)


def marte(ruta):
    def det(h, c, r):
        for pts in ([(-.6, -.15), (-.2, -.3), (.1, -.12), (-.1, .12), (-.5, .1)], [(.2, .15), (.62, .05), (.55, .4), (.25, .42)],
                    [(-.35, .45), (.0, .38), (.05, .62), (-.3, .68)]):
            h.relleno([(c + x * r, c + y * r) for x, y in pts], OXIDO_OSCURO)
        h.relleno([(c - .42 * r, c - r), (c + .42 * r, c - r), (c + .34 * r, c - .8 * r), (c - .3 * r, c - .78 * r)], (240, 238, 232, 255))
    return _disco(ruta, OXIDO, det)


def jupiter(ruta):
    def det(h, c, r):
        for y, alto, col in ((-.62, .16, MARRON), (-.28, .12, (196, 150, 104, 255)), (.08, .2, MARRON), (.5, .14, (196, 150, 104, 255))):
            h.relleno([(c - r, c + y * r), (c + r, c + (y + .03) * r), (c + r, c + (y + alto) * r), (c - r, c + (y + alto - .02) * r)], col)
        h.disco(c + .38 * r, c + .2 * r, .17 * r, TOMATE, 7, ry=.1 * r)
    return _disco(ruta, BEIGE, det)


def sol(ruta):
    def det(h, c, r):
        for k in range(26):
            a, rr = h.r.uniform(0, 6.283), h.r.uniform(.1, .85) * r
            x, y = c + rr * math.cos(a), c + rr * math.sin(a)
            h.trazo([(x, y), (x + h.r.uniform(-.09, .09) * r, y + h.r.uniform(-.09, .09) * r)], 9, (214, 160, 40, 255))
    return _disco(ruta, AMARILLO, det)


def estrella(ruta):
    def det(h, c, r):
        for k in range(16):
            a, rr = h.r.uniform(0, 6.283), h.r.uniform(.0, .8) * r
            h.disco(c + rr * math.cos(a), c + rr * math.sin(a), h.r.uniform(.07, .16) * r, (222, 120, 80, 255), 0)
    return _disco(ruta, TOMATE, det)


# ---------------------------------------------------------------- mapas a puntos y a trazos (sobre el negro: en crema)
def nube_de_oort(ruta, lado=2048):
    """Cáscara de puntos alrededor de un sol diminuto. Nunca se ha observado: por eso es de puntos y no de línea."""
    h = Hoja(lado, lado, 11)
    c = lado / 2
    for k in range(1500):
        a = h.r.uniform(0, 6.283)
        rr = (0.56 + 0.40 * h.r.betavariate(2.2, 1.6)) * c
        t = h.r.uniform(3.5, 7)
        h.d.ellipse([(c + rr * math.cos(a) - t) * S, (c + rr * math.sin(a) - t) * S, (c + rr * math.cos(a) + t) * S, (c + rr * math.sin(a) + t) * S], fill=CREMA)
    h.disco(c, c, 12, AMARILLO, 0)
    return h.sale(ruta, borde=0)


def _espiral(h, cx, cy, r, giro, ancho):
    for brazo in (0, math.pi):
        pts = [(cx + r * (t / 40) * math.cos(giro + brazo + t / 40 * 3.6), cy + r * (t / 40) * .62 * math.sin(giro + brazo + t / 40 * 3.6)) for t in range(41)]
        h.trazo(pts, ancho, CREMA)
    h.disco(cx, cy, r * .16, CREMA, 0)


def grupo_local(ruta):
    """Esquema del Grupo Local: dos espirales grandes, una menor y unas cuarenta enanas como puntos. No está a escala."""
    h = Hoja(3840, 2160, 5)
    _espiral(h, 1150, 1180, 270, 0.4, 18)                                        # la Vía Láctea
    _espiral(h, 2700, 960, 340, 2.1, 20)                                         # Andrómeda, la mayor
    _espiral(h, 3060, 420, 140, 1.0, 13)                                           # la del Triángulo
    for cx, cy, n, radio in ((1150, 1180, 22, 680), (2700, 960, 16, 640)):
        for k in range(n):
            a, rr, t = h.r.uniform(0, 6.283), h.r.uniform(.42, 1) * radio, h.r.uniform(10, 19)
            h.disco(cx + rr * math.cos(a), cy + rr * .8 * math.sin(a), t, CREMA, 0)
    for x, y in ((420, 620), (1900, 1750), (2050, 420), (3400, 1500), (700, 1850)):
        h.disco(x, y, 14, CREMA, 0)
    return h.sale(ruta, borde=0)


def laniakea(ruta):
    """Laniakea a trazos: corrientes que bajan hacia un valle, y nuestra galaxia marcada en las afueras.

    Evoca lo que describe la fuente (Tully, Courtois, Hoffman y Pomarède, Nature 513, 2014: dentro de Laniakea los
    movimientos van hacia adentro, «como el agua sigue caminos que bajan hacia un valle»). No copia su figura.
    """
    h = Hoja(3840, 2160, 3)
    cx, cy, ax, ay = 1920, 1080, 2260, 1150
    borde = []
    for k in range(121):
        a = k / 120 * 2 * math.pi
        f = 1 + .13 * math.sin(3 * a + .7) + .08 * math.sin(5 * a + 2.1) + .05 * math.sin(8 * a)
        borde.append((cx + 1560 * f * math.cos(a), cy + 860 * f * math.sin(a)))
    for k in range(0, 120, 2):                                                   # el límite, a rayas: está mal definido
        h.trazo(borde[k:k + 2], 7, CREMA)
    for k in range(0, 120, 2):
        x0, y0 = borde[k]
        x0, y0 = cx + (x0 - cx) * .93, cy + (y0 - cy) * .93
        mx, my = (x0 + ax) / 2, (y0 + ay) / 2
        nx, ny = -(ay - y0), (ax - x0)
        d = math.hypot(nx, ny) or 1
        curva = h.r.uniform(.12, .26) * (1 if k % 4 else -1)
        px, py = mx + nx / d * curva * d, my + ny / d * curva * d
        pts = [((1 - t) ** 2 * x0 + 2 * (1 - t) * t * px + t * t * ax, (1 - t) ** 2 * y0 + 2 * (1 - t) * t * py + t * t * ay) for t in [i / 24 for i in range(23)]]
        for i in range(0, 21, 3):                                                # más gruesa cuanto más cerca del valle
            h.trazo(pts[i:i + 4], 3 + i * .42, CREMA)
    x, y = borde[66]                                                             # nuestra galaxia, en las afueras
    x, y = cx + (x - cx) * .86, cy + (y - cy) * .86
    h.disco(x, y, 30, (0, 0, 0, 0), 0)
    h.trazo([(x + 34 * math.cos(a / 20 * 6.283), y + 34 * math.sin(a / 20 * 6.283)) for a in range(21)], 8, CREMA)
    h.disco(x, y, 10, CREMA, 0)
    return h.sale(ruta, borde=0)


ESCALAS = {
    "nota": "Diámetros para componer «lado a lado». En pantalla la razón entre paradas no pasa de 6 a 8 (motor 9g.1): "
            "la cifra real la dicen la voz y la tarjeta. Cada disco mide 956 px de diámetro dentro de un PNG de 1024.",
    "tierra": {"archivo": "tierra.png", "diametro_km": 12756, "fuente": "NASA NSSDCA"},
    "marte": {"archivo": "marte.png", "diametro_km": 6792, "tierras_a_lo_ancho": 0.53,
              "fuente": "NASA NSSDCA, Mars Fact Sheet, radio ecuatorial 3396.2 km (×2 ≈ 6 792 km), https://nssdc.gsfc.nasa.gov/planetary/factsheet/marsfact.html (página actualizada el 2025-05-19; leída por el Creador, 2026-12-05)",
              "uso": "pequeño y de paso, como referencia del guiño E3; no es parada ni lleva tarjeta"},
    "jupiter": {"archivo": "jupiter.png", "diametro_km": 142984, "tierras_a_lo_ancho": 11.2, "fuente": "NASA NSSDCA"},
    "sol": {"archivo": "sol.png", "diametro_km": 1392000, "tierras_a_lo_ancho": 109, "fuente": "NASA Space Place, «about 109 times wider than Earth», https://spaceplace.nasa.gov/sun-compare/en/ (releído por el Motor, 2026-12-05)"},
    "estrella_gigante": {"archivo": "estrella_gigante.png", "soles_a_lo_ancho": 2000,
                         "fuente": "ESO, «roughly 2,000 times the size of our Sun», https://www.eso.org/public/news/eso2417/ (2024-11-21; releído por el Motor, 2026-12-05)",
                         "uso": "solo en tarjeta, con su fecha", "no_decir": "«la estrella más grande»"},
}


def moneda(ruta, lado=1024):
    """La galaxia vuelta moneda (remate del piloto del universo). Sin borde de tijera: va después del cruce, a lápiz sobre la hoja.
    Sin cifra, sin letras, sin cara: canto, un aro y una espiral de dos brazos."""
    h = Hoja(lado, lado, semilla=11)
    c, r = lado / 2, lado / 2 - 40
    h.disco(c, c, r, PAPEL, 16)
    h.trazo([(c + r * .86 * math.cos(a / 60 * 2 * math.pi), c + r * .86 * math.sin(a / 60 * 2 * math.pi)) for a in range(61)], 7, GRIS)
    for k in range(48):                                           # el canto estriado
        a = k / 48 * 2 * math.pi
        h.trazo([(c + r * .9 * math.cos(a), c + r * .9 * math.sin(a)), (c + r * .97 * math.cos(a), c + r * .97 * math.sin(a))], 4, GRIS)
    for brazo in (0, math.pi):
        h.trazo([(c + r * .7 * (t / 40) * math.cos(.5 + brazo + t / 40 * 3.9), c + r * .7 * (t / 40) * math.sin(.5 + brazo + t / 40 * 3.9)) for t in range(41)], 15, TINTA)
    h.disco(c, c, r * .1, TINTA, 0)
    return h.sale(ruta, borde=0)


def caminante(carpeta):
    """La figura que cruza la distancia paso a paso: un pictograma a lápiz, sin cara ni color; no es un personaje.
    Cuatro claves de un ciclo de marcha (contacto, paso, contacto con la otra pierna, paso), de perfil y hacia la derecha."""
    claves = [(26, -26, -24, 24), (6, -8, -4, 6), (-26, 26, 24, -24), (-8, 6, 6, -4)]         # muslo delante, muslo atrás, brazo delante, brazo atrás (grados)
    rodilla = [(-6, -30), (-34, -4), (-30, -6), (-4, -34)]
    salen = []
    for i, ((m1, m2, b1, b2), (r1, r2)) in enumerate(zip(claves, rodilla), 1):
        h = Hoja(512, 768, semilla=20 + i)
        cad = (256, 430 + (10 if i % 2 == 0 else 0))
        cue = (cad[0] + 14, cad[1] - 190)
        pt = lambda o, a, l: (o[0] + math.sin(math.radians(a)) * l, o[1] + math.cos(math.radians(a)) * l)
        for m, rd in ((m2, r2), (m1, r1)):
            k = pt(cad, m, 120); p = pt(k, m + rd, 125)
            h.trazo([cad, k, p, (p[0] + 34, p[1] + 2)], 13, TINTA)
        h.trazo([cad, cue], 13, TINTA)
        for b in (b2, b1):
            c1 = pt((cue[0], cue[1] + 26), b, 82); c2 = pt(c1, b + 26, 78)
            h.trazo([(cue[0], cue[1] + 26), c1, c2], 12, TINTA)
        h.disco(cue[0] + 6, cue[1] - 66, 62, CREMA, 13)
        salen.append((f"caminante_{i}.png", h.sale(carpeta / f"caminante_{i}.png", borde=0)))
    return salen


def contacto(ruta, piezas):
    """Hoja de revisión sobre el negro del espacio, cada pieza a 420 px de ancho como mucho."""
    cols, cel = 4, 460
    filas = (len(piezas) + cols - 1) // cols
    im = Image.new("RGB", (cols * cel, filas * cel), (11, 12, 20))
    for i, (_, p) in enumerate(piezas):
        t = p.copy()
        t.thumbnail((420, 420), Image.LANCZOS)
        im.paste(t, ((i % cols) * cel + (cel - t.width) // 2, (i // cols) * cel + (cel - t.height) // 2), t)
    im.save(ruta, quality=90)


def main():
    arg = [a for a in sys.argv[1:] if not a.startswith("--")]
    g = Path(arg[0]) if arg else RAIZ / "personajes" / "guinos"
    e = Path(arg[1]) if len(arg) > 1 else RAIZ / "entornos_dibujados" / "espacio"
    piezas = [(n, f(c / n)) for c, n, f in (
        (g, "camioneta_angular.png", camioneta), (g, "banderin.png", banderin), (g, "descapotable_maniqui.png", descapotable),
        (g, "telescopio_hexagonal.png", telescopio), (g, "sonda_disco.png", sonda),
        (e, "tierra.png", tierra), (e, "marte.png", marte), (e, "jupiter.png", jupiter), (e, "sol.png", sol), (e, "estrella_gigante.png", estrella),
        (e, "nube_de_oort.png", nube_de_oort), (e, "grupo_local.png", grupo_local), (e, "laniakea.png", laniakea))]
    piezas += [("moneda.png", moneda(e / "moneda.png"))] + caminante(e)
    (e / "escalas.json").write_text(json.dumps(ESCALAS, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    contacto(e / "hoja_de_revision.jpg", piezas)
    for n, p in piezas:
        print(n, p.size)


if __name__ == "__main__":
    main()
