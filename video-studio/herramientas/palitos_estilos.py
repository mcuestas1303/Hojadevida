#!/usr/bin/env python3
"""Hojas de Tin y Tan en otros estilos de luz, por código (0 créditos).

Pedido del dueño (2026-12-04): «revises los estilos de grabación y luz de videos que le he pasado a Keter porque quiero
que armes los sheets de Tin y Tan en otros estilos».

El dibujo es el de siempre: `palitos.dibujar`. Aquí solo cambia **la luz**: el fondo, el color de la línea (clara sobre
fondo oscuro, como ya hace la hoja B del motor) y lo que la luz hace encima (brillo, borde de luz, sombra, franjas).
Los rasgos, las medidas y **los colores de Tin y Tan no cambian** (decisión del dueño, 2026-11-26: conservan sus
colores en todas las paletas).

Uso:
    python palitos_estilos.py <carpeta>              # todas las hojas
    python palitos_estilos.py <carpeta> neon papel   # solo esas

Requiere Pillow y numpy.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import palitos  # noqa: E402

W, H = 1920, 1080
CREMA, TINTA = "#F3E9D2", "#2B2420"
# Dónde va cada figura: (x, suelo, alto, argumentos de dibujar)
GRANDES = {"tan": (470, 930, 600, dict(pose="pregunta", expresion="curiosidad", viento=0.4, espejo=True)),
           "tin": (880, 930, 600, dict(pose="explica", expresion="feliz"))}
CHICAS = [(1300, dict(vista="frente")), (1510, dict(vista="perfil")), (1720, dict(vista="espalda"))]
SUELO_CHICAS = {"tan": 560, "tin": 930}
ALTO_CHICAS = 290


def rgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], dtype=np.float32) / 255


def capa(pid, linea):
    """La figura grande y sus tres vueltas, como imagen con transparencia (se dibuja sobre negro y sobre blanco)."""
    viejo = palitos.PALETA["tinta"]
    palitos.PALETA["tinta"] = linea
    try:
        tomas = []
        for fondo in ("#000000", "#FFFFFF"):
            lz = palitos.Lienzo(W, H, fondo)
            x, suelo, alto, kw = GRANDES[pid]
            palitos.dibujar(lz, pid, x, suelo, alto, **kw)
            for xc, kw2 in CHICAS:
                palitos.dibujar(lz, pid, xc, SUELO_CHICAS[pid], ALTO_CHICAS, **kw2)
            tomas.append(np.asarray(lz.resultado(), dtype=np.float32) / 255)
    finally:
        palitos.PALETA["tinta"] = viejo
    negro, blanco = tomas
    a = np.clip(1 - (blanco - negro).mean(axis=2), 0, 1)
    color = np.where(a[..., None] > 1e-3, negro / np.maximum(a[..., None], 1e-3), 0)
    return np.clip(color, 0, 1), a


def mover(a, dx, dy):
    return np.roll(np.roll(a, dy, axis=0), dx, axis=1)


def desenfocar(a, radio):
    im = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
    return np.asarray(im.filter(ImageFilter.GaussianBlur(radio)), dtype=np.float32) / 255


def borde(a, hacia_la_luz, ancho=9):
    """La parte de la figura que mira a la luz: está dentro y, `ancho` píxeles hacia la luz, ya no hay figura."""
    dx, dy = hacia_la_luz
    return desenfocar(a * (1 - mover(a, -dx * ancho, -dy * ancho)), 1.2)


def sobre(fondo, color, a):
    return fondo * (1 - a[..., None]) + color * a[..., None]


def sumar(img, color, fuerza):
    return np.clip(img + rgb(color) * fuerza[..., None], 0, 1)


def degradado(arriba, abajo):
    t = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    return np.broadcast_to(rgb(arriba) * (1 - t) + rgb(abajo) * t, (H, W, 3)).copy()


def plano(c):
    return np.broadcast_to(rgb(c), (H, W, 3)).copy()


def rotulos(img, nombre, luz, texto, vistas=None):
    im = Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    d.text((80, 50), f"Tin & Tan · {nombre}", font=palitos.fuente(58), fill=texto)
    d.text((82, 126), luz, font=palitos.fuente(27), fill=texto)
    d.text((82, 1030), "Prueba del 2026-12-04, sin aprobar. Mismo dibujo y mismos colores; solo cambia la luz.",
           font=palitos.fuente(22), fill=texto)
    for xc, kw in CHICAS:
        for pid in ("tan", "tin"):
            t = kw["vista"]
            w = d.textlength(t, font=palitos.fuente(22))
            d.text((xc - w / 2, SUELO_CHICAS[pid] + 14), t, font=palitos.fuente(22), fill=vistas or texto)
    return im


# ------------------------------------------------------------------------------------------------ los estilos
def neon():
    """Neón (color: neon; low key). Fondo de noche de la hoja B; la línea brilla y cada cabeza tiñe su resplandor."""
    img = degradado("#101630", "#1B2444")
    for pid, tono in (("tan", "#2F7F7A"), ("tin", "#E07A2E")):
        c, a = capa(pid, CREMA)
        img = sumar(img, tono, desenfocar(a, 38) * 0.85)
        img = sumar(img, CREMA, desenfocar(a, 9) * 0.22)
        img = sobre(img, np.clip(c * 1.08, 0, 1), a)
    return rotulos(img, "neón", "Luz: neon + low key. Fondo oscuro, línea clara, resplandor del color de cada cabeza.", CREMA)


def contraluz():
    """Contraluz de hora dorada (golden hour + rim). El sol queda detrás, a la derecha."""
    img = degradado("#3B2A5C", "#F4A259")
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    sol = np.exp(-(((xx - 1560) / 520) ** 2 + ((yy - 700) / 380) ** 2))
    img = sumar(img, "#FFD9A0", sol * 0.55)
    img[940:] = img[940:] * 0.45 + rgb("#2A1B3D") * 0.55                      # suelo en sombra
    for pid in ("tan", "tin"):
        c, a = capa(pid, "#1A1320")
        sombra = c * 0.66 + rgb("#2A1B3D") * 0.08                             # la figura pierde luz, no su color
        img = sobre(img, sombra, a)
        img = sumar(img, "#FFC27A", borde(a, (1, 0), 10) * 0.95)
    return rotulos(img, "contraluz de hora dorada",
                   "Luz: golden hour + rim (borde de luz). El sol está detrás, a la derecha; las figuras quedan a media sombra.", "#FFF1DC",
                   vistas="#2A1B3D")


def persianas():
    """Persianas (venetian blinds, noir). La luz entra en franjas inclinadas; fuera de ellas todo queda en penumbra."""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    franja = (np.sin((yy + xx * 0.28) / 30.0) > -0.1).astype(np.float32)
    franja = desenfocar(franja, 3.5)
    caida = np.clip(1.15 - xx / W * 0.55, 0, 1)                                # la ventana está a la izquierda
    luz = franja * caida
    img = plano("#15161C") * (1 - luz[..., None]) + plano("#6E6A60") * luz[..., None]
    for pid in ("tan", "tin"):
        c, a = capa(pid, "#0C0C10")
        l = (0.44 + 0.66 * luz)[..., None]
        img = sobre(img, np.clip(c * l, 0, 1), a)
    return rotulos(img, "persianas",
                   "Luz: venetian blinds (noir) + low key. Franjas de luz desde una ventana a la izquierda.", "#E9E4D6")


def papel():
    """Papel recortado (high key + soft). Cada figura es un recorte que flota sobre el papel y deja sombra."""
    rng = np.random.default_rng(7)
    grano = desenfocar(rng.random((H, W), dtype=np.float32), 1.2)[..., None]
    img = plano("#F3E9D2") * (0.965 + 0.07 * grano)
    for pid in ("tan", "tin"):
        c, a = capa(pid, TINTA)
        sombra = desenfocar(mover(a, 16, 20), 11) * 0.34
        img = sobre(img, plano("#6B5A3E"), sombra)
        img = sobre(img, c, a)
        img = sumar(img, "#FFFFFF", borde(a, (-1, -1), 4) * 0.20)              # canto del papel, arriba a la izquierda
    return rotulos(img, "papel recortado",
                   "Luz: high key + soft. Luz alta desde la izquierda; cada figura deja una sombra suave sobre el papel.", TINTA)


def plano_azul():
    """Plano azul (blueprint; luz flat). Tinta blanca sobre papel de plano, con cuadrícula. Los rellenos se quedan."""
    img = plano("#1F4E8C")
    yy, xx = np.mgrid[0:H, 0:W]
    fina = ((xx % 40 == 0) | (yy % 40 == 0)).astype(np.float32) * 0.10
    gruesa = ((xx % 200 < 2) | (yy % 200 < 2)).astype(np.float32) * 0.20
    img = sumar(img, "#FFFFFF", fina + gruesa)
    for pid in ("tan", "tin"):
        c, a = capa(pid, "#F7FAFF")
        img = sobre(img, c, a)
    return rotulos(img, "plano azul",
                   "Luz: flat (sin sombras). Línea blanca sobre papel de plano con cuadrícula; para videos de «cómo funciona».", "#F7FAFF")


def pantalla():
    """Brillo de pantalla (screen glow + practical). Cuarto a oscuras; la única luz es una pantalla entre los dos."""
    img = degradado("#0B0F1A", "#141A28")
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    px, py = 675, 800                                                          # la pantalla, entre Tan y Tin
    halo = np.exp(-(((xx - px) / 430) ** 2 + ((yy - py) / 330) ** 2))
    img = sumar(img, "#4FE3FF", halo * 0.30)
    for pid in ("tan", "tin"):
        c, a = capa(pid, "#C9D6DE")
        cerca = np.clip(np.exp(-(((xx - px) / 520) ** 2 + ((yy - py) / 520) ** 2)) + 0.25, 0, 1)
        luz = (0.52 + 0.42 * cerca)[..., None]
        img = sobre(img, np.clip(c * luz + rgb("#4FE3FF") * 0.05, 0, 1), a)
        izq = borde(a, (-1, 0), 9) * (xx > px)                                 # el lado que mira a la pantalla
        der = borde(a, (1, 0), 9) * (xx <= px)
        img = sumar(img, "#8FF0FF", (izq + der) * cerca * 0.9)
    im = rotulos(img, "brillo de pantalla",
                 "Luz: screen glow + practical. La única fuente es una pantalla entre los dos; borde cian del lado que la mira.", "#DDEAF0")
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([px - 62, py - 40, px + 62, py + 44], radius=8, fill="#BDF6FF", outline="#0B0F1A", width=5)
    d.line([(px, py + 44), (px, 930)], fill="#0B0F1A", width=8)
    d.line([(px - 46, 930), (px + 46, 930)], fill="#0B0F1A", width=8)
    return im


ESTILOS = {"neon": neon, "contraluz": contraluz, "persianas": persianas, "papel": papel, "plano_azul": plano_azul,
           "pantalla": pantalla}


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    carpeta = Path(sys.argv[1])
    carpeta.mkdir(parents=True, exist_ok=True)
    for nombre in (sys.argv[2:] or ESTILOS):
        ruta = carpeta / f"tin_y_tan_{nombre}.png"
        ESTILOS[nombre]().save(ruta)
        print(ruta)


if __name__ == "__main__":
    main()
