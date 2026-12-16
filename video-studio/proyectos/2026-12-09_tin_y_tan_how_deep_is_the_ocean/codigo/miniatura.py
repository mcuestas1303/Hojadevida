"""Imagen de entrada de TIN-EN-L-002: Tin y Tan de muy cerca, con fuego en los ojos, en la fosa que arde desde abajo.
No es un fotograma: agranda la llama del farol (historias/gancho_titulo_e_imagen.md). Pintada por código, 0 créditos.
Uso: python miniatura.py <carpeta de salida>   -> miniatura_C.png y miniatura_C_celular.png. Las versiones A y B (sin texto gancho) son las del commit anterior."""
import math
import random
import sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont
import numpy as np

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ / "herramientas"))
import palitos as P  # noqa: E402

W, H, S = 1280, 720, P.SS
R = 194
CY = 297
CARAS = {"tan": (437, 10), "tin": (843, -10)}          # centro x y giro (positivo = antihorario): se abren arriba y se tocan en las mejillas
NEGRO, ROJO, NARANJA, AMARILLO, CLARO = "#140A0A", "#D6321C", "#FF7A1A", "#FFD23A", "#FFF6C8"


class Capa(P.Lienzo):
    def __init__(self):
        self.ancho, self.alto = W, H
        self.img = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.img)


def curva(pts, n=14):
    """Catmull-Rom cerrada."""
    out, k = [], len(pts)
    for i in range(k):
        a, b, c, d = (pts[(i + j - 1) % k] for j in range(4))
        for q in range(n):
            t = q / n
            out.append(tuple(0.5 * (2 * b[m] + (c[m] - a[m]) * t + (2 * a[m] - 5 * b[m] + 4 * c[m] - d[m]) * t * t
                                    + (3 * b[m] - a[m] - 3 * c[m] + d[m]) * t ** 3) for m in (0, 1)))
    return out


# llama de tres lenguas, base en (0, 0), alto 1 hacia arriba
LLAMA = [(0, 0.02), (-0.27, -0.06), (-0.38, -0.27), (-0.31, -0.46), (-0.30, -0.66), (-0.17, -0.50), (-0.11, -0.66), (0.05, -1.0),
         (0.11, -0.72), (0.20, -0.52), (0.31, -0.74), (0.33, -0.48), (0.39, -0.27), (0.27, -0.06)]
GOTA = [(0, 0), (-0.24, -0.1), (-0.28, -0.3), (-0.12, -0.55), (0.02, -0.85), (0.12, -0.55), (0.28, -0.3), (0.24, -0.1)]


def llama(pl, x, base, alto, ancho=1.0, espejo=1, contorno=0.045, giro=0.0):
    ca, sa = math.cos(math.radians(giro)), math.sin(math.radians(giro))          # la llama sube derecha aunque la cabeza se incline

    def pone(forma, e, dy, col):
        q = []
        for a, b in curva(forma):
            u, v = espejo * a * alto * e * ancho, alto * 0.45 - dy * alto + b * alto * e          # gira alrededor del centro del ojo
            q.append(pl.p(x + u * ca - v * sa, base - alto * 0.45 + u * sa + v * ca))
        pl.d.polygon(q, fill=col)
        return q
    if contorno:
        q = pone(LLAMA, 1, 0, NEGRO)
        w = contorno * pl.r
        for (x0, y0), (x1, y1) in zip(q, q[1:] + q[:1]):
            for k in range(6):
                a, b = x0 + (x1 - x0) * k / 6, y0 + (y1 - y0) * k / 6
                pl.d.ellipse([a - w, b - w, a + w, b + w], fill=NEGRO)
    pone(LLAMA, 1, 0, NARANJA)
    pone(LLAMA, 0.74, 0.04, AMARILLO)
    pone(GOTA, 0.52, 0.06, CLARO)


def rostro(pl, pid, giro):
    m = P.PERSONAJES[pid]["cara"]
    oy = m["ojo_y"]
    for ox in (-0.36, 0.36):
        h = 1 if ox > 0 else -1
        if pid == "tin":
            pl.circulo(ox, oy, 0.30, relleno=NEGRO, contorno="tinta", ancho=0.06)
            llama(pl, ox, oy + 0.232, 0.52, 1.04, h, 0, giro)
            pl.arco(ox, oy, 0.235, 0.235, 200, 232, ancho=0.04, tinta="blanco")
        else:
            llama(pl, ox, oy + 0.25, 0.60, 1.0, h, 0.045, giro)
            pl.linea([(ox + h * 0.27, oy - 0.02), (ox + h * 0.38, oy - 0.07)], ancho=0.045)
            pl.linea([(ox + h * 0.27, oy + 0.08), (ox + h * 0.385, oy + 0.07)], ancho=0.045)
        cy = -0.27 if pid == "tin" else -0.46          # cejas firmes, bajas hacia el centro
        pl.linea([(ox - h * 0.17, cy + 0.085), (ox + h * 0.17, cy - 0.065)], ancho=0.085)
    if pid == "tin":
        pl.linea([(-0.07, oy - 0.03), (0.07, oy - 0.03)], ancho=0.055)
    b = m["boca_y"] + 0.04
    pl.linea([(-0.19, b), (0.19, b)], ancho=0.075)


def personaje(pid):
    cx, giro = CARAS[pid]
    cuerpo = Capa()
    pl = P.Pluma(cuerpo, cx, CY, R, espejo=(pid == "tan"))
    hy = 1.24
    pl.linea([(0, 0.95), (0, 2)])
    pl.linea([(-0.5, 1.75), (0, hy), (0.5, 1.75)])
    if pid == "tan":
        P.bufanda(pl, "frente", 1, 0.98)
    cab = Capa()
    pc = P.Pluma(cab, cx, CY, R, espejo=False)
    if pid == "tan":
        P.rodete(pc, "frente", 1)
    pc.circulo(0, 0, 1.0, relleno=P.PERSONAJES[pid]["cabeza"])
    rostro(pc, pid, giro)
    if pid == "tin":
        P.gorra(pc, "frente", 1, True)
    cab.img = cab.img.rotate(giro, resample=Image.BICUBIC, center=(cx * S, CY * S))
    # brasa: solo el borde de abajo de la cabeza, por dentro de la silueta (sin halo afuera)
    a = cab.img.getchannel("A")
    borde = ImageChops.subtract(a, ImageChops.offset(a, 0, -int(0.1 * R * S))).filter(ImageFilter.GaussianBlur(5 * S))
    sube = Image.linear_gradient("L").resize((W * S, int(0.8 * R * S)))          # nace a media cara y crece hacia el mentón
    peso = Image.new("L", a.size, 0)
    peso.paste(sube, (0, int((CY + 0.2 * R) * S)))
    tinte = Image.new("RGBA", a.size, (255, 70, 25, 255))
    tinte.putalpha(ImageChops.multiply(ImageChops.multiply(borde, a), peso).point(lambda v: int(v * 0.55)))
    cab.img.alpha_composite(tinte)
    cuerpo.img.alpha_composite(cab.img)
    return cuerpo.img


def fondo():
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    t = np.clip((yy - 170) / (H - 170), 0, 1) ** 2.0
    centro = np.exp(-((xx - 640) / 420) ** 2)
    f = np.clip(t * (0.55 + 0.75 * centro), 0, 1)[..., None]
    c0, c1, c2 = np.array([5, 6, 14.]), np.array([150, 22, 12.]), np.array([255, 112, 28.])
    img = np.where(f < 0.6, c0 + (c1 - c0) * (f / 0.6), c1 + (c2 - c1) * ((f - 0.6) / 0.4))
    base = Image.fromarray(img.astype("uint8")).resize((W * S, H * S), Image.BICUBIC).convert("RGBA")
    rnd = random.Random(6)
    for lado in (-1, 1):          # las dos paredes que se cierran
        borde = [(640 + lado * (95 + 90 * (y / H) + rnd.uniform(-26, 26)), y) for y in range(-20, 761, 65)]
        mask = Image.new("L", base.size, 0)
        d = ImageDraw.Draw(mask)
        ext = -10 if lado < 0 else W + 10
        d.polygon([(x * S, y * S) for x, y in borde] + [(ext * S, 760 * S), (ext * S, -20 * S)], fill=255)
        tt = np.clip((yy - 250) / (H - 250), 0, 1)[..., None] ** 1.7
        roca = np.array([20, 18, 26.]) * (1 - tt) + np.array([104, 26, 18.]) * tt
        pared = Image.fromarray(roca.astype("uint8")).resize(base.size, Image.BICUBIC).convert("RGBA")
        dp = ImageDraw.Draw(pared)
        for fila, y in enumerate(range(0, H, 90)):          # bloques, como en el tramo 6
            dp.line([(0, y * S), (W * S, (y + 4) * S)], fill=(8, 7, 12, 255), width=4 * S)
            for x in range((fila % 2) * 85, W, 170):
                dp.line([(x * S, y * S), (x * S, (y + 90) * S)], fill=(8, 7, 12, 255), width=4 * S)
        base.paste(pared, (0, 0), mask)
        ImageDraw.Draw(base).line([(x * S, y * S) for x, y in borde], fill=(190, 52, 24, 255), width=5 * S, joint="curve")
    d = ImageDraw.Draw(base)
    for _ in range(70):          # chispas que suben
        x, y = rnd.uniform(0, W), H - abs(rnd.gauss(0, 300))
        r = rnd.uniform(1.5, 5)
        d.ellipse([(x - r) * S, (y - r * 1.5) * S, (x + r) * S, (y + r * 1.5) * S], fill=rnd.choice([NARANJA, AMARILLO, ROJO]))
    return base


def oscurece_abajo(img):
    """El suelo del cuadro se apaga detrás del texto para que las letras de fuego resalten."""
    yy = np.mgrid[0:H, 0:W][0].astype(float)
    v = (np.clip((yy - 470) / 90, 0, 1) * 205).astype("uint8")
    capa = Image.new("RGBA", img.size, (14, 5, 8, 255))
    capa.putalpha(Image.fromarray(v).resize(img.size, Image.BICUBIC))
    img.alpha_composite(capa)


def renglon(img, s, ancho, base, engorda, borde, arriba, abajo):
    """Texto centrado con ese ancho en píxeles y la base en `base`; degradado de `arriba` a `abajo`."""
    ruta = str(RAIZ / "herramientas/fuentes/InterDisplay-Medium.otf")
    tam = 10
    while ImageFont.truetype(ruta, tam + 1).getlength(s) + 2 * engorda * len(s) < ancho:
        tam += 1
    f = ImageFont.truetype(ruta, tam * S)
    paso = 2 * engorda * S          # lo que engorda cada letra se le devuelve como separación
    x = W * S / 2 - (f.getlength(s) + paso * (len(s) - 1)) / 2
    sitios = [(x + f.getlength(s[:i]) + paso * i, c) for i, c in enumerate(s)]
    def mascara(w):
        m = Image.new("L", img.size, 0)
        for xl, c in sitios:
            ImageDraw.Draw(m).text((xl, base * S), c, font=f, anchor="ls", fill=255, stroke_width=int(w * S), stroke_fill=255)
        return m
    img.paste(Image.new("RGBA", img.size, NEGRO), (0, 0), mascara(engorda + borde))
    letra = mascara(engorda)
    x0, y0, x1, y1 = letra.getbbox()
    t = np.clip((np.arange(H * S) - y0) / (y1 - y0), 0, 1)[:, None]
    g = np.array(arriba) * (1 - t) + np.array(abajo) * t
    img.paste(Image.fromarray(np.repeat(g[:, None, :], W * S, 1).astype("uint8")).convert("RGBA"), (0, 0), letra)
    print(s, "tam", tam, "caja", [round(v / S) for v in (x0, y0, x1, y1)])


def main():
    sal = Path(sys.argv[1])
    sal.mkdir(parents=True, exist_ok=True)
    img = fondo()
    for pid in ("tan", "tin"):
        img.alpha_composite(personaje(pid))
    oscurece_abajo(img)
    renglon(img, "THE HADES ZONE", 1215, 640, 6, 9, (255, 226, 70), (255, 92, 16))
    renglon(img, "How Deep Is the Ocean?", 660, 705, 0.6, 6, (255, 246, 226), (255, 246, 226))
    fin = img.convert("RGB").resize((W, H), Image.LANCZOS)
    fin.save(sal / "miniatura_C.png", optimize=True)
    hoja = Image.new("RGB", (520, 200), "#FFFFFF")
    hoja.paste(fin.resize((320, 180), Image.LANCZOS), (10, 10))
    hoja.paste(fin.resize((168, 94), Image.LANCZOS), (340, 10))
    hoja.save(sal / "miniatura_C_celular.png")


main()
