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
    python palitos_estilos.py <carpeta> luces24 collage   # solo esas

Hojas: luces24 (una toma con 24 luces), papel, collage, plano_azul y synthwave. Las funciones neon, contraluz,
persianas y pantalla son de la primera tanda (hechas sin ver los reels); la hoja de 24 luces las reemplaza.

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
    d.text((82, 1030), "Prueba del 2026-12-04, sin aprobar. Mismo dibujo y mismos colores; cambia la luz o el tratamiento.",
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


# ------------------------------------------------------------------------------- 24 luces sobre la misma toma
# Referencia: ninodirector, DgDaJPvRdzc («una toma, 24 luces»): todo queda fijo (personajes, pose, encuadre, lugar) y
# solo cambia la luz, con el rótulo «NN / 24» y el nombre. Lectura de Keter del 2026-12-04, en el Drive
# «Canal YouTube - Entregas / 2026-12-04 Estilos de luz y grabación (Keter)».
TW, TH = 480, 560
DUO = {"tan": (150, 505, 330, dict(pose="pregunta", expresion="curiosidad", viento=0.4, espejo=True)),
       "tin": (335, 505, 330, dict(pose="explica", expresion="feliz"))}
_CAPAS = {}


def capa_duo(pid, linea):
    if (pid, linea) not in _CAPAS:
        viejo = palitos.PALETA["tinta"]
        palitos.PALETA["tinta"] = linea
        try:
            tomas = []
            for fondo in ("#000000", "#FFFFFF"):
                lz = palitos.Lienzo(TW, TH, fondo)
                x, suelo, alto, kw = DUO[pid]
                palitos.dibujar(lz, pid, x, suelo, alto, **kw)
                tomas.append(np.asarray(lz.resultado(), dtype=np.float32) / 255)
        finally:
            palitos.PALETA["tinta"] = viejo
        negro, blanco = tomas
        a = np.clip(1 - (blanco - negro).mean(axis=2), 0, 1)
        c = np.clip(np.where(a[..., None] > 1e-3, negro / np.maximum(a[..., None], 1e-3), 0), 0, 1)
        gy, gx = np.gradient(desenfocar(a, 9))
        _CAPAS[(pid, linea)] = (c, a, np.clip(-gx * 24, -1, 1), np.clip(-gy * 24, -1, 1))       # color, máscara y «hacia afuera» en x, y
    return _CAPAS[(pid, linea)]


def malla():
    return np.mgrid[0:TH, 0:TW].astype(np.float32)


def mancha(cx, cy, rx, ry):
    yy, xx = malla()
    return np.exp(-(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2))


def cono(cx, y0, abre, y1=TH):
    """Haz que baja desde (cx, y0) y se abre `abre` píxeles por píxel de caída."""
    yy, xx = malla()
    d = np.clip((yy - y0), 1, None)
    return np.clip(1 - np.abs(xx - cx) / (d * abre + 6), 0, 1) * (yy > y0) * (yy < y1)


# Cada luz: fondo (arriba, abajo), piso, línea clara u oscura, luz de ambiente, dirección hacia la luz (x, y; y negativo
# = arriba), fuerza de la luz dirigida, si es dura, color con que tiñe (y cuánto), borde de luz (color, fuerza, dirección).
def L(nombre, fondo, piso, linea="clara", amb=0.6, hacia=(0, -1), dif=0.4, dura=False, tinte=("#FFFFFF", 0.0),
      borde=None, extra=None, rotulo="#FFFFFF", sombra=0.35):
    return dict(nombre=nombre, fondo=fondo, piso=piso, linea=linea, amb=amb, hacia=hacia, dif=dif, dura=dura,
                tinte=tinte, borde=borde, extra=extra, rotulo=rotulo, sombra=sombra)


VERDE = ("#0E1712", "#18261C")
LUCES = [
    L("CLAVE ALTA", ("#F2F5EE", "#DCE8DA"), "#C9D8C6", linea="osc", amb=1.0, dif=0.05, rotulo="#2B2420", sombra=0.12),
    L("CLAVE BAJA", ("#07080B", "#0F1115"), "#0B0C10", amb=0.52, hacia=(0, -0.6), dif=0.25),
    L("REMBRANDT", ("#090806", "#14100C"), "#0E0B08", amb=0.20, hacia=(-1, -0.6), dif=1.0, tinte=("#FFD9A8", 0.35)),
    L("MARIPOSA", VERDE, "#121C15", amb=0.62, hacia=(0, -1), dif=0.45, tinte=("#FFF1DC", 0.2)),
    L("LUZ DE LAZO", ("#0A100C", "#131D16"), "#0E1510", amb=0.50, hacia=(-0.5, -0.85), dif=0.6, tinte=("#FFF1DC", 0.2)),
    L("CLAROSCURO", ("#0B0F0C", "#161F18"), "#0E140F", amb=0.16, hacia=(-1, -0.5), dif=1.1, tinte=("#FFEBD0", 0.25),
      borde=("#FFE9C8", 0.5, (-1, -0.4)), extra="bruma_izq"),
    L("SILUETA", ("#FFFFFF", "#E9ECE6"), "#C8CEC6", linea="osc", amb=0.20, dif=0.0, extra="resplandor",
      borde=("#FFFFFF", 0.55, (0, -1)), rotulo="#2B2420", sombra=0.1),
    L("LUZ DE RECORTE", ("#0C120E", "#1A261D"), "#0F1611", amb=0.34, dif=0.0, borde=("#FFE2B0", 1.6, (1, -0.25)),
      extra="destello_der"),
    L("LUZ DURA", ("#101A13", "#1F3024"), "#141F17", amb=0.26, hacia=(1, 0), dif=1.1, dura=True, extra="lampara_der"),
    L("LUZ SUAVE", ("#C9D2C8", "#AEBBAE"), "#98A698", linea="osc", amb=0.88, hacia=(-0.4, -0.6), dif=0.14,
      rotulo="#2B2420", sombra=0.18),
    L("LUZ CENITAL", ("#06070A", "#0D0F13"), "#101216", amb=0.36, hacia=(0, -1), dif=1.0, tinte=("#E6F0FF", 0.25),
      extra="haz_cenital"),
    L("LUZ DESDE ABAJO", ("#0B110D", "#141E17"), "#0F1611", amb=0.42, hacia=(0, 1), dif=0.9, tinte=("#FFA24A", 0.5),
      extra="esfera", sombra=0.0),
    L("HORA DORADA", ("#3A2A14", "#B5692A"), "#5A3A1A", linea="osc", amb=0.55, hacia=(-1, 0.1), dif=0.65,
      tinte=("#FFB766", 0.45), borde=("#FFC27A", 0.8, (-1, 0)), extra="sol_izq"),
    L("HORA AZUL", ("#1B3350", "#2A4A66"), "#1D3246", amb=0.72, hacia=(0, -1), dif=0.15, tinte=("#8FB8E8", 0.45)),
    L("NOCHE AMERICANA", ("#0E1826", "#16263A"), "#101C2B", amb=0.50, hacia=(-0.5, -0.5), dif=0.2, tinte=("#8496B4", 0.6)),
    L("LUZ DE LUNA", ("#0C1A2A", "#143047"), "#0F2233", amb=0.42, hacia=(0, -1), dif=0.5, tinte=("#BFD6F2", 0.5),
      borde=("#CFE4FF", 0.45, (0, -1))),
    L("LUZ DE FUEGO", ("#070605", "#120B06"), "#0D0805", amb=0.40, hacia=(0, 1), dif=0.95, tinte=("#FF7A1F", 0.6),
      extra="fuego", sombra=0.0),
    L("PERSIANAS", ("#1B2A1C", "#3A4426"), "#202C1E", linea="osc", amb=0.34, hacia=(-1, -0.5), dif=0.3,
      tinte=("#FFE6B8", 0.25), extra="persianas"),
    L("LUZ VOLUMÉTRICA", ("#8D9A8E", "#6E7C70"), "#5C6A5E", linea="osc", amb=0.80, hacia=(0.7, -0.7), dif=0.2,
      extra="rayos", sombra=0.22),
    L("NEÓN", ("#141033", "#221A4A"), "#18143A", amb=0.45, dif=0.0, extra="neon"),
    L("TEAL Y NARANJA", ("#0F4A4A", "#176B66"), "#0E4040", amb=0.92, hacia=(0, -0.6), dif=0.12, tinte=("#FFC38A", 0.35)),
    L("ROJO MONOCROMO", ("#2A0406", "#5A0A0E"), "#3A0608", amb=0.55, hacia=(-1, 0), dif=0.6, tinte=("#FF2A2A", 0.92),
      borde=("#FF5A5A", 0.5, (1, 0))),
    L("LUZ DE PANTALLA", ("#081018", "#0E1C28"), "#0A141E", amb=0.46, hacia=(0, 1), dif=0.8, tinte=("#BFE6FF", 0.45),
      extra="pantalla", sombra=0.0),
    L("LUZ TEATRAL", ("#030304", "#060608"), "#08080A", amb=0.98, hacia=(0, -1), dif=0.1, extra="reflector",
      sombra=0.45),
]


def una_luz(n, z):
    yy, xx = malla()
    t = (yy / TH)[..., None]
    img = rgb(z["fondo"][0]) * (1 - t) + rgb(z["fondo"][1]) * t
    img = np.where((yy > 505)[..., None], rgb(z["piso"]), img)
    ex = z["extra"]
    franjas = None
    # --- lo que la luz hace en el lugar, antes de los personajes
    if ex == "resplandor":
        img = sumar(img, "#FFFFFF", mancha(242, 250, 230, 230) * 0.9)
    if ex == "bruma_izq":
        img = sumar(img, "#FFF1D6", cono(-40, -60, 0.55) * mancha(60, 120, 260, 300) * 0.35)
    if ex == "destello_der":
        img = sumar(img, "#FFE2B0", mancha(420, 250, 70, 70) * 0.9 + mancha(420, 250, 240, 200) * 0.25)
    if ex == "lampara_der":
        img = sumar(img, "#FFFFFF", mancha(478, 250, 46, 46) * 1.0 + mancha(470, 250, 200, 120) * 0.18)
    if ex == "haz_cenital":
        img = sumar(img, "#DCE8FF", cono(242, -40, 0.34) * 0.20)
    if ex == "sol_izq":
        img = sumar(img, "#FFD08A", mancha(-10, 400, 260, 200) * 0.7)
    if ex == "rayos":
        r = sum(cono(430 - k * 70, -30, 0.10) for k in range(5))
        img = sumar(img, "#FFFFFF", np.clip(np.roll(r, 0, axis=1), 0, 1) * 0.22 * (1 - yy / TH * 0.5))
    if ex == "persianas":
        franjas = desenfocar((np.sin((yy + xx * 0.32) / 15.0) > 0.0).astype(np.float32), 1.6)
        img = img * (0.55 + 0.75 * franjas[..., None])
    if ex == "neon":
        for cx, col in ((70, "#FF2BD6"), (40, "#FF2BD6"), (430, "#3FE8FF")):
            tubo = (np.abs(xx - cx) < 3) * (yy > 90) * (yy < 330)
            img = sumar(img, col, desenfocar(tubo.astype(np.float32), 14) * 2.2)
            img = sumar(img, "#FFFFFF", desenfocar(tubo.astype(np.float32), 1.5) * 0.9)
    if ex == "reflector":
        haz = cono(242, 20, 0.42)
        img = sumar(img, "#FFFFFF", haz * 0.16 + mancha(242, 26, 16, 16) * 1.2 + mancha(242, 512, 190, 26) * 0.5)
    if ex in ("esfera", "fuego", "pantalla"):
        col, cy = {"esfera": ("#FFB45A", 470), "fuego": ("#FF6A14", 540), "pantalla": ("#BFE6FF", 548)}[ex]
        img = sumar(img, col, mancha(242, cy, 210, 110) * 0.45)
    # --- sombra en el piso, del lado contrario a la luz
    if z["sombra"]:
        for pid in ("tan", "tin"):
            x = DUO[pid][0] - z["hacia"][0] * 26
            img = img * (1 - mancha(x, 510, 70, 9)[..., None] * z["sombra"])
    # --- los personajes
    hx, hy = z["hacia"]
    norma = max((hx * hx + hy * hy) ** 0.5, 1e-6)
    hx, hy = hx / norma, hy / norma
    for pid in ("tan", "tin"):
        c, a, nx, ny = capa_duo(pid, CREMA if z["linea"] == "clara" else "#1A1512")
        cara = np.clip(nx * hx + ny * hy, -1, 1)
        if z["dura"]:
            cara = np.clip(cara * 7, -1, 1)
        luz = z["amb"] + z["dif"] * np.clip(cara, 0, 1) - z["dif"] * 0.35 * np.clip(-cara, 0, 1)
        if ex == "persianas":
            luz = luz + 0.75 * franjas
        if ex == "reflector":
            luz = luz * (0.30 + 0.70 * np.clip(cono(242, 20, 0.42) * 3, 0, 1))
        if ex in ("esfera", "fuego", "pantalla"):
            cy = {"esfera": 470, "fuego": 560, "pantalla": 560}[ex]
            luz = luz * (0.55 + 0.75 * mancha(242, cy, 320, 380))
        col, cuanto = z["tinte"]
        f = c * (1 - cuanto) + c * rgb(col) * cuanto + rgb(col) * cuanto * 0.10
        if ex == "neon":
            lado = np.clip((xx - 90) / 300, 0, 1)[..., None]
            f = c * (0.55 + 0.45 * (rgb("#FF2BD6") * (1 - lado) + rgb("#3FE8FF") * lado))
        img = sobre(img, np.clip(f * np.clip(luz, 0, 1.08)[..., None], 0, 1), a)
        if z["borde"]:
            bc, bf, (bx, by) = z["borde"]
            b = np.clip(nx * bx + ny * by, 0, 1) ** 1.5
            img = sumar(img, bc, b * a * bf)
        if ex == "neon":
            img = sumar(img, "#3FE8FF", np.clip(nx, 0, 1) ** 1.5 * a * 0.9)
            img = sumar(img, "#FF2BD6", np.clip(-nx, 0, 1) ** 1.5 * a * 0.7)
    if ex == "esfera":
        img = sumar(img, "#FFE2A8", mancha(242, 470, 13, 13) * 1.4)
    if ex == "pantalla":
        img = sumar(img, "#DFF4FF", ((np.abs(xx - 242) < 70) * (yy > 548)).astype(np.float32))
    im = Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    d.text((26, 30), f"{n:02d} / 24", font=palitos.fuente(15), fill=z["rotulo"])
    d.text((26, 52), z["nombre"], font=palitos.fuente(26), fill=z["rotulo"])
    return im


def luces24():
    """Tin y Tan, la misma toma con 24 luces (formato del reel de ninodirector)."""
    cols, filas, m, cab = 6, 4, 10, 150
    hoja = Image.new("RGB", (cols * TW + (cols + 1) * m, cab + filas * TH + (filas + 1) * m), "#111111")
    d = ImageDraw.Draw(hoja)
    d.text((m + 10, 28), "Tin & Tan · una toma, 24 luces", font=palitos.fuente(60), fill=CREMA)
    d.text((m + 12, 104), "Prueba del 2026-12-04, sin aprobar. Mismo dibujo, misma pose y mismos colores; solo cambia la luz. "
           "Referencia: reel «una toma, 24 luces» (lectura de Keter).", font=palitos.fuente(24), fill=CREMA)
    for i, z in enumerate(LUCES):
        hoja.paste(una_luz(i + 1, z), (m + (i % cols) * (TW + m), cab + m + (i // cols) * (TH + m)))
    return hoja


# ------------------------------------------------------------------------- estilos de animación (otro tratamiento)
def collage():
    """Collage tipo «Vox» (mr.pynk, Df9uo26uQqj): recorte con borde blanco de papel, papel cuadriculado, acentos lisos."""
    img = plano("#F4F1E8")
    yy, xx = np.mgrid[0:H, 0:W]
    img = img * (1 - (((xx % 36 == 0) | (yy % 36 == 0)).astype(np.float32) * 0.10)[..., None])
    fx = np.mgrid[0:H, 0:W].astype(np.float32)
    sol = (((fx[1] - 680) ** 2 + (fx[0] - 470) ** 2) < 300 ** 2).astype(np.float32)
    img = sobre(img, plano("#F2C230"), desenfocar(sol, 1))
    franja = ((fx[0] > 930) & (fx[0] < 1000) & (fx[1] > 180) & (fx[1] < 1180)).astype(np.float32)
    img = sobre(img, plano("#2F7F7A"), franja)
    for pid in ("tan", "tin"):
        c, a = capa(pid, TINTA)
        gordo = np.clip(desenfocar(a, 9) * 6, 0, 1)                           # el recorte de papel alrededor
        img = sobre(img, plano("#3A352C"), desenfocar(mover(gordo, 9, 11), 6) * 0.30)
        img = sobre(img, plano("#FFFFFF"), gordo)
        img = sobre(img, c, a)
    return rotulos(img, "collage",
                   "Estilo: collage editorial (recorte con borde blanco, papel cuadriculado, acentos lisos). Luz plana.", TINTA)


def synthwave():
    """Synthwave (happygen607, DgLkBjIMsEp): sol al fondo en contraluz y malla de alambre magenta y cian."""
    img = degradado("#0B0620", "#2A0A3A")
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    hor = 700
    disco = (((xx - 680) ** 2 + (yy - hor + 40) ** 2) < 250 ** 2) & (yy < hor)
    bandas = (np.sin(yy / 9.0) > -0.2) | (yy < hor - 130)
    tono = np.clip((yy - (hor - 290)) / 290, 0, 1)[..., None]
    sol = rgb("#FFE45C") * (1 - tono) + rgb("#FF4FA0") * tono
    img = sobre(img, sol, (disco & bandas).astype(np.float32))
    img = sumar(img, "#FF4FA0", mancha_g(680, hor - 40, 420, 300, xx, yy) * 0.35)
    piso = yy > hor
    prof = np.clip((yy - hor) / (H - hor), 1e-3, 1)
    lineas_h = (np.abs(((1 / prof) * 3.2) % 1 - 0.5) > 0.46) & piso
    lineas_v = (np.abs((((xx - 960) / (prof * 900 + 60)) * 4) % 1 - 0.5) > 0.47) & piso
    red = desenfocar((lineas_h | lineas_v).astype(np.float32), 1.0)
    img = np.where(piso[..., None], rgb("#12061F"), img)
    mezcla = np.clip(xx / W, 0, 1)[..., None]
    img = np.clip(img + (rgb("#FF2BD6") * (1 - mezcla) + rgb("#3FE8FF") * mezcla) * red[..., None] * 0.9, 0, 1)
    for pid, tono_p in (("tan", "#3FE8FF"), ("tin", "#FF2BD6")):
        c, a = capa(pid, CREMA)
        img = sumar(img, tono_p, desenfocar(a, 26) * 0.7)
        img = sobre(img, c, a)
    return rotulos(img, "synthwave",
                   "Estilo: retro de los 80. Sol al fondo en contraluz, malla de alambre magenta y cian, línea clara con resplandor.", CREMA)


def mancha_g(cx, cy, rx, ry, xx, yy):
    return np.exp(-(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2))




ESTILOS = {"luces24": luces24, "papel": papel, "collage": collage, "plano_azul": plano_azul, "synthwave": synthwave}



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
