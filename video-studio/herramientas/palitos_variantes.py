#!/usr/bin/env python3
"""Tin y Tan redibujados en otros estilos: parecen otros personajes, pero son ellos (0 créditos, por código).

Pedido del dueño (2026-12-04): «cambia a Tin y Tan con base a los estilos; es como que si surgieran más de un tipo de
sheets; parecerían otros personajes, pero ya sabemos que es Tin y Tan pero con otros estilos».

A diferencia de `palitos_estilos.py` (mismo dibujo, otra luz), aquí **cambia el dibujo**: proporciones, material y
trazo. Lo que no cambia es lo que los hace reconocibles:
    Tan: cabeza redonda verde azulado, rodete arriba, bufanda mostaza con una punta que cuelga, pestañas.
    Tin: cabeza naranja, gorra marrón con visera y botón, lentes redondos, lápiz amarillo en la mano.

Uso:  python palitos_variantes.py <carpeta> [papel plastilina collage neon bloque isometrico]
Requiere Pillow y numpy.
"""
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import palitos  # noqa: E402

W, H, CW, CH, SUELO = 1920, 1080, 760, 1000, 930
C = {"tinta": "#2B2420", "verde": "#2F7F7A", "verde_osc": "#23615D", "naranja": "#E07A2E", "marron": "#7A4B2A",
     "marron_claro": "#9C6A44", "mostaza": "#E8B33B", "mostaza_osc": "#C9932A", "amarillo": "#F2C230",
     "blanco": "#FFF8EC", "rubor": "#E9967A", "crema": "#F3E9D2", "tomate": "#C8553D"}


def rgb(h):
    h = C.get(h, h).lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], dtype=np.float32) / 255


def blur(a, r):
    im = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
    return np.asarray(im.filter(ImageFilter.GaussianBlur(r)), dtype=np.float32) / 255


def blurf(a, r):
    """Desenfoque en coma flotante (tres pasadas de caja): sin los escalones de 8 bits, para sacar volumen."""
    n = max(1, int(round(r)))
    for eje in (0, 1):
        for _ in range(3):
            c = np.cumsum(np.pad(a, [(n + 1, n) if e == eje else (0, 0) for e in (0, 1)], mode="edge"), axis=eje,
                          dtype=np.float64)
            a = ((np.take(c, range(2 * n + 1, c.shape[eje]), axis=eje) - np.take(c, range(0, c.shape[eje] - 2 * n - 1), axis=eje))
                 / (2 * n + 1)).astype(np.float32)
    return a


def mover(a, dx, dy):
    return np.roll(np.roll(a, dy, axis=0), dx, axis=1)


def sobre(img, color, a):
    img[:] = img * (1 - a[..., None]) + color * a[..., None]


def sumar(img, color, f):
    img[:] = np.clip(img + rgb(color) * f[..., None], 0, 1)


class Mascara:
    """Una pieza del personaje como máscara suave (se dibuja al doble y se reduce)."""

    def __init__(self):
        self.im = Image.new("L", (CW * 2, CH * 2), 0)
        self.d = ImageDraw.Draw(self.im)

    def linea(self, pts, ancho):
        pts = [(x * 2, y * 2) for x, y in pts]
        w = max(2, int(ancho * 2))
        self.d.line(pts, fill=255, width=w, joint="curve")
        for x, y in pts:
            self.d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=255)
        return self

    def elipse(self, cx, cy, rx, ry=None, borde=None):
        ry = rx if ry is None else ry
        caja = [(cx - rx) * 2, (cy - ry) * 2, (cx + rx) * 2, (cy + ry) * 2]
        if borde:
            self.d.ellipse(caja, outline=255, width=max(2, int(borde * 2)))
        else:
            self.d.ellipse(caja, fill=255)
        return self

    def poligono(self, pts):
        self.d.polygon([(x * 2, y * 2) for x, y in pts], fill=255)
        return self

    def gajo(self, cx, cy, r, a0, a1):
        self.d.chord([(cx - r) * 2, (cy - r) * 2, (cx + r) * 2, (cy + r) * 2], a0, a1, fill=255)
        return self

    def arco(self, cx, cy, rx, ry, a0, a1, ancho):
        self.d.arc([(cx - rx) * 2, (cy - ry) * 2, (cx + rx) * 2, (cy + ry) * 2], a0, a1, fill=255,
                   width=max(2, int(ancho * 2)))
        return self

    def np(self):
        return np.asarray(self.im.resize((CW, CH), Image.LANCZOS), dtype=np.float32) / 255


def partes(pid, pr):
    """Las piezas de Tin o Tan, de atrás hacia adelante: (nombre, máscara, color, clase, grosor en px)."""
    R, g, cx = pr["R"], pr["grosor"] * pr["R"], CW / 2
    cadera = (cx, SUELO - pr["pierna"] * R)
    cuello = (cx, cadera[1] - pr["torso"] * R)
    cab = (cx, cuello[1] - pr["cuello"] * R - R * 0.92)
    hombro = (cx, cuello[1] + 0.16 * R)
    A = pr["brazo"] * R
    s = -1 if pid == "tan" else 1                              # el brazo del gesto: Tan a la izquierda, Tin a la derecha
    if pid == "tan":
        codo_g = (hombro[0] - 0.78 * A, hombro[1] + 0.50 * A)
        mano_g = (codo_g[0] - 0.42 * A, codo_g[1] - 0.80 * A)
        codo_o = (hombro[0] + 0.28 * A, hombro[1] + 0.78 * A)
        mano_o = (codo_o[0] + 0.14 * A, codo_o[1] + 0.78 * A)
    else:
        codo_g = (hombro[0] + 0.62 * A, hombro[1] + 0.56 * A)
        mano_g = (codo_g[0] + 0.78 * A, codo_g[1] - 0.14 * A)
        codo_o = (hombro[0] - 0.62 * A, hombro[1] + 0.62 * A)
        mano_o = (codo_o[0] - 0.82 * A, codo_o[1] + 0.18 * A)
    ab = pr["abre"] * R
    out = []

    def p(nombre, m, color, clase="cuerpo", grosor=g):
        out.append((nombre, m.np(), color, clase, grosor))

    cuerpo = pr.get("cuerpo", "tinta")
    for lado in (-1, 1):
        pie = (cx + lado * ab, SUELO - g * 0.4)
        p("pierna", Mascara().linea([cadera, pie], g), cuerpo)
        p("zapato", Mascara().elipse(pie[0] + lado * g * 0.5, SUELO - g * 0.45, g * 1.15, g * 0.6), cuerpo)
    p("torso", Mascara().linea([cadera, cuello], g * pr.get("torso_g", 1.0)), cuerpo, grosor=g * pr.get("torso_g", 1.0))
    p("brazo", Mascara().linea([hombro, codo_o, mano_o], g), cuerpo)
    p("mano", Mascara().elipse(*mano_o, g * 0.78), cuerpo)
    if pid == "tan":
        x0, y0 = cx + 0.18 * R, cuello[1] - 0.02 * R
        p("punta de bufanda", Mascara().poligono([(x0, y0), (x0 + 0.46 * R, y0 + 0.04 * R), (x0 + 0.60 * R, y0 + 1.05 * R),
                                                  (x0 + 0.20 * R, y0 + 1.12 * R)]), "mostaza_osc", "accesorio", 0.3 * R)
        p("rodete", Mascara().elipse(cab[0], cab[1] - 1.22 * R, 0.44 * R), "verde_osc", "cabeza", 0.44 * R)
        p("cabeza", Mascara().elipse(*cab, R), "verde", "cabeza", R)
        p("bufanda", Mascara().elipse(cx, cuello[1] - 0.04 * R, 0.66 * R, 0.23 * R), "mostaza", "accesorio", 0.24 * R)
    else:
        p("cabeza", Mascara().elipse(*cab, R), "naranja", "cabeza", R)
        p("gorra", Mascara().gajo(cab[0], cab[1] - 0.02 * R, 1.05 * R, 196, 344), "marron", "accesorio", 0.5 * R)
        p("visera", Mascara().elipse(cab[0] + 0.10 * R, cab[1] - 0.31 * R, 1.16 * R, 0.13 * R), "marron_claro", "accesorio",
          0.13 * R)
        p("botón", Mascara().elipse(cab[0], cab[1] - 1.07 * R, 0.09 * R), "marron", "accesorio", 0.09 * R)
        ang = math.radians(-38)
        fin = (mano_g[0] + math.cos(ang) * 1.05 * R, mano_g[1] + math.sin(ang) * 1.05 * R)
        ini = (mano_g[0] - math.cos(ang) * 0.25 * R, mano_g[1] - math.sin(ang) * 0.25 * R)
        p("lápiz", Mascara().linea([ini, fin], max(g * 0.55, 0.11 * R)), "amarillo", "accesorio", 0.1 * R)
        p("goma", Mascara().elipse(*ini, max(g * 0.30, 0.065 * R)), "tomate", "accesorio", 0.06 * R)
    p("brazo", Mascara().linea([hombro, codo_g, mano_g], g), cuerpo)
    p("mano", Mascara().elipse(*mano_g, g * 0.78), cuerpo)
    # --- la cara: todo lo oscuro en una pieza, los brillos en otra
    osc, cla, rub = Mascara(), Mascara(), Mascara()
    t = max(0.055 * R, 3)
    if pid == "tan":
        for lado in (-1, 1):
            ex, ey = cab[0] + lado * 0.40 * R, cab[1] + 0.02 * R
            osc.elipse(ex, ey, 0.135 * R, 0.15 * R)
            cla.elipse(ex - 0.04 * R, ey - 0.05 * R, 0.045 * R)
            osc.linea([(ex + lado * 0.12 * R, ey - 0.07 * R), (ex + lado * 0.27 * R, ey - 0.15 * R)], t)   # pestaña
            osc.linea([(ex - 0.17 * R, ey - 0.34 * R - (0.05 * R if lado > 0 else 0)),
                       (ex + 0.17 * R, ey - 0.34 * R - (0.05 * R if lado > 0 else 0))], t)                 # ceja
        osc.linea([(cab[0] - 0.14 * R, cab[1] + 0.42 * R), (cab[0] + 0.20 * R, cab[1] + 0.50 * R)], t)
    else:
        for lado in (-1, 1):
            ex, ey = cab[0] + lado * 0.37 * R, cab[1] + 0.12 * R
            osc.elipse(ex, ey, 0.27 * R, borde=t * 1.1)
            osc.elipse(ex, ey, 0.085 * R)
            cla.linea([(ex - 0.14 * R, ey - 0.08 * R), (ex - 0.07 * R, ey - 0.16 * R)], t * 0.7)
            rub.elipse(ex + lado * 0.30 * R, ey + 0.30 * R, 0.17 * R, 0.10 * R)
        osc.linea([(cab[0] - 0.10 * R, cab[1] + 0.12 * R), (cab[0] + 0.10 * R, cab[1] + 0.12 * R)], t)      # puente
        osc.arco(cab[0], cab[1] + 0.38 * R, 0.26 * R, 0.20 * R, 25, 155, t * 1.2)                           # sonrisa
    out.append(("rubor", rub.np(), "rubor", "rubor", t))
    out.append(("cara", osc.np(), "tinta", "cara", t))
    out.append(("brillos", cla.np(), "blanco", "brillo", t))
    return out


def lienzo(arriba, abajo=None):
    t = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    return np.broadcast_to(rgb(arriba) * (1 - t) + rgb(abajo or arriba) * t, (H, W, 3)).copy()


XS = {"tan": 190, "tin": 970}                                   # dónde se pega el lienzo de cada personaje


def vista(img, pid):
    return img[H - CH - 30:H - 30, XS[pid]:XS[pid] + CW]


def cerrar(img, nombre, nota, texto, ident=True):
    im = Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    d.text((70, 44), f"Tin & Tan · {nombre}", font=palitos.fuente(58), fill=texto)
    d.text((72, 118), nota, font=palitos.fuente(26), fill=texto)
    if ident:
        d.text((72, 1036), "Prueba del 2026-12-04, sin aprobar. Otro dibujo; mismos rasgos: rodete y bufanda mostaza (Tan), "
               "gorra, lentes y lápiz (Tin), y sus colores.", font=palitos.fuente(21), fill=texto)
    return im


# ------------------------------------------------------------------------------------------- estilos por piezas
def papel():
    """Papel recortado: cada pieza es un recorte de cartulina, sin línea, con su sombra sobre la de atrás."""
    rng = np.random.default_rng(3)
    grano = blur(rng.random((H, W), dtype=np.float32), 1.3)
    img = lienzo("#EADFC6") * (0.95 + 0.10 * grano[..., None])
    pr = dict(R=118, pierna=1.45, torso=1.25, cuello=0.05, brazo=0.82, grosor=0.34, abre=0.36, torso_g=1.5,
              cuerpo="#4A3A30")
    for pid in ("tan", "tin"):
        v = vista(img, pid)
        g2 = vista(grano[..., None] * np.ones(3, dtype=np.float32), pid)[..., 0]
        for nombre, m, color, clase, _ in partes(pid, pr):
            if clase in ("cara", "brillo", "rubor"):
                sobre(v, rgb(color), m * (0.75 if clase == "rubor" else 1))
                continue
            sobre(v, rgb("#5A4630"), blur(mover(m, 7, 9), 6) * 0.42)
            sobre(v, rgb(color) * (0.93 + 0.14 * g2[..., None]), m)
            sumar(v, "#FFFFFF", np.clip(m - mover(m, 2, 2), 0, 1) * 0.16)              # canto del papel
    return cerrar(img, "papel recortado", "Recortes de cartulina sin línea, por capas, cada una con su sombra. Cuerpo ancho y corto.",
                  C["tinta"])


def plastilina():
    """Plastilina: piezas con volumen, redondas y gruesas, con brillo y sombra de mesa."""
    img = lienzo("#CFE3EE", "#A9C9DA")
    img[SUELO + 20:] = rgb("#E9E2D4") * np.linspace(1.0, 0.86, H - SUELO - 20, dtype=np.float32)[:, None, None]
    pr = dict(R=138, pierna=0.95, torso=0.95, cuello=0.0, brazo=0.72, grosor=0.46, abre=0.42, torso_g=1.7,
              cuerpo="#5B4636")
    for pid in ("tan", "tin"):
        v = vista(img, pid)
        ps = partes(pid, pr)
        todo = np.clip(sum(m for _, m, _, cl, _ in ps if cl not in ("cara", "brillo", "rubor")), 0, 1)
        piso = np.zeros_like(todo)
        piso[SUELO - (H - CH - 30) - 12:SUELO - (H - CH - 30) + 30] = 1
        sombra = blur(np.clip(blur(mover(todo, 40, 0), 30) * 3, 0, 1) * piso, 9)
        sobre(v, rgb("#4A4238"), sombra * 0.45)
        for nombre, m, color, clase, grosor in ps:
            if clase == "rubor":
                sobre(v, rgb(color), blur(m, 3) * 0.7)
                continue
            if clase == "cara":
                sobre(v, rgb("#1A1512"), m)
                continue
            if clase == "brillo":
                sobre(v, rgb("#FFFFFF"), m)
                continue
            r = max(grosor * 0.55, 4)
            h = blurf(m, r * 0.6)
            gy, gx = np.gradient(h)
            k = r * 2.4
            luz = 0.80 + 0.55 * np.clip((-gx * -0.6 + -gy * -0.8) * k, -1, 1) + 0.10 * (h - 0.5)
            brillo = np.clip((-gx * -0.6 + -gy * -0.8) * k - 0.62, 0, 1) ** 2 * 1.6
            sobre(v, rgb("#3A3026"), blur(mover(m, 5, 7), 5) * 0.30)                      # sombra sobre la pieza de atrás
            sobre(v, np.clip(rgb(color) * luz[..., None] + brillo[..., None] * 0.55, 0, 1), m)
    return cerrar(img, "plastilina", "Piezas con volumen, gruesas y redondas, con brillo. Cabeza grande, cuerpo corto (proporción de muñeco).",
                  C["tinta"])


def collage():
    """Collage de recortes: cada pieza con borde blanco de tijera y trama de puntos; cuerpo en gris de foto, color solo en lo propio."""
    img = lienzo("#F4F1E8")
    yy, xx = np.mgrid[0:H, 0:W]
    img *= 1 - (((xx % 38 == 0) | (yy % 38 == 0)).astype(np.float32) * 0.10)[..., None]
    for (x0, y0, x1, y1), col in (((150, 250, 760, 700), "#F2C230"), ((1010, 330, 1640, 760), "#2F7F7A")):
        img[y0:y1, x0:x1] = rgb(col) * (1.0 if col == "#F2C230" else 0.0) + (rgb("#C8553D") if col != "#F2C230" else 0)
    pr = dict(R=150, pierna=1.25, torso=0.95, cuello=0.0, brazo=0.78, grosor=0.20, abre=0.32, torso_g=1.2,
              cuerpo="#4B4B4B")
    cy, cx = np.mgrid[0:CH, 0:CW].astype(np.float32)
    puntos = ((np.sin(cx * 0.55 + cy * 0.55) * np.sin(cx * 0.55 - cy * 0.55)) > 0.25).astype(np.float32)
    puntos = blur(puntos, 0.8)
    for pid in ("tan", "tin"):
        v = vista(img, pid)
        ps = partes(pid, pr)
        todo = np.clip(sum(m for _, m, _, cl, _ in ps if cl not in ("cara", "brillo", "rubor")), 0, 1)
        gordo = np.clip(blur(todo, 8) * 7, 0, 1)
        sobre(v, rgb("#3A352C"), blur(mover(gordo, 10, 12), 7) * 0.32)
        sobre(v, rgb("#FFFFFF"), gordo)
        for nombre, m, color, clase, _ in ps:
            if clase in ("cara", "brillo"):
                sobre(v, rgb(color), m)
            elif clase == "rubor":
                continue
            else:
                base = rgb(color)
                sobre(v, base * (1 - 0.30 * puntos[..., None]), m)
    return cerrar(img, "collage", "Recortes con borde blanco de tijera y trama de puntos sobre papel cuadriculado. Cabeza muy grande, cuerpo fino.",
                  C["tinta"])


def neon():
    """Neón: solo el tubo. Sin relleno; cada pieza es su contorno encendido, del color que la identifica."""
    img = lienzo("#0A0718", "#160B2A")
    yy, xx = np.mgrid[0:H, 0:W]
    ladr = (((yy % 46) < 2) | (((xx + (yy // 46) * 46) % 92) < 2)).astype(np.float32) * (yy < SUELO)
    img += rgb("#3A2A66") * ladr[..., None] * 0.25
    img[SUELO + 6:] = rgb("#0D0920")
    pr = dict(R=92, pierna=2.35, torso=2.0, cuello=0.12, brazo=1.15, grosor=0.10, abre=0.42)
    tono = {"tan": {"cuerpo": "#7CFFF0", "cabeza": "#3FE8D8"}, "tin": {"cuerpo": "#FFD08A", "cabeza": "#FF8A2E"}}
    for pid in ("tan", "tin"):
        v = vista(img, pid)
        for nombre, m, color, clase, grosor in partes(pid, pr):
            if clase == "brillo" or clase == "rubor":
                continue
            if clase in ("cabeza", "accesorio") and grosor > 12:
                tubo = np.clip(m - (blur(m, 4) > 0.93), 0, 1)                             # solo el contorno
                tubo = np.clip(blur(tubo, 1.2) * 1.6, 0, 1)
            else:
                tubo = m
            col = {"cuerpo": tono[pid]["cuerpo"], "cabeza": tono[pid]["cabeza"], "cara": "#FFFFFF"}.get(clase)
            if clase == "accesorio":
                col = {"mostaza": "#FFD23F", "mostaza_osc": "#FFD23F", "marron": "#FFB060", "marron_claro": "#FFB060",
                       "amarillo": "#FFF04A", "tomate": "#FF5A5A"}[color]
            if nombre == "rodete":
                col = tono[pid]["cabeza"]
            sumar(v, col, blur(tubo, 16) * 0.85)
            sumar(v, col, blur(tubo, 5) * 0.8)
            sumar(v, "#FFFFFF", tubo * 0.85)
            sumar(v, col, tubo * 0.5)
        refl = blur(np.clip(sum(m for _, m, _, _, _ in partes(pid, pr)), 0, 1), 40)
        sumar(v, tono[pid]["cabeza"], mover(refl, 0, 60) * (np.mgrid[0:CH, 0:CW][0] > SUELO - (H - CH - 30)) * 0.5)
    return cerrar(img, "neón", "Solo el tubo encendido, sin relleno. Figura alta y muy delgada; cada rasgo en su color.", "#F3E9D2")


# ------------------------------------------------------------------------------------- estilos con otra geometría
class Tabla:
    """Dibujo directo, al doble de tamaño y reducido."""

    def __init__(self, fondo):
        self.im = Image.new("RGB", (W * 2, H * 2), fondo)
        self.d = ImageDraw.Draw(self.im)

    def pts(self, pts):
        return [(x * 2, y * 2) for x, y in pts]

    def linea(self, pts, color, ancho):
        w = int(ancho * 2)
        self.d.line(self.pts(pts), fill=C.get(color, color), width=w, joint="curve")
        for x, y in self.pts(pts):
            self.d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=C.get(color, color))

    def elipse(self, cx, cy, rx, ry, color=None, borde=None, ancho=0):
        self.d.ellipse([(cx - rx) * 2, (cy - ry) * 2, (cx + rx) * 2, (cy + ry) * 2], fill=C.get(color, color) if color else None,
                       outline=C.get(borde, borde) if borde else None, width=int(ancho * 2))

    def caja(self, x0, y0, x1, y1, r, color, borde=None, ancho=0):
        self.d.rounded_rectangle([x0 * 2, y0 * 2, x1 * 2, y1 * 2], radius=r * 2, fill=C.get(color, color),
                                 outline=C.get(borde, borde) if borde else None, width=int(ancho * 2))

    def poligono(self, pts, color, borde=None, ancho=0):
        self.d.polygon(self.pts(pts), fill=C.get(color, color))
        if borde:
            self.linea(list(pts) + [pts[0]], borde, ancho)

    def arco(self, cx, cy, rx, ry, a0, a1, color, ancho):
        self.d.arc([(cx - rx) * 2, (cy - ry) * 2, (cx + rx) * 2, (cy + ry) * 2], a0, a1, fill=C.get(color, color), width=int(ancho * 2))

    def np(self):
        return np.asarray(self.im.resize((W, H), Image.LANCZOS), dtype=np.float32) / 255


def bloque():
    """Caricatura de bloque: la cabeza y el cuerpo son una sola pieza cuadrada con patas cortas y contorno grueso."""
    t = Tabla("#F6EEDB")
    t.linea([(120, SUELO + 4), (1800, SUELO + 4)], "#D9CBA8", 6)
    T, g = "tinta", 13
    for pid, cx in (("tan", 600), ("tin", 1320)):
        x0, x1, y1 = cx - 190, cx + 190, SUELO - 105
        y0 = y1 - 330
        t.elipse(cx, SUELO + 8, 210, 16, "#E4D7B8")
        for lado in (-1, 1):                                                       # patas
            px = cx + lado * 95
            t.linea([(px, y1 - 10), (px, SUELO - 14)], T, g)
            t.elipse(px + lado * 14, SUELO - 12, 30, 15, T)
        if pid == "tan":
            t.linea([(x0 + 8, y0 + 200), (x0 - 70, y0 + 235), (x0 - 105, y0 + 120)], T, g)   # brazo que pregunta
            t.elipse(x0 - 105, y0 + 120, 15, 15, T)
            t.linea([(x1 - 8, y0 + 210), (x1 + 60, y0 + 290)], T, g)
            t.elipse(x1 + 60, y0 + 290, 15, 15, T)
            t.elipse(cx, y0 - 34, 62, 62, "verde_osc", T, g)                                 # rodete
            t.caja(x0, y0, x1, y1, 46, "verde", T, g)
            t.poligono([(cx + 70, y1 - 78), (cx + 150, y1 - 74), (cx + 172, y1 + 62), (cx + 100, y1 + 70)], "mostaza_osc", T, g * 0.8)
            t.caja(x0 - 16, y1 - 96, x1 + 16, y1 - 38, 26, "mostaza", T, g)                  # bufanda
            for lado in (-1, 1):
                ex, ey = cx + lado * 82, y0 + 150
                t.elipse(ex, ey, 24, 27, T)
                t.elipse(ex - 8, ey - 9, 8, 8, "blanco")
                t.linea([(ex + lado * 22, ey - 12), (ex + lado * 46, ey - 26)], T, 8)
                t.linea([(ex - 30, ey - 62 - (10 if lado > 0 else 0)), (ex + 30, ey - 62 - (10 if lado > 0 else 0))], T, 9)
            t.linea([(cx - 24, y0 + 214), (cx + 34, y0 + 226)], T, 9)
        else:
            t.linea([(x0 + 8, y0 + 215), (x0 - 80, y0 + 262)], T, g)
            t.elipse(x0 - 80, y0 + 262, 15, 15, T)
            t.linea([(x1 - 8, y0 + 210), (x1 + 66, y0 + 232)], T, g)                          # brazo del lápiz
            t.linea([(x1 + 50, y0 + 246), (x1 + 150, y0 + 168)], "amarillo", 22)
            t.linea([(x1 + 50, y0 + 246), (x1 + 150, y0 + 168)], T, 4)
            t.elipse(x1 + 46, y0 + 249, 13, 13, "tomate", T, 4)
            t.elipse(x1 + 66, y0 + 232, 15, 15, T)
            t.caja(x0, y0, x1, y1, 46, "naranja", T, g)
            t.caja(x0 - 8, y0 - 46, x1 + 8, y0 + 70, 50, "marron", T, g)                      # gorra
            t.caja(x0 - 8, y0 + 44, x1 + 86, y0 + 82, 18, "marron_claro", T, g)               # visera
            t.elipse(cx, y0 - 50, 13, 13, "marron", T, 6)
            for lado in (-1, 1):
                ex, ey = cx + lado * 80, y0 + 170
                t.elipse(ex + lado * 62, ey + 62, 34, 20, "rubor")
                t.elipse(ex, ey, 54, 54, None, T, 11)
                t.elipse(ex, ey, 17, 17, T)
                t.linea([(ex - 30, ey - 16), (ex - 16, ey - 32)], "blanco", 7)
            t.linea([(cx - 26, y0 + 170), (cx + 26, y0 + 170)], T, 10)
            t.arco(cx, y0 + 236, 50, 38, 25, 155, T, 11)
    return cerrar(t.np(), "caricatura de bloque", "Cabeza y cuerpo en una sola pieza cuadrada, patas cortas y contorno grueso (como el «Cartoon Explainer» del reel).",
                  C["tinta"])


def isometrico():
    """Isométrico: Tin y Tan armados con cajas vistas desde arriba, en tres tonos por cara y sin línea."""
    t = Tabla("#EFE7D2")
    U = 118

    def tono(col, f):
        return tuple(int(min(255, v * 255 * f)) for v in rgb(col))

    def caja(o, x, y, z, dx, dy, dz, col):
        def P(a, b, c):
            return (o[0] + (a - b) * 0.866 * U, o[1] + (a + b) * 0.5 * U - c * U)
        t.poligono([P(x, y, z + dz), P(x + dx, y, z + dz), P(x + dx, y + dy, z + dz), P(x, y + dy, z + dz)], tono(col, 1.16))
        t.poligono([P(x + dx, y, z), P(x + dx, y + dy, z), P(x + dx, y + dy, z + dz), P(x + dx, y, z + dz)], tono(col, 1.0))
        t.poligono([P(x, y + dy, z), P(x + dx, y + dy, z), P(x + dx, y + dy, z + dz), P(x, y + dy, z + dz)], tono(col, 0.74))
        return P

    for pid, o in (("tan", (590, 760)), ("tin", (1330, 760))):
        def P(a, b, c):
            return (o[0] + (a - b) * 0.866 * U, o[1] + (a + b) * 0.5 * U - c * U)
        t.poligono([P(-0.9, -0.9, 0), P(1.9, -0.9, 0), P(1.9, 1.9, 0), P(-0.9, 1.9, 0)], "#E2D6B8")           # su losa
        t.poligono([P(-0.1, 0.5, 0), P(1.5, 0.5, 0), P(1.5, 1.7, 0), P(-0.1, 1.7, 0)], "#CDBF9C")            # sombra
        cuerpo = "#4A3A30"
        caja(o, 0.30, 0.05, 1.25, 0.34, 0.26, 1.10, cuerpo)                       # brazo de atrás
        caja(o, 0.30, 0.18, 0.0, 0.34, 0.30, 1.15, cuerpo)                        # piernas
        caja(o, 0.30, 0.62, 0.0, 0.34, 0.30, 1.15, cuerpo)
        caja(o, 0.22, 0.14, 1.15, 0.50, 0.82, 1.25, cuerpo)                       # torso
        if pid == "tan":
            caja(o, 0.30, 0.96, 1.25, 0.34, 0.26, 1.10, cuerpo)                   # brazo de adelante
            caja(o, 0.74, 0.72, 1.20, 0.10, 0.32, 1.15, "mostaza_osc")            # punta de la bufanda
            caja(o, -0.36, -0.44, 2.40, 1.66, 1.98, 0.24, "mostaza")              # bufanda
            caja(o, -0.26, -0.34, 2.64, 1.46, 1.78, 1.46, "verde")                # cabeza
            caja(o, 0.16, 0.20, 4.10, 0.62, 0.70, 0.52, "verde_osc")              # rodete
            cara = lambda a, b: P(1.20, -0.34 + a * 1.78, 2.64 + b * 1.46)        # noqa: E731
            for a in (0.30, 0.72):
                t.poligono([cara(a - 0.07, 0.50), cara(a + 0.07, 0.50), cara(a + 0.07, 0.70), cara(a - 0.07, 0.70)], "tinta")
                la = 1 if a > 0.5 else -1                                          # la pestaña sale hacia afuera
                t.linea([cara(a + la * 0.07, 0.68), cara(a + la * 0.13, 0.74)], "tinta", 5)
                t.poligono([cara(a - 0.05, 0.62), cara(a - 0.01, 0.62), cara(a - 0.01, 0.68), cara(a - 0.05, 0.68)], "blanco")
                t.linea([cara(a - 0.10, 0.90 + (0.04 if a > 0.5 else 0)), cara(a + 0.10, 0.90 + (0.04 if a > 0.5 else 0))], "tinta", 6)
            t.linea([cara(0.42, 0.26), cara(0.62, 0.22)], "tinta", 6)
        else:
            caja(o, -0.26, -0.34, 2.46, 1.46, 1.78, 1.46, "naranja")              # cabeza
            caja(o, -0.30, -0.38, 3.92, 1.54, 1.86, 0.44, "marron")               # gorra
            caja(o, 1.24, -0.38, 3.92, 0.50, 1.86, 0.10, "marron_claro")          # visera
            caja(o, 0.36, 0.40, 4.36, 0.22, 0.26, 0.12, "marron")                 # botón
            cara = lambda a, b: P(1.20, -0.34 + a * 1.78, 2.46 + b * 1.46)        # noqa: E731
            for a in (0.30, 0.72):
                aro = [cara(a + 0.15 * math.cos(k / 20 * 2 * math.pi), 0.58 + 0.19 * math.sin(k / 20 * 2 * math.pi)) for k in range(21)]
                t.linea(aro, "tinta", 6)
                t.poligono([cara(a - 0.04, 0.53), cara(a + 0.04, 0.53), cara(a + 0.04, 0.63), cara(a - 0.04, 0.63)], "tinta")
            t.linea([cara(0.45, 0.58), cara(0.57, 0.58)], "tinta", 6)
            t.linea([cara(0.36, 0.26), cara(0.50, 0.20), cara(0.66, 0.26)], "tinta", 6)
            caja(o, 0.30, 0.96, 1.95, 0.28, 0.95, 0.28, cuerpo)                   # brazo extendido hacia el lado
            caja(o, 0.36, 1.74, 1.83, 0.16, 0.16, 0.12, "tomate")                 # goma
            caja(o, 0.36, 1.74, 1.95, 0.16, 0.16, 1.25, "amarillo")               # lápiz en alto
    return cerrar(t.np(), "isométrico", "Armados con cajas vistas desde arriba, tres tonos por cara y sin línea. Cabeza cúbica.", C["tinta"])


VARIANTES = {"papel": papel, "plastilina": plastilina, "collage": collage, "neon": neon, "bloque": bloque,
             "isometrico": isometrico}


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    carpeta = Path(sys.argv[1])
    carpeta.mkdir(parents=True, exist_ok=True)
    for nombre in (sys.argv[2:] or VARIANTES):
        ruta = carpeta / f"variante_{nombre}.png"
        VARIANTES[nombre]().save(ruta)
        print(ruta)


if __name__ == "__main__":
    main()
