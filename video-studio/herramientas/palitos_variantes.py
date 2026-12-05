#!/usr/bin/env python3
"""Tin y Tan redibujados en otros estilos: parecen otros personajes, pero son ellos (0 créditos, por código).

Pedido del dueño (2026-12-04): «cambia a Tin y Tan con base a los estilos; es como que si surgieran más de un tipo de
sheets; parecerían otros personajes, pero ya sabemos que es Tin y Tan pero con otros estilos».
Decisión del dueño (2026-12-05): «el único que no me gusta es el de plastilina; los demás me gustan». Plastilina se
retiró; quedan papel, collage, neón, bloque e isométrico, cada uno con su hoja completa.

A diferencia de `palitos_estilos.py` (mismo dibujo, otra luz), aquí **cambia el dibujo**: proporciones, material y
trazo. Lo que no cambia es lo que los hace reconocibles:
    Tan: cabeza redonda verde azulado, rodete arriba, bufanda mostaza con una punta que cuelga, pestañas.
    Tin: cabeza naranja, gorra marrón con visera y botón, lentes redondos, lápiz amarillo en la mano.

Uso:  python palitos_variantes.py <carpeta> [papel collage neon bloque isometrico]
Por cada estilo escribe: variante_<estilo>.png (los dos juntos); hoja_<estilo>_tan.png y hoja_<estilo>_tin.png
(vuelta, poses, expresiones y el lápiz bumerán); hoja_<estilo>_<tan|tin>_poses.png (saluda, señala, piensa, encoge,
celebra, camina), hoja_<estilo>_duda.png (el rival) y, en papel, collage y neón, hoja_<estilo>_<tan|tin>_accion.png.
Con --poses, --duda o --accion escribe solo esas hojas.
Con --recortes [papel collage] [--sol=35] [--largo=0.7] escribe las figuras sin fondo, por capas y con la sombra del
piso aparte, para ponerlas sobre una foto o un clip real (ver `sombra_piso`).
Requiere Pillow y numpy.
"""
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import palitos  # noqa: E402

W, H, CW, CH, SUELO = 1920, 1080, 760, 1000, 930                # la hoja y la celda de un personaje
C = {"tinta": "#2B2420", "verde": "#2F7F7A", "verde_osc": "#23615D", "naranja": "#E07A2E", "marron": "#7A4B2A",
     "marron_claro": "#9C6A44", "mostaza": "#E8B33B", "mostaza_osc": "#C9932A", "amarillo": "#F2C230",
     "blanco": "#FFF8EC", "rubor": "#E9967A", "crema": "#F3E9D2", "tomate": "#C8553D"}
EXPRESIONES = ("feliz", "curiosidad", "sorpresa", "duda")
PROPIA = {"tan": "curiosidad", "tin": "feliz"}                  # la expresión de cada uno cuando no se pide otra
DISENOS = {}                                                    # personajes de ficha (herramientas/fabrica.py): id → diseño


def rgb(h):
    h = C.get(h, h).lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], dtype=np.float32) / 255


def blur(a, r):
    im = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
    return np.asarray(im.filter(ImageFilter.GaussianBlur(r)), dtype=np.float32) / 255


def mover(a, dx, dy):
    return np.roll(np.roll(a, dy, axis=0), dx, axis=1)


def sobre(img, color, a):
    img[:] = img * (1 - a[..., None]) + color * a[..., None]


def sumar(img, color, f):
    img[:] = np.clip(img + rgb(color) * f[..., None], 0, 1)


def arco_pts(cx, cy, rx, ry, a0, a1, n=14):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * k / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * k / n)))
            for k in range(n + 1)]


# ------------------------------------------------------------------------------------------------ la cara
def cara_prims(pid, expresion, vista="frente"):
    """La cara como lista de figuras en unidades de radio de cabeza (x a la derecha, y hacia abajo, origen en el centro):
    ("d", x, y, rx, ry, tono) es un disco y ("l", puntos, grosor, tono) una línea. La usan todos los estilos."""
    t, out = 0.06, []

    def d(x, y, rx, ry, tono="tinta"):
        out.append(("d", x, y, rx, ry, tono))

    def ln(pts, w=t, tono="tinta"):
        out.append(("l", pts, w, tono))

    arriba = expresion == "arriba"                               # mira hacia arriba: la sorpresa con los ojos altos
    expresion = "sorpresa" if arriba else expresion
    boca = {"feliz": "sonrisa", "curiosidad": "ladeada", "sorpresa": "o", "duda": "chica"}[expresion]
    e = 1.18 if expresion == "sorpresa" else 1.0
    if pid in DISENOS:                                          # la cara de un personaje de ficha: sus ojos y cejas
        ojos = DISENOS[pid].get("ojos", "punto")
        pid = {"pestana": "tan", "lentes": "tin"}.get(ojos, ojos)
    if pid in ("punto", "grande", "raya"):
        sube = {"feliz": (0.02, 0.02), "curiosidad": (0.0, 0.08), "sorpresa": (0.13, 0.13), "duda": (-0.04, 0.10)}[expresion]
        r = {"punto": 0.085, "grande": 0.17, "raya": 0.0}[pid] * e
        for i, lado in enumerate((1,) if vista == "perfil" else (-1, 1)):
            ex, ey = (0.50 if vista == "perfil" else lado * 0.38), (-0.06 if arriba else 0.04)
            if pid == "raya":
                ln([(ex - 0.12, ey), (ex + 0.12, ey)], t * 1.3) if expresion != "sorpresa" else d(ex, ey, 0.09, 0.09)
            else:
                d(ex, ey, r, r * 1.1)
                if pid == "grande":
                    d(ex - 0.05, ey - 0.06, 0.05, 0.05, "blanco")
            cae = 0.05 if (expresion == "duda" and lado < 0) else 0.0
            ln([(ex - 0.16, ey - 0.30 - sube[i]), (ex + 0.16, ey - 0.30 - sube[i] + cae)])
        if vista == "perfil":
            bx, by = 0.62, 0.45
            if boca == "sonrisa":
                ln(arco_pts(bx, by - 0.06, 0.17, 0.13, 20, 150), t * 1.2)
            elif boca == "o":
                d(bx + 0.05, by + 0.03, 0.08, 0.11)
            else:
                ln([(bx - 0.12, by), (bx + 0.15, by + (0.05 if boca == "ladeada" else 0))])
            return out
    if vista == "perfil":
        if pid == "tan":
            sube = {"feliz": 0.02, "curiosidad": 0.07, "sorpresa": 0.13, "duda": -0.03}[expresion]
            d(0.50, 0.02, 0.135 * e, 0.15 * e)
            d(0.46, -0.03, 0.045, 0.045, "blanco")
            ln([(0.62, -0.05), (0.77, -0.13)])
            ln([(0.33, -0.34 - sube), (0.67, -0.36 - sube)])
            bx, by = 0.66, 0.45
        else:
            if expresion == "feliz":
                d(0.30, 0.46, 0.17, 0.10, "rubor")
            ln(arco_pts(0.52, 0.12, 0.27, 0.27, 0, 360, 24), 0.07)
            d(0.54, 0.12, 0.085 * e, 0.085 * e)
            ln([(0.38, 0.04), (0.45, -0.04)], 0.04, "blanco")
            ln([(0.26, 0.08), (-0.55, 0.0)])
            bx, by = 0.60, 0.50
        if boca == "sonrisa":
            ln(arco_pts(bx, by - 0.06, 0.17, 0.13, 20, 150), t * 1.2)
        elif boca == "ladeada":
            ln([(bx - 0.15, by), (bx + 0.15, by + 0.05)])
        elif boca == "o":
            d(bx + 0.05, by + 0.03, 0.08, 0.11)
        else:
            ln([(bx - 0.05, by + 0.02), (bx + 0.15, by)])
        return out
    if pid in ("punto", "grande", "raya"):
        pass
    elif pid == "tan":
        sube = {"feliz": (0.02, 0.02), "curiosidad": (0.0, 0.07), "sorpresa": (0.13, 0.13), "duda": (-0.04, 0.10)}[expresion]
        for i, lado in enumerate((-1, 1)):
            ex, ey = lado * 0.40, (-0.08 if arriba else 0.02)
            d(ex, ey, 0.135 * e, 0.15 * e)
            d(ex - 0.04, ey - 0.05 - (0.04 if arriba else 0), 0.045, 0.045, "blanco")
            ln([(ex + lado * 0.12, ey - 0.07), (ex + lado * 0.27, ey - 0.15)])                  # pestaña
            cae = 0.05 if (expresion == "duda" and lado < 0) else 0.0
            ln([(ex - 0.17, ey - 0.34 - sube[i]), (ex + 0.17, ey - 0.34 - sube[i] + cae)])      # ceja
    else:
        mx, my = {"feliz": (0, 0), "curiosidad": (0.06, 0), "sorpresa": (0, 0), "duda": (-0.05, -0.05)}[expresion]
        my -= 0.11 if arriba else 0
        for lado in (-1, 1):
            ex, ey = lado * 0.37, 0.12
            if expresion == "feliz":
                d(ex + lado * 0.30, ey + 0.30, 0.17, 0.10, "rubor")
            ln(arco_pts(ex, ey, 0.27, 0.27, 0, 360, 24), 0.07)
            d(ex + mx, ey + my, 0.085 * e, 0.085 * e)
            ln([(ex - 0.14, ey - 0.08), (ex - 0.07, ey - 0.16)], 0.04, "blanco")
        ln([(-0.10, 0.12), (0.10, 0.12)])                                                       # puente
    if boca == "sonrisa":
        ln(arco_pts(0, 0.38, 0.26, 0.20, 25, 155), t * 1.2)
    elif boca == "ladeada":
        ln([(-0.14, 0.42), (0.20, 0.50)])
    elif boca == "o":
        d(0, 0.52, 0.10, 0.13)
    else:
        ln([(0.02, 0.49), (0.24, 0.46)])
    return out


# ------------------------------------------------------------------------- estilos por piezas (papel, collage, neón)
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

    def elipse(self, cx, cy, rx, ry=None):
        ry = rx if ry is None else ry
        self.d.ellipse([(cx - rx) * 2, (cy - ry) * 2, (cx + rx) * 2, (cy + ry) * 2], fill=255)
        return self

    def poligono(self, pts):
        self.d.polygon([(x * 2, y * 2) for x, y in pts], fill=255)
        return self

    def gajo(self, cx, cy, r, a0, a1):
        self.d.chord([(cx - r) * 2, (cy - r) * 2, (cx + r) * 2, (cy + r) * 2], a0, a1, fill=255)
        return self

    def np(self):
        return np.asarray(self.im.resize((CW, CH), Image.LANCZOS), dtype=np.float32) / 255


PR = {"papel": dict(R=118, pierna=1.45, torso=1.25, cuello=0.05, brazo=0.82, grosor=0.34, abre=0.36, torso_g=1.5,
                    cuerpo="#4A3A30"),
      "collage": dict(R=150, pierna=1.25, torso=0.95, cuello=0.0, brazo=0.78, grosor=0.20, abre=0.32, torso_g=1.2,
                      cuerpo="#4B4B4B"),
      "neon": dict(R=92, pierna=2.35, torso=2.0, cuello=0.12, brazo=1.15, grosor=0.10, abre=0.42, rival="#FF2BD6")}
PR["papel"]["rival"], PR["collage"]["rival"] = "#2B2420", "#1E1E1E"

# brazos: (codo, mano) del brazo del gesto y del otro, en largos de brazo desde el hombro; x hacia afuera, y hacia abajo
_BAJO = ((0.28, 0.80), (0.40, 1.60))
_ALTO = ((1.00, -0.15), (1.55, -0.85))
BRAZOS = {"firme": (_BAJO, _BAJO), "asombro": (_ALTO, _ALTO), "lanza": (((0.95, -0.20), (1.55, -0.90)), ((0.45, 0.70), (0.95, 1.20))),
          "lanza_sin": (((0.95, -0.20), (1.55, -0.90)), ((0.45, 0.70), (0.95, 1.20))),
          "mira": (_ALTO, _BAJO), "saluda": (((0.85, -0.05), (1.15, -0.95)), _BAJO),
          "senala": (((0.85, 0.05), (1.70, -0.05)), _BAJO), "piensa": (((0.70, 0.55), (0.30, -0.15)), ((0.50, 0.60), (-0.10, 0.75))),
          "encoge": (((0.75, 0.45), (1.25, -0.05)),) * 2, "celebra": (((1.00, -0.45), (1.60, -1.30)),) * 2,
          "gesto": {"tan": (((0.78, 0.50), (1.20, -0.30)), ((0.28, 0.78), (0.42, 1.56))),
                    "tin": (((0.62, 0.56), (1.40, 0.42)), ((0.62, 0.62), (1.44, 0.80)))}}


# poses de acción, de perfil y mirando a la derecha: inclinación del torso; brazos (adelante, atrás) como (codo, mano) en
# largos de brazo; piernas (atrás, adelante) como (rodilla, pie) en largos de pierna desde la cadera; alto de la cadera
ACCION = {
    "corre": dict(lean=0.25, brazos=(((0.55, 0.55), (1.05, 0.05)), ((-0.55, 0.45), (-0.95, 0.95))),
                  piernas=(((-0.30, 0.55), (-0.90, 0.45)), ((0.55, 0.35), (0.75, 0.85))), alto=0.92),
    "salta": dict(lean=0.05, brazos=(((0.90, -0.20), (1.60, -0.90)), ((-0.90, -0.10), (-1.50, -0.70))),
                  piernas=(((-0.15, 0.45), (-0.50, 0.75)), ((0.35, 0.35), (0.10, 0.70))), alto=1.45),
    "aterriza": dict(lean=0.30, brazos=(((0.80, 0.30), (1.30, 0.75)), ((-0.90, 0.10), (-1.50, -0.30))),
                     piernas=(((-0.40, 0.25), (-0.35, 0.55)), ((0.45, 0.25), (0.30, 0.55))), alto=0.55),
    "empuja": dict(lean=0.30, brazos=(((0.85, 0.10), (1.65, 0.00)), ((0.80, 0.25), (1.60, 0.20))),
                   piernas=(((-0.45, 0.50), (-0.95, 0.95)), ((0.40, 0.50), (0.25, 0.95))), alto=0.95),
    "golpea": dict(lean=0.18, brazos=(((0.50, -0.30), (0.90, -0.90)), ((0.30, -0.10), (0.70, -0.60))), herramienta=True,
                   piernas=(((-0.35, 0.50), (-0.70, 0.95)), ((0.35, 0.45), (0.45, 0.95))), alto=0.95),
    "patada": dict(lean=-0.20, brazos=(((0.40, 0.50), (0.80, 0.10)), ((-0.60, 0.30), (-1.00, -0.20))),
                   piernas=(((-0.02, 0.50), (-0.05, 1.00)), ((0.55, -0.05), (1.10, -0.20))), alto=1.0),
    # vuelo (2026-12-05, para «la pelea explica»): tendido hacia adelante, subiendo con el puño arriba y planeando
    "vuela": dict(lean=0.92, brazos=(((0.95, -0.40), (1.85, -0.62)), ((0.85, -0.12), (1.70, -0.22))),
                  piernas=(((-0.50, 0.10), (-1.00, 0.14)), ((-0.45, 0.24), (-0.95, 0.38))), alto=1.9),
    "vuela_sube": dict(lean=0.15, brazos=(((0.80, -0.55), (1.05, -1.50)), ((-0.35, 0.60), (-0.30, 1.25))),
                       piernas=(((-0.10, 0.50), (-0.20, 1.00)), ((0.42, 0.32), (0.15, 0.78))), alto=1.35),
    "planea": dict(lean=0.75, brazos=(((-0.70, -0.05), (-1.45, 0.02)), ((-0.65, 0.12), (-1.35, 0.30))),
                   piernas=(((-0.50, 0.22), (-1.00, 0.36)), ((-0.48, 0.30), (-0.98, 0.50))), alto=1.8),
    # relevo del lápiz en vuelo (2026-12-05, firma «dentro de la acción», FIRMA_LAPIZ_BUMERAN.md 4.4)
    "pasa_lapiz": dict(lean=0.92, brazos=(((0.95, -0.55), (1.80, -1.05)), ((-0.50, 0.20), (-1.10, 0.35))),
                       piernas=(((-0.50, 0.10), (-1.00, 0.14)), ((-0.45, 0.24), (-0.95, 0.38))), alto=1.9),
    "atrapa_vuelo": dict(lean=0.70, brazos=(((0.70, -0.75), (1.05, -1.65)), ((0.60, 0.10), (1.20, 0.20))),
                         piernas=(((-0.50, 0.10), (-1.00, 0.14)), ((-0.45, 0.24), (-0.95, 0.38))), alto=1.85),
    "lanza_vuelo_atras": dict(lean=0.60, brazos=(((-0.55, 0.45), (-1.15, 0.75)), ((0.80, -0.10), (1.50, -0.30))),
                              piernas=(((-0.50, 0.10), (-1.00, 0.14)), ((-0.45, 0.24), (-0.95, 0.38))), alto=1.85),
    "lanza_vuelo": dict(lean=0.85, brazos=(((0.85, -0.60), (1.55, -1.30)), ((-0.40, 0.30), (-0.90, 0.60))),
                        piernas=(((-0.50, 0.10), (-1.00, 0.14)), ((-0.45, 0.24), (-0.95, 0.38))), alto=1.85),
}


def es_duda(pid):
    """El rival o una versión suya de otro universo (ficha con base «duda»)."""
    return pid == "duda" or (DISENOS.get(pid) or {}).get("base") == "duda"


def esqueleto(pr):
    R, cx = pr["R"], CW / 2
    cadera = (cx, SUELO - pr["pierna"] * R)
    cuello = (cx, cadera[1] - pr["torso"] * R)
    return dict(R=R, cx=cx, g=pr["grosor"] * R, A=pr["brazo"] * R, cadera=cadera, cuello=cuello,
                cab=(cx, cuello[1] - pr["cuello"] * R - R * 0.92), hombro=(cx, cuello[1] + 0.16 * R))


def partes(pid, pr, vista="frente", pose="gesto", expresion=None):
    """Las piezas de Tin o Tan, de atrás hacia adelante: (nombre, máscara, color, clase, grosor en px)."""
    if es_duda(pid):
        return partes_duda(pr, vista, pose, DISENOS.get(pid))
    e = esqueleto(pr)
    R, g, cx, A, cadera, cuello, cab, hombro = (e[k] for k in ("R", "g", "cx", "A", "cadera", "cuello", "cab", "hombro"))
    perfil, espalda = vista == "perfil", vista == "espalda"
    camina = perfil and pose == "camina"
    accion = ACCION.get(pose) if perfil else None
    if espalda or (perfil and not camina and not accion):
        pose = "firme"
    dis = DISENOS.get(pid)
    s = -1 if pid == "tan" else 1                              # el brazo del gesto: Tan a la izquierda, Tin a la derecha
    lapiz = "mano" if (pid == "tin" and pose != "mira") else ("vuelo" if pose in ("lanza", "lanza_sin") else None)
    if dis:
        s, lapiz = dis.get("mano", 1), ("mano" if (dis.get("objeto") and pose != "mira") else None)
    Lp = pr["pierna"] * R
    if accion:
        lean, Tt = accion["lean"], pr["torso"] * R
        cadera = (cx - lean * Tt * 0.5, SUELO - g * 0.4 - accion["alto"] * Lp)
        cuello = (cadera[0] + lean * Tt, cadera[1] - Tt * math.sqrt(1 - lean * lean))
        cab = (cuello[0] + lean * 0.4 * R, cuello[1] - pr["cuello"] * R - R * 0.92)
        hombro = (cuello[0], cuello[1] + 0.16 * R)
        lapiz = None if accion.get("herramienta") else lapiz
    if perfil:
        bg, bo, sg, so = ((0.10, 0.85), (0.22, 1.68)), ((-0.12, 0.85), (-0.05, 1.68)), 1, 1
        if camina:
            bg, bo = ((0.45, 0.75), (0.85, 1.35)), ((-0.45, 0.75), (-0.80, 1.35))
        if accion:
            bg, bo = accion["brazos"]
    else:
        bg, bo = BRAZOS[pose].get(pid, BRAZOS[pose]["tin" if s > 0 else "tan"]) if isinstance(BRAZOS[pose], dict) else BRAZOS[pose]
        sg, so = s, -s
    codo_g, mano_g = [(hombro[0] + sg * o[0] * A, hombro[1] + o[1] * A) for o in bg]
    codo_o, mano_o = [(hombro[0] + so * o[0] * A, hombro[1] + o[1] * A) for o in bo]
    ab = pr["abre"] * R * (1.25 if camina else 0.55 if perfil else 1)
    out, cuerpo = [], pr.get("cuerpo", "tinta")
    if dis and dis.get("cuerpo") and "cuerpo" in pr:           # en neón el cuerpo es luz: no lleva color de relleno
        cuerpo = dis["cuerpo"]

    def p(nombre, m, color, clase="cuerpo", grosor=g):
        out.append((nombre, m.np(), color, clase, grosor))

    for i, lado in enumerate((-1, 1)):
        pie = (cx + lado * ab, SUELO - g * 0.4)
        pata = [cadera, pie]
        if accion:
            pata = [cadera] + [(cadera[0] + x * Lp, cadera[1] + y * Lp) for x, y in accion["piernas"][i]]
            pie = pata[-1]
        punta = 1 if perfil else lado
        p("pierna", Mascara().linea(pata, g), cuerpo)
        p("zapato", Mascara().elipse(pie[0] + punta * g * 0.5, pie[1] - g * 0.05, g * 1.15, g * 0.6), cuerpo)
    p("torso", Mascara().linea([cadera, cuello], g * pr.get("torso_g", 1.0)), cuerpo, grosor=g * pr.get("torso_g", 1.0))
    p("brazo", Mascara().linea([hombro, codo_o, mano_o], g), cuerpo)
    p("mano", Mascara().elipse(*mano_o, g * 0.78), cuerpo)
    if dis:
        dis["dibuja"](p, dis, dict(cab=cab, R=R, cuello=cuello, cadera=cadera, perfil=perfil, espalda=espalda, g=g,
                                   atras=lambda n, m, c, clase="accesorio", grosor=g: out.insert(0, (n, m.np(), c, clase, grosor))))
    elif pid == "tan":
        nx = cuello[0]
        x0, y0 = (nx - 0.62 * R if perfil else nx - 0.23 * R if espalda else nx + 0.18 * R), cuello[1] - 0.02 * R
        punta_b = Mascara().poligono([(x0, y0), (x0 + 0.46 * R, y0 + 0.04 * R), (x0 + 0.60 * R, y0 + 1.05 * R),
                                      (x0 + 0.20 * R, y0 + 1.12 * R)])
        if not espalda:
            p("punta de bufanda", punta_b, "mostaza_osc", "accesorio", 0.3 * R)
        p("rodete", Mascara().elipse(cab[0] - (0.45 * R if perfil else 0), cab[1] - (1.12 if perfil else 1.22) * R, 0.44 * R),
          "verde_osc", "cabeza", 0.44 * R)
        p("cabeza", Mascara().elipse(*cab, R), "verde", "cabeza", R)
        p("bufanda", Mascara().elipse(nx, cuello[1] - 0.04 * R, 0.66 * R, 0.23 * R), "mostaza", "accesorio", 0.24 * R)
        if espalda:
            p("punta de bufanda", punta_b, "mostaza_osc", "accesorio", 0.3 * R)
    else:
        p("cabeza", Mascara().elipse(*cab, R), "naranja", "cabeza", R)
        p("gorra", Mascara().gajo(cab[0], cab[1] - 0.02 * R, 1.05 * R, 196, 344), "marron", "accesorio", 0.5 * R)
        if perfil:
            p("visera", Mascara().elipse(cab[0] + 0.70 * R, cab[1] - 0.31 * R, 0.78 * R, 0.13 * R), "marron_claro", "accesorio", 0.13 * R)
        elif not espalda:
            p("visera", Mascara().elipse(cab[0] + 0.10 * R, cab[1] - 0.31 * R, 1.16 * R, 0.13 * R), "marron_claro", "accesorio", 0.13 * R)
        p("botón", Mascara().elipse(cab[0], cab[1] - 1.07 * R, 0.09 * R), "marron", "accesorio", 0.09 * R)
    if lapiz == "mano":
        ang = math.radians({"gesto": -38, "firme": -72, "senala": -5, "piensa": -85, "camina": -50}.get(pose, -62))
        fin = (mano_g[0] + sg * math.cos(ang) * 1.05 * R, mano_g[1] + math.sin(ang) * 1.05 * R)
        ini = (mano_g[0] - sg * math.cos(ang) * 0.25 * R, mano_g[1] - math.sin(ang) * 0.25 * R)
        p("lápiz", Mascara().linea([ini, fin], max(g * 0.55, 0.11 * R)), (dis or {}).get("objeto", "amarillo"), "accesorio", 0.1 * R)
        p("goma", Mascara().elipse(*(fin if dis and not dis.get("lapiz") else ini), max(g * 0.30, 0.065 * R) * (1.9 if dis and not dis.get("lapiz") else 1)),
          (dis or {}).get("objeto_punta", "tomate"), "accesorio", 0.06 * R)
    if accion and accion.get("herramienta"):                   # herramienta larga a dos manos (la pata de un compás)
        ux, uy = mano_g[0] - mano_o[0], mano_g[1] - mano_o[1]
        n = math.hypot(ux, uy) or 1
        ux, uy = ux / n, uy / n
        p("herramienta", Mascara().linea([(mano_o[0] - ux * 0.5 * R, mano_o[1] - uy * 0.5 * R),
                                          (mano_g[0] + ux * 2.4 * R, mano_g[1] + uy * 2.4 * R)], max(g * 0.5, 0.09 * R)),
          "#7D7F86", "accesorio", 0.09 * R)
    p("brazo", Mascara().linea([hombro, codo_g, mano_g], g), cuerpo)
    p("mano", Mascara().elipse(*mano_g, g * 0.78), cuerpo)
    if lapiz == "vuelo":                                       # la firma: el lápiz bumerán recién lanzado
        sin_retorno = pose == "lanza_sin"                       # variante del cierre: el lápiz se va recto y no vuelve
        c = (mano_g[0] + sg * (0.45 if sin_retorno else 0.2) * R, mano_g[1] - (1.75 if sin_retorno else 1.5) * R)
        ang = math.radians(-62 if sin_retorno else -25)
        dx, dy = sg * math.cos(ang) * 0.65 * R, math.sin(ang) * 0.65 * R
        est = Mascara()
        for r in (1.0, 1.28):
            if sin_retorno:                                     # rayas rectas de velocidad, sin curva de regreso
                k = (r - 1.14) * 1.6
                est.linea([(c[0] - dx * 1.25 - dy * k, c[1] - dy * 1.25 + dx * k), (c[0] - dx * 1.85 - dy * k, c[1] - dy * 1.85 + dx * k)],
                          max(0.035 * R, 3))
            else:
                est.linea(arco_pts(c[0], c[1], r * R, r * R, 62, 118, 8), max(0.035 * R, 3))
        p("estela", est, "tinta", "estela", 0.04 * R)
        p("lápiz", Mascara().linea([(c[0] - dx, c[1] - dy), (c[0] + dx, c[1] + dy)], max(g * 0.55, 0.11 * R)), "amarillo",
          "accesorio", 0.1 * R)
        p("goma", Mascara().elipse(c[0] - dx, c[1] - dy, max(g * 0.30, 0.065 * R)), "tomate", "accesorio", 0.06 * R)
    if espalda:
        return [(n, np.fliplr(m), col, cl, gr) for n, m, col, cl, gr in out]
    capas = {"tinta": Mascara(), "blanco": Mascara(), "rubor": Mascara()}
    for pm in cara_prims(pid, expresion or PROPIA.get(pid, "feliz"), vista):
        if pm[0] == "d":
            capas[pm[5]].elipse(cab[0] + pm[1] * R, cab[1] + pm[2] * R, pm[3] * R, pm[4] * R)
        else:
            capas[pm[3]].linea([(cab[0] + x * R, cab[1] + y * R) for x, y in pm[1]], max(pm[2] * R, 3))
    t = max(0.055 * R, 3)
    out.append(("rubor", capas["rubor"].np(), "rubor", "rubor", t))
    out.append(("cara", capas["tinta"].np(), "tinta", "cara", t))
    out.append(("brillos", capas["blanco"].np(), "blanco", "brillo", t))
    return out


DUDA_ESC = 0.78                                                  # el rival se dibuja al 78 % para que quepa en la celda
POSES_DUDA = {   # inclinación del torso; brazos (codo, mano) en largos de brazo; piernas (rodilla, pie) en largos de pierna
    "parado": (0.06, [((-0.30, 0.80), (-0.42, 1.60)), ((0.30, 0.80), (0.42, 1.60))],
               [((-0.14, 0.5), (-0.28, 1.0)), ((0.14, 0.5), (0.28, 1.0))], 1.0),
    "guardia": (0.14, [((-0.10, 0.70), (0.50, 0.15)), ((0.55, 0.50), (1.00, -0.20))],
                [((-0.30, 0.45), (-0.55, 0.92)), ((0.35, 0.42), (0.45, 0.92))], 0.92),
    "golpe": (0.30, [((-0.55, 0.45), (-0.35, -0.10)), ((0.90, -0.02), (1.80, -0.06))],
              [((-0.40, 0.42), (-0.75, 0.85)), ((0.45, 0.35), (0.50, 0.85))], 0.85),
    "patada": (-0.28, [((-0.60, 0.35), (-1.05, -0.25)), ((0.40, 0.65), (0.85, 0.30))],
               [((-0.05, 0.5), (-0.10, 1.0)), ((0.55, -0.10), (1.15, -0.30))], 1.0),
    "recibe": (-0.38, [((-0.55, -0.25), (-1.10, -0.85)), ((0.60, -0.05), (1.15, -0.55))],
               [((-0.30, 0.45), (-0.55, 0.95)), ((0.20, 0.50), (0.30, 0.95))], 0.95),
    # piloto del universo (2026-12-05): el rival estorba (empuja, aguanta) y va por el aire (flota, despedido)
    "empuja": (0.34, [((0.55, 0.20), (1.30, 0.02)), ((0.50, 0.42), (1.25, 0.30))],
               [((-0.40, 0.45), (-0.80, 0.92)), ((0.30, 0.45), (0.22, 0.92))], 0.92),
    "aguanta": (0.16, [((-0.62, 0.42), (0.34, 0.05)), ((0.62, 0.42), (-0.34, 0.05))],
                [((-0.42, 0.40), (-0.62, 0.84)), ((0.42, 0.40), (0.62, 0.84))], 0.84),
    "flota": (0.10, [((-0.55, 0.45), (-1.00, 0.20)), ((0.55, 0.45), (1.00, 0.20))],
              [((-0.12, 0.50), (-0.30, 0.92)), ((0.20, 0.42), (0.05, 0.86))], 1.55),
    "despedido": (-0.62, [((0.50, 0.38), (1.10, 0.58)), ((0.62, 0.02), (1.28, -0.02))],
                  [((0.35, 0.40), (0.80, 0.55)), ((0.50, 0.15), (1.05, 0.10))], 1.75),
}


def madeja(cx, cy, hr, n=420):
    """La cabeza del rival: una sola línea que se enreda en una bola."""
    pts = []
    for k in range(n + 1):
        t = k / n
        a = t * 2 * math.pi * 11
        r = hr * (0.47 + 0.25 * math.sin(t * 2 * math.pi * 7.3 + 0.6) + 0.17 * math.sin(t * 2 * math.pi * 17.9 + 2.0))
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a) * 0.96))
    for k in range(61):                                         # y cierra con una vuelta por fuera
        a = k / 60 * 2 * math.pi
        r = hr * (0.90 + 0.06 * math.sin(5 * a))
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def rizo(cx, cy, hr, giro=0.0):
    """El rizo de pregunta, sin el punto, saliendo de arriba de la madeja (o girado, si está caído)."""
    pts = [(0, -0.92 * hr), (0, -1.20 * hr)] + arco_pts(0, -1.48 * hr, 0.28 * hr, 0.28 * hr, 90, -180, 16)
    c, sn = math.cos(giro), math.sin(giro)
    return [(cx + x * c - y * sn, cy + x * sn + y * c) for x, y in pts]


def partes_duda(pr, vista="frente", pose="parado", dis=None):
    """El rival en un estilo de piezas: cuerpo de palitos con manos y pies, cabeza de madeja con dos huecos y rizo."""
    esc = DUDA_ESC * (1.18 if pose == "crecida" else 1)
    R = pr["R"] * esc
    g, hr, cx, col = max(pr["grosor"] * R * 0.95, 4), 1.25 * R, CW / 2, pr["rival"]
    L, T, A = pr["pierna"] * 1.15 * R, pr["torso"] * 1.2 * R, pr["brazo"] * 1.15 * R
    perfil, espalda = vista == "perfil", vista == "espalda"
    base = pose if (vista == "frente" and pose in POSES_DUDA) else "parado"
    out, giro_rizo = [], 0.0

    def p(nombre, m, clase="cuerpo"):
        out.append((nombre, m.np(), col, clase, g))

    if pose == "caido" and vista == "frente":
        xl = cx - (2 * hr + T + L) / 2 + 0.38 * hr
        cab, cuello = (xl + hr, SUELO - hr), (xl + 1.95 * hr, SUELO - 0.45 * hr)
        cadera, giro_rizo = (cuello[0] + T, SUELO - g), -math.pi / 2
        piernas = [[cadera, (cadera[0] + 0.5 * L, SUELO - g), (cadera[0] + L, SUELO - g * 0.5)],
                   [cadera, (cadera[0] + 0.5 * L, SUELO - 0.45 * L), (cadera[0] + 0.95 * L, SUELO - g * 0.5)]]
        brazos = [[cuello, (cuello[0] + 0.5 * A, SUELO - g), (cuello[0] + 1.2 * A, SUELO - g * 0.6)],
                  [cuello, (cuello[0] + 0.3 * A, cuello[1] - 0.7 * A), (cuello[0] + 0.9 * A, cuello[1] - 0.5 * A)]]
    else:
        lean, bz, pn, cy = POSES_DUDA[base]
        if perfil:
            lean, pn = 0.12, [((-0.07, 0.5), (-0.14, 1.0)), ((0.07, 0.5), (0.14, 1.0))]
            bz = [((-0.10, 0.82), (-0.04, 1.62)), ((0.10, 0.82), (0.24, 1.62))]
        cadera = (cx - lean * T * 0.5, SUELO - g * 0.4 - cy * L)
        cuello = (cadera[0] + lean * T, cadera[1] - T * math.sqrt(1 - lean * lean))
        cab = (cuello[0] + lean * 0.5 * hr, cuello[1] - 0.15 * R - hr * 0.92)
        hombro = (cuello[0], cuello[1] + 0.12 * R)
        piernas = [[cadera] + [(cadera[0] + x * L, cadera[1] + y * L) for x, y in par] for par in pn]
        brazos = [[hombro] + [(hombro[0] + x * A, hombro[1] + y * A) for x, y in par] for par in bz]
    for pts in piernas:
        punta = 1 if (perfil or pts[-1][0] >= cadera[0]) else -1
        p("pierna", Mascara().linea(pts, g))
        p("pie", Mascara().elipse(pts[-1][0] + punta * g * 0.5, pts[-1][1], g * 1.15, g * 0.6))
    p("torso", Mascara().linea([cadera, cuello], g))
    for pts in brazos:
        p("brazo", Mascara().linea(pts, g))
        p("mano", Mascara().elipse(*pts[-1], g * 0.8))
    cabeza = Mascara().linea(madeja(cab[0], cab[1], hr), max(g * 0.42, 0.035 * hr))
    if not espalda:                                             # los dos huecos, sin pupilas
        for hx in ((0.45,) if perfil else (-0.38, 0.38)):
            x, y, rx, ry = cab[0] + hx * hr, cab[1] - 0.05 * hr, (0.15 if perfil else 0.20) * hr, 0.28 * hr
            cabeza.d.ellipse([(x - rx) * 2, (y - ry) * 2, (x + rx) * 2, (y + ry) * 2], fill=0)
    p("madeja", cabeza)
    p("rizo", Mascara().linea(rizo(cab[0], cab[1], hr, giro_rizo), max(g * 0.8, 0.07 * hr)))
    if dis:                                                     # el mismo rival en otro universo: lo que se le pega encima
        dis["dibuja"](lambda n, m, c, clase="accesorio", grosor=g: out.append((n, m.np(), c, clase, grosor)), dis,
                      dict(cab=cab, R=hr, cuello=cuello, cadera=cadera, perfil=perfil, espalda=False, g=g, atras=None, duda=True))
    if base == "recibe" and pose == "recibe":                   # estrella de impacto, sin sangre
        est, c = Mascara(), (cab[0] + 1.25 * hr, cab[1] + 0.2 * hr)
        for k in range(8):
            a = k * math.pi / 4
            est.linea([(c[0] + math.cos(a) * 0.22 * hr, c[1] + math.sin(a) * 0.22 * hr),
                       (c[0] + math.cos(a) * 0.48 * hr, c[1] + math.sin(a) * 0.48 * hr)], max(0.05 * hr, 3))
        out.append(("impacto", est.np(), "tinta", "estela", g))
    if pose == "borrandose":                                    # se borra empezando por la cabeza
        yy, xx = np.mgrid[0:CH, 0:CW]
        w = yy + 10 * np.sin(xx / 11.0)
        E = np.where(w > cab[1] + 1.0 * hr, 1.0, np.where(w > cab[1] - 0.2 * hr, ((xx + yy) % 16 < 8) * 1.0,
                                                          ((xx * 3 + yy) % 40 < 4) * 0.6)).astype(np.float32)
        out = [(n, m * E, c2, cl, gr) for n, m, c2, cl, gr in out]
    if espalda:
        out = [(n, np.fliplr(m), c2, cl, gr) for n, m, c2, cl, gr in out]
    return out


PLANAS = ("cara", "brillo", "rubor", "estela")


def celda_papel(pid, **kw):
    """Papel recortado: cada pieza es un recorte de cartulina, sin línea, con su sombra sobre la de atrás."""
    grano = blur(np.random.default_rng(3).random((CH, CW), dtype=np.float32), 1.3)
    v = np.ones((CH, CW, 3), dtype=np.float32) * rgb("#EADFC6") * (0.95 + 0.10 * grano[..., None])
    for nombre, m, color, clase, _ in partes(pid, PR["papel"], **kw):
        if clase in PLANAS:
            sobre(v, rgb(color), m * (0.75 if clase == "rubor" else 1))
            continue
        sobre(v, rgb("#5A4630"), blur(mover(m, 7, 9), 6) * 0.42)
        sobre(v, rgb(color) * (0.93 + 0.14 * grano[..., None]), m)
        sumar(v, "#FFFFFF", np.clip(m - mover(m, 2, 2), 0, 1) * 0.16)                  # canto del papel
    return v


def _engorda(m, px):
    """Máscara ensanchada `px` píxeles (para contornos y filetes)."""
    k = max(int(round(px)), 1) * 2 + 1
    im = Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(k))
    return blur(np.asarray(im, dtype=np.float32) / 255, 0.7)


def celda_collage(pid, papel="#F4F1E8", borde="#FFFFFF", tinta=None, rival=None, contorno=0, filete=0, **kw):
    """Collage: recorte con borde blanco de tijera y trama de puntos; cuerpo en gris de foto, color solo en lo propio.

    Para el lado B del short 6 (dirección, sección 3b): `papel`, `borde` y `tinta` de esa paleta, `rival` con su color y
    `contorno` de tinta alrededor de su silueta, y `filete` de tinta en la bufanda y el lápiz. Medidas en píxeles de celda.
    """
    v = np.ones((CH, CW, 3), dtype=np.float32) * rgb(papel)
    cy, cx = np.mgrid[0:CH, 0:CW].astype(np.float32)
    v *= 1 - (((cx % 38 == 0) | (cy % 38 == 0)).astype(np.float32) * 0.10)[..., None]
    puntos = blur(((np.sin(cx * 0.55 + cy * 0.55) * np.sin(cx * 0.55 - cy * 0.55)) > 0.25).astype(np.float32), 0.8)
    ps = partes(pid, dict(PR["collage"], rival=rival) if rival else PR["collage"], **kw)
    todo = np.clip(sum(m for _, m, _, cl, _ in ps if cl not in PLANAS), 0, 1)
    gordo = np.clip(blur(todo, 8) * 7, 0, 1)
    sobre(v, rgb(tinta or "#3A352C"), blur(mover(gordo, 10, 12), 7) * 0.32)
    sobre(v, rgb(borde), gordo)
    if contorno:                                                # solo la silueta exterior, no cada hilo de la madeja
        duro = todo > 0.5                                       # se rellena a media resolución: a tamaño real tarda 25 s
        lleno = Image.fromarray((duro[::2, ::2] | duro[1::2, ::2] | duro[::2, 1::2] | duro[1::2, 1::2]).astype(np.uint8) * 255).copy()
        ImageDraw.floodfill(lleno, (0, 0), 128)                 # lo que toca el borde es papel; lo demás, figura
        dentro = np.asarray(lleno.resize((CW, CH), Image.NEAREST)) != 128
        sil = (dentro | duro).astype(np.float32)
        sobre(v, rgb(tinta), np.clip(_engorda(sil, contorno) - blur(sil, 0.7), 0, 1))
    for nombre, m, color, clase, _ in ps:
        if clase == "rubor":
            continue
        if tinta and color == "tinta":
            color = tinta
        if filete and ("bufanda" in nombre or "lapiz" in nombre or "lápiz" in nombre):
            sobre(v, rgb(tinta), _engorda(m, filete))
        if clase in PLANAS:
            sobre(v, rgb(color), m)
        else:
            sobre(v, rgb(color) * (1 - 0.30 * puntos[..., None]), m)
    return v


def celda_neon(pid, **kw):
    """Neón: solo el tubo. Sin relleno; cada pieza es su contorno encendido, del color que la identifica."""
    yy, xx = np.mgrid[0:CH, 0:CW]
    t = np.linspace(0, 1, CH, dtype=np.float32)[:, None, None]
    v = np.broadcast_to(rgb("#0A0718") * (1 - t) + rgb("#160B2A") * t, (CH, CW, 3)).copy()
    ladr = (((yy % 46) < 2) | (((xx + (yy // 46) * 46) % 92) < 2)).astype(np.float32) * (yy < SUELO)
    v += rgb("#3A2A66") * ladr[..., None] * 0.25
    v[SUELO + 6:] = rgb("#0D0920")
    tono = {"tan": {"cuerpo": "#7CFFF0", "cabeza": "#3FE8D8"}, "tin": {"cuerpo": "#FFD08A", "cabeza": "#FF8A2E"},
            "duda": {"cuerpo": "#FF2BD6", "cabeza": "#FF2BD6"}}.get(pid) or DISENOS[pid]["neon"]
    acc = {"mostaza": "#FFD23F", "mostaza_osc": "#FFD23F", "marron": "#FFB060", "marron_claro": "#FFB060",
           "amarillo": "#FFF04A", "tomate": "#FF5A5A"}
    ps = partes(pid, PR["neon"], **kw)
    for nombre, m, color, clase, grosor in ps:
        if clase in ("brillo", "rubor"):
            continue
        tubo = m
        if clase in ("cabeza", "accesorio") and grosor > 12:
            tubo = np.clip(blur(np.clip(m - (blur(m, 4) > 0.93), 0, 1), 1.2) * 1.6, 0, 1)   # solo el contorno
        col = {"cuerpo": tono["cuerpo"], "cabeza": tono["cabeza"], "cara": "#FFFFFF", "estela": "#FFFFFF"}.get(clase)
        if clase == "accesorio":
            col = acc.get(color, color if (pid in DISENOS and color.startswith("#")) else "#DDE6FF")
        sumar(v, col, blur(tubo, 16) * 0.85)
        sumar(v, col, blur(tubo, 5) * 0.8)
        sumar(v, "#FFFFFF", tubo * 0.85)
        sumar(v, col, tubo * 0.5)
    refl = blur(np.clip(sum(m for _, m, _, _, _ in ps), 0, 1), 40)
    sumar(v, tono["cabeza"], mover(refl, 0, 60) * (yy > SUELO) * 0.5)
    return v


def caja_cabeza_piezas(estilo):
    e = esqueleto(PR[estilo])
    m = 1.85 * e["R"]
    return (e["cx"] - m, e["cab"][1] - 0.2 * e["R"] - m, e["cx"] + m, e["cab"][1] - 0.2 * e["R"] + m)


# ---------------------------------------------------------------------- estilos con otra geometría (bloque, isométrico)
class Tabla:
    """Dibujo directo, al doble de tamaño y reducido."""

    def __init__(self, fondo, w=CW, h=CH):
        self.w, self.h = w, h
        self.im = Image.new("RGB", (w * 2, h * 2), fondo)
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

    def cara(self, prims, cx, cy, u):
        for pm in prims:
            if pm[0] == "d":
                self.elipse(cx + pm[1] * u, cy + pm[2] * u, pm[3] * u, pm[4] * u, pm[5])
            else:
                self.linea([(cx + x * u, cy + y * u) for x, y in pm[1]], pm[3], max(pm[2] * u, 4))

    def lapiz(self, p0, p1, T="tinta"):
        self.linea([p0, p1], "amarillo", 22)
        self.linea([p0, p1], T, 4)
        self.elipse(p0[0], p0[1], 13, 13, "tomate", T, 4)

    def np(self):
        return np.asarray(self.im.resize((self.w, self.h), Image.LANCZOS), dtype=np.float32) / 255


def celda_bloque(pid, vista="frente", pose="gesto", expresion=None):
    """Caricatura de bloque: la cabeza y el cuerpo son una sola pieza cuadrada con patas cortas y contorno grueso."""
    if pid == "duda":
        return celda_bloque_duda(vista, pose)
    t = Tabla("#F6EEDB")
    T, g, cx = "tinta", 13, CW / 2
    perfil, espalda = vista == "perfil", vista == "espalda"
    camina = perfil and pose == "camina"
    if espalda or (perfil and not camina):
        pose = "firme"
    m = 130 if perfil else 190
    x0, x1, y1 = cx - m, cx + m, SUELO - 105
    y0 = y1 - 330
    t.linea([(40, SUELO + 4), (CW - 40, SUELO + 4)], "#D9CBA8", 6)
    t.elipse(cx, SUELO + 8, m + 20, 16, "#E4D7B8")
    for lado in (-1, 1):                                                       # patas
        px = cx + lado * (45 if perfil else 95)
        if camina:
            t.linea([(cx + lado * 40, y1 - 10), (cx + lado * 85, SUELO - 14)], T, g)
            px = cx + lado * 85
        else:
            t.linea([(px, y1 - 10), (px, SUELO - 14)], T, g)
        t.elipse(px + (1 if perfil else lado) * 14, SUELO - 12, 30, 15, T)

    def brazo(pts):
        t.linea(pts, T, g)
        t.elipse(pts[-1][0], pts[-1][1], 15, 15, T)

    bajo_i, bajo_d = [(x0 + 8, y0 + 205), (x0 - 45, y0 + 300)], [(x1 - 8, y0 + 205), (x1 + 45, y0 + 300)]
    alto_i = [(x0 + 8, y0 + 200), (x0 - 70, y0 + 150), (x0 - 95, y0 + 40)]
    alto_d = [(x1 - 8, y0 + 200), (x1 + 70, y0 + 150), (x1 + 95, y0 + 40)]
    lap, delante = None, []                                                    # el lápiz: (goma, punta)
    lap_f = ((x1 + 40, y0 + 310), (x1 + 92, y0 + 212))
    if perfil:
        izq = der = None
    elif pose == "firme":
        izq, der = bajo_i, bajo_d
        lap = ((x1 + 40, y0 + 310), (x1 + 92, y0 + 212)) if pid == "tin" else None
    elif pose == "asombro":
        izq, der = alto_i, alto_d
        lap = ((x1 + 88, y0 + 54), (x1 + 150, y0 - 44)) if pid == "tin" else None
    elif pose == "lanza":
        izq, der = alto_i, bajo_d
    elif pose == "mira":
        izq, der = bajo_i, alto_d
    elif pose == "saluda":
        izq, der = alto_i, bajo_d
        lap = lap_f if pid == "tin" else None
    elif pose == "senala":
        izq, der = bajo_i, [(x1 - 8, y0 + 205), (x1 + 80, y0 + 200)]
        lap = ((x1 + 72, y0 + 201), (x1 + 165, y0 + 190)) if pid == "tin" else None
    elif pose == "piensa":
        izq, der = bajo_i, None
        delante = [[(x1 - 8, y0 + 250), (x1 + 45, y0 + 292), (cx + 100, y0 + 262)]]
        lap = ((x0 - 40, y0 + 310), (x0 - 92, y0 + 212)) if pid == "tin" else None
    elif pose == "encoge":
        izq, der = [(x0 + 8, y0 + 205), (x0 - 60, y0 + 240), (x0 - 110, y0 + 190)], [(x1 - 8, y0 + 205), (x1 + 60, y0 + 240), (x1 + 110, y0 + 190)]
        lap = ((x1 + 104, y0 + 200), (x1 + 150, y0 + 110)) if pid == "tin" else None
    elif pose == "celebra":
        izq, der = [(x0 + 8, y0 + 200), (x0 - 80, y0 + 120), (x0 - 120, y0 + 10)], [(x1 - 8, y0 + 200), (x1 + 80, y0 + 120), (x1 + 120, y0 + 10)]
        lap = ((x1 + 112, y0 + 26), (x1 + 160, y0 - 70)) if pid == "tin" else None
    elif pid == "tan":
        izq, der = [(x0 + 8, y0 + 200), (x0 - 70, y0 + 235), (x0 - 105, y0 + 120)], [(x1 - 8, y0 + 210), (x1 + 60, y0 + 290)]
    else:
        izq, der = [(x0 + 8, y0 + 215), (x0 - 80, y0 + 262)], [(x1 - 8, y0 + 210), (x1 + 66, y0 + 232)]
        lap = ((x1 + 50, y0 + 246), (x1 + 150, y0 + 168))
    if espalda and lap:
        lap = tuple((2 * cx - x, y) for x, y in lap)
    if izq:
        brazo(izq)
        if lap:
            t.lapiz(*lap)
        if der:
            brazo(der)
    if pid == "tan":
        t.elipse(cx - (50 if perfil else 0), y0 - 34, 62, 62, "verde_osc", T, g)        # rodete
        t.caja(x0, y0, x1, y1, 46, "verde", T, g)
        px = cx - 150 if perfil else cx - 45 if espalda else cx + 70
        punta = [(px, y1 - 52), (px + 80, y1 - 48), (px + 96, y1 + 66), (px + 26, y1 + 74)]
        if not espalda:
            t.poligono(punta, "mostaza_osc", T, g * 0.8)
        t.caja(x0 - 16, y1 - 70, x1 + 16, y1 - 12, 26, "mostaza", T, g)                 # bufanda
        if espalda:
            t.poligono(punta, "mostaza_osc", T, g * 0.8)
    else:
        t.caja(x0, y0, x1, y1, 46, "naranja", T, g)
        t.caja(x0 - 8, y0 - 46, x1 + 8, y0 + 70, 50, "marron", T, g)                    # gorra
        if perfil:
            t.caja(cx, y0 + 44, x1 + 110, y0 + 82, 18, "marron_claro", T, g)
        elif not espalda:
            t.caja(x0 - 8, y0 + 44, x1 + 86, y0 + 82, 18, "marron_claro", T, g)         # visera
        t.elipse(cx, y0 - 50, 13, 13, "marron", T, 6)
    if not espalda:
        sube = 18 if pid == "tan" else 0
        t.cara(cara_prims(pid, expresion or PROPIA[pid], vista), cx - (28 if perfil and pid == "tin" else 0),
               y0 + (150 if perfil else 146) - sube, 150 if perfil else 200)
    for pts in delante:
        brazo(pts)
    if camina:                                                                  # los dos brazos en vaivén, sobre el bloque
        brazo([(cx - 25, y0 + 222), (cx - 85, y0 + 285)])
        if pid == "tin":
            t.lapiz((cx + 52, y0 + 300), (cx + 120, y0 + 214))
        brazo([(cx + 5, y0 + 222), (cx + 60, y0 + 290)])
    elif perfil:                                                                # el brazo de adelante, sobre el bloque
        if pid == "tin":
            t.lapiz((cx + 10, y0 + 312), (cx + 78, y0 + 226))
        brazo([(cx - 10, y0 + 222), (cx + 15, y0 + 305)])
    if pose == "lanza":                                                         # el lápiz bumerán recién lanzado
        c = (x0 - 70, y0 - 110)
        for r in (95, 122):
            t.linea(arco_pts(c[0], c[1], r, r, 60, 116, 8), T, 6)
        t.lapiz((c[0] + 62, c[1] + 30), (c[0] - 62, c[1] - 30))
    return t.np()


def borra_tabla(t, fondo, y_arriba, y_medio):
    """El rival borrándose desde la cabeza: lo de arriba ya no está y lo del medio queda a rayas."""
    corte = y_arriba + 0.40 * (y_medio - y_arriba)
    t.caja(0, 0, CW, corte, 0, fondo)
    for x in range(-CH, CW + 40, 22):
        t.linea([(x, y_medio), (x + (y_medio - corte), corte)], fondo, 10)
    for k in range(9):                                                          # migas de goma
        t.elipse(120 + k * 62 + (k % 3) * 9, corte - 30 - (k * 37) % 90, 5, 4, "tinta")


def celda_bloque_duda(vista="frente", pose="parado"):
    """El rival en bloque: la madeja es la pieza única, con patas, brazos de palito, manos y pies."""
    fondo, T, cx = "#F6EEDB", "tinta", CW / 2
    t = Tabla(fondo)
    s = 1.18 if pose == "crecida" else 1.0
    base = pose if (vista == "frente" and pose in ("guardia", "golpe", "patada", "recibe", "caido")) else "parado"
    g = 13 * s
    t.linea([(40, SUELO + 4), (CW - 40, SUELO + 4)], "#D9CBA8", 6)

    def P(x, y):                                                                # y hacia arriba desde el suelo
        return (cx + x * s, SUELO - 6 - y * s)

    def palo(pts, pie=False):
        q = [P(*a) for a in pts]
        t.linea(q, T, g)
        if pie:
            d = 1 if pts[-1][0] >= pts[0][0] else -1
            t.elipse(q[-1][0] + d * 14 * s, q[-1][1] + 2, 30 * s, 15 * s, T)
        else:
            t.elipse(q[-1][0], q[-1][1], 15 * s, 15 * s, T)

    C, giro = (0, 300), 0.0
    piernas = [[(-70, 150), (-80, 0)], [(70, 150), (80, 0)]]
    brazos = [[(-165, 300), (-215, 200)], [(165, 300), (215, 200)]]
    if base == "guardia":
        piernas = [[(-70, 150), (-120, 0)], [(70, 150), (120, 0)]]
        brazos = [[(-165, 300), (-215, 330), (-190, 410)], [(165, 310), (230, 330), (250, 420)]]
    elif base == "golpe":
        C = (25, 300)
        piernas = [[(-45, 150), (-130, 0)], [(95, 150), (110, 0)]]
        brazos = [[(-140, 300), (-200, 250)], [(190, 320), (345, 325)]]
    elif base == "patada":
        C = (-30, 300)
        piernas = [[(-80, 150), (-70, 0)], [(60, 170), (190, 200), (300, 250)]]
        brazos = [[(-195, 320), (-270, 380)], [(135, 300), (200, 240)]]
    elif base == "recibe":
        C = (-30, 300)
        piernas = [[(-100, 150), (-150, 0)], [(40, 150), (20, 0)]]
        brazos = [[(-190, 340), (-280, 430)], [(130, 340), (215, 425)]]
    elif base == "caido":
        C, giro = (-70, 170), -1.25
        piernas = [[(70, 110), (230, 12)], [(90, 180), (190, 230), (270, 150)]]
        brazos = [[(-230, 110), (-300, 20)], [(60, 290), (130, 350)]]
    for pts in piernas:
        palo(pts, pie=True)
    for pts in brazos:
        palo(pts)
    c = P(*C)
    t.linea(madeja(c[0], c[1], 170 * s), T, 10 * s)
    if vista != "espalda":
        for hx in ((0.45,) if vista == "perfil" else (-0.38, 0.38)):
            t.elipse(c[0] + hx * 170 * s, c[1] - 8 * s, (26 if vista == "perfil" else 34) * s, 48 * s, fondo)
    t.linea(rizo(c[0], c[1], 170 * s, giro), T, 12 * s)
    if base == "recibe":
        e = P(205, 330)
        for k in range(8):
            a = k * math.pi / 4
            t.linea([(e[0] + math.cos(a) * 30, e[1] + math.sin(a) * 30), (e[0] + math.cos(a) * 62, e[1] + math.sin(a) * 62)], T, 7)
    if pose == "borrandose":
        borra_tabla(t, fondo, c[1] - 1.8 * 170, c[1] + 120)
    a = t.np()
    return a[:, ::-1].copy() if vista == "espalda" else a


ISO_U, ISO_O, ISO_C = 105, (CW / 2, 700), (0.47, 0.55)


def iso_p(a, b, c):
    return (ISO_O[0] + (a - b) * 0.866 * ISO_U, ISO_O[1] + (a + b) * 0.5 * ISO_U - c * ISO_U)


def modelo_iso(pid, pose):
    """Las cajas del personaje mirando hacia +x: [x, y, z, ancho x, ancho y, alto, color, marca]."""
    B, cu = [], "#4A3A30"

    def b(*a, marca=""):
        B.append(list(a) + [marca])

    b(0.30, 0.18, 0.0, 0.34, 0.30, 1.15, cu)                                   # piernas
    b(0.30, 0.62, 0.0, 0.34, 0.30, 1.15, cu)
    b(0.22, 0.14, 1.15, 0.50, 0.82, 1.25, cu)                                  # torso

    def bajo(y):
        b(0.30, y, 1.25, 0.34, 0.26, 1.10, cu)

    def alto(adelante):                                                        # brazo abierto con el antebrazo arriba
        if adelante:
            b(0.30, 0.96, 2.00, 0.28, 0.85, 0.28, cu)
            b(0.30, 1.56, 2.28, 0.28, 0.25, 0.85, cu)
        else:
            b(0.30, -0.71, 2.00, 0.28, 0.85, 0.28, cu)
            b(0.30, -0.71, 2.28, 0.28, 0.25, 0.85, cu)

    if pose in ("firme", "mira"):
        bajo(-0.12), bajo(0.96)
        if pid == "tin" and pose == "firme":
            b(0.64, 1.00, 0.93, 0.16, 0.16, 0.12, "tomate")
            b(0.64, 1.00, 1.05, 0.16, 0.16, 1.10, "amarillo")
    elif pose == "asombro":
        alto(False), alto(True)
        if pid == "tin":
            b(0.36, 1.60, 3.13, 0.16, 0.16, 1.00, "amarillo")
    elif pose == "lanza":
        bajo(-0.12), alto(True)
        b(-0.22, 1.60, 3.80, 0.12, 0.16, 0.16, "tomate")                       # el lápiz bumerán, en el aire
        b(-0.10, 1.60, 3.80, 1.15, 0.16, 0.16, "amarillo")
    elif pose in ("saluda", "celebra"):
        alto(True), (alto(False) if pose == "celebra" else bajo(-0.12))
        if pid == "tin":
            b(0.36, 1.60, 3.13, 0.16, 0.16, 1.00, "amarillo")
    elif pose == "senala":
        bajo(-0.12)
        b(0.30, 0.96, 2.00, 1.15, 0.26, 0.28, cu)                              # brazo hacia adelante
        if pid == "tin":
            b(1.45, 1.01, 2.06, 0.60, 0.16, 0.16, "amarillo")
    elif pose == "piensa":
        bajo(-0.12)
        b(0.30, 1.05, 1.60, 0.72, 0.26, 0.28, cu)                              # antebrazo al frente, mano arriba
        b(0.80, 1.05, 1.88, 0.22, 0.26, 0.50, cu)
    elif pose == "encoge":
        b(0.30, 0.96, 2.00, 0.28, 0.85, 0.28, cu)
        b(0.30, -0.71, 2.00, 0.28, 0.85, 0.28, cu)
        if pid == "tin":
            b(0.36, 1.60, 2.28, 0.16, 0.16, 1.00, "amarillo")
    elif pose == "camina":
        B[0][0], B[1][0] = 0.02, 0.58                                          # una pierna atrás y otra adelante
        b(0.52, 0.96, 1.25, 0.34, 0.26, 1.10, cu)
        b(0.08, -0.12, 1.25, 0.34, 0.26, 1.10, cu)
        if pid == "tin":
            b(0.86, 1.00, 0.93, 0.16, 0.16, 0.12, "tomate")
            b(0.86, 1.00, 1.05, 0.16, 0.16, 1.10, "amarillo")
    elif pid == "tan":
        bajo(-0.12), alto(True)
    else:
        bajo(-0.12)
        b(0.30, 0.96, 1.95, 0.28, 0.95, 0.28, cu)                              # brazo extendido hacia el lado
        b(0.36, 1.74, 1.83, 0.16, 0.16, 0.12, "tomate")
        b(0.36, 1.74, 2.23, 0.16, 0.16, 1.05, "amarillo")                      # lápiz en alto
    if pid == "tan":
        b(0.74, 0.72, 1.20, 0.10, 0.32, 1.15, "mostaza_osc")                   # punta de la bufanda
        b(-0.36, -0.44, 2.40, 1.66, 1.98, 0.24, "mostaza")                     # bufanda
        b(-0.26, -0.34, 2.64, 1.46, 1.78, 1.46, "verde", marca="cabeza")
        b(0.16, 0.20, 4.10, 0.62, 0.70, 0.52, "verde_osc")                     # rodete
    else:
        b(-0.26, -0.34, 2.40, 1.46, 1.78, 1.46, "naranja", marca="cabeza")
        b(-0.30, -0.38, 3.86, 1.54, 1.86, 0.44, "marron")                      # gorra
        b(1.24, -0.38, 3.86, 0.50, 1.86, 0.10, "marron_claro")                 # visera
        b(0.36, 0.40, 4.30, 0.22, 0.26, 0.12, "marron")                        # botón
    if pose == "celebra":                                                       # salta
        for bx in B:
            bx[2] += 0.35
    return B


def modelo_iso_duda(pose):
    """El rival en cajas: cuerpo oscuro, cabeza cúbica de madeja con dos huecos y el rizo armado con tres cajas."""
    B, cu = [], "#3A302A"

    def b(*a, marca=""):
        B.append(list(a) + [marca])

    hx = 0.0
    if pose == "caido":                                                         # tendido a lo largo de y
        b(0.10, 1.25, 0.0, 0.30, 1.45, 0.34, cu), b(0.55, 1.25, 0.0, 0.30, 1.45, 0.34, cu)
        b(0.05, -0.30, 0.0, 0.82, 1.55, 0.50, cu)
        b(-0.48, -2.20, 0.0, 1.90, 1.90, 1.90, cu, marca="cabeza")
        b(0.37, -1.35, 1.90, 0.20, 0.20, 0.55, cu), b(0.37, -1.35, 2.45, 0.20, 0.75, 0.20, cu), b(0.37, -0.80, 2.05, 0.20, 0.20, 0.40, cu)
        return B
    b(0.30, 0.18, 0.0, 0.34, 0.30, 1.45, cu)
    if pose == "patada":
        b(0.30, 0.62, 0.95, 0.34, 0.30, 0.50, cu)
        b(0.64, 0.62, 0.95, 1.20, 0.30, 0.34, cu)                              # la pierna que patea
    else:
        b(0.30, 0.62, 0.0, 0.34, 0.30, 1.45, cu)
    b(0.22, 0.14, 1.45, 0.50, 0.82, 1.55, cu)                                  # torso
    if pose == "guardia":
        for y in (-0.12, 0.96):
            b(0.30, y, 2.30, 0.75, 0.26, 0.28, cu)
            b(0.85, y, 2.58, 0.20, 0.26, 0.40, cu)
    elif pose == "golpe":
        b(0.30, -0.12, 1.75, 0.34, 0.26, 1.15, cu)
        b(0.30, 0.96, 2.40, 1.60, 0.26, 0.28, cu)
    elif pose == "recibe":
        hx = -0.30
        b(0.30, 0.96, 2.40, 0.28, 0.95, 0.28, cu), b(0.30, -0.81, 2.40, 0.28, 0.95, 0.28, cu)
    else:
        b(0.30, -0.12, 1.75, 0.34, 0.26, 1.15, cu), b(0.30, 0.96, 1.75, 0.34, 0.26, 1.15, cu)
    b(-0.48 + hx, -0.40, 3.00, 1.90, 1.90, 1.90, cu, marca="cabeza")
    b(0.37 + hx, 0.45, 4.90, 0.20, 0.20, 0.55, cu)                             # el rizo
    b(0.37 + hx, 0.45, 5.45, 0.20, 0.75, 0.20, cu)
    b(0.37 + hx, 1.00, 5.05, 0.20, 0.20, 0.40, cu)
    return B


def orden_iso(B):
    """De atrás hacia adelante: una caja va antes que otra si queda debajo, detrás en x o detrás en y."""
    def antes(a, b):
        e = 1e-6
        if a[2] + a[5] <= b[2] + e:
            return True
        if b[2] + b[5] <= a[2] + e:
            return False
        if a[0] + a[3] <= b[0] + e:
            return True
        if b[0] + b[3] <= a[0] + e:
            return False
        return a[1] + a[4] <= b[1] + e

    def marco(c):                                                               # su rectángulo en pantalla
        ps = [iso_p(c[0] + i * c[3], c[1] + j * c[4], c[2] + k * c[5]) for i in (0, 1) for j in (0, 1) for k in (0, 1)]
        return min(q[0] for q in ps), min(q[1] for q in ps), max(q[0] for q in ps), max(q[1] for q in ps)

    def se_pisan(a, b):
        ma, mb = marco(a), marco(b)
        return ma[0] < mb[2] and mb[0] < ma[2] and ma[1] < mb[3] and mb[1] < ma[3]

    resto, out = list(B), []
    while resto:
        i = next((i for i, a in enumerate(resto)
                  if not any(se_pisan(o, a) and antes(o, a) for j, o in enumerate(resto) if j != i)), 0)
        out.append(resto.pop(i))
    return out


def celda_isometrico(pid, vista="frente", pose="gesto", expresion=None):
    """Isométrico: armados con cajas vistas desde arriba, en tres tonos por cara y sin línea."""
    global ISO_U
    t = Tabla("#EFE7D2")
    giro = {"frente": 0, "perfil": 1, "espalda": 2}[vista]
    if giro and pose != "camina":
        pose = "firme"
    pide = pose
    if pid == "duda":
        pose = pide if (giro == 0 and pide in ("guardia", "golpe", "patada", "recibe", "caido")) else "parado"
    u_antes = ISO_U
    ISO_U = ISO_U * (1.12 if pide == "crecida" else 0.86) if pid == "duda" else ISO_U

    def tono(col, f):
        return tuple(int(min(255, v * 255 * f)) for v in rgb(col))

    cxm, cym = ISO_C
    t.poligono([iso_p(cxm - 1.4, cym - 1.4, 0), iso_p(cxm + 1.4, cym - 1.4, 0), iso_p(cxm + 1.4, cym + 1.4, 0),
                iso_p(cxm - 1.4, cym + 1.4, 0)], "#E2D6B8")                                           # su losa
    t.poligono([iso_p(cxm - 0.5, cym - 0.3, 0), iso_p(cxm + 1.0, cym - 0.3, 0), iso_p(cxm + 1.0, cym + 1.1, 0),
                iso_p(cxm - 0.5, cym + 1.1, 0)], "#CDBF9C")                                           # sombra
    B = modelo_iso_duda(pose) if pid == "duda" else modelo_iso(pid, pose)
    for bx in B:
        x, y, dx, dy = bx[0], bx[1], bx[3], bx[4]
        if giro == 1:
            bx[0], bx[1], bx[3], bx[4] = cxm - (y + dy - cym), cym + (x - cxm), dy, dx
        elif giro == 2:
            bx[0], bx[1] = 2 * cxm - x - dx, 2 * cym - y - dy
    for x, y, z, dx, dy, dz, col, marca in orden_iso(B):
        P = iso_p
        t.poligono([P(x, y, z + dz), P(x + dx, y, z + dz), P(x + dx, y + dy, z + dz), P(x, y + dy, z + dz)], tono(col, 1.16))
        t.poligono([P(x + dx, y, z), P(x + dx, y + dy, z), P(x + dx, y + dy, z + dz), P(x + dx, y, z + dz)], tono(col, 1.0))
        t.poligono([P(x, y + dy, z), P(x + dx, y + dy, z), P(x + dx, y + dy, z + dz), P(x, y + dy, z + dz)], tono(col, 0.74))
        if marca == "cabeza" and pid == "duda":                                 # la madeja sobre las tres caras que se ven
            xc, yc, zc, hebra = x + dx / 2, y + dy / 2, z + dz / 2, madeja(0, 0, 0.90, 260)
            lados = (lambda p, q: P(x + dx, yc - p * dy / 2, zc - q * dz / 2), lambda p, q: P(xc + p * dx / 2, y + dy, zc - q * dz / 2),
                     lambda p, q: P(xc + p * dx / 2, yc + q * dy / 2, z + dz))
            for f in lados:
                t.linea([f(p, q) for p, q in hebra], "#7A6A5E", 4)
            if giro < 2:
                f = lados[giro]
                for hx in (-0.38, 0.38):
                    t.poligono([f(hx + 0.20 * math.cos(k / 9 * math.pi), -0.05 + 0.30 * math.sin(k / 9 * math.pi)) for k in range(18)], "#EFE7D2")
            continue
        if marca == "cabeza" and giro < 2:                                      # la cara, sobre la cara de la caja que se ve
            def fa(u, v):
                a, bb = 0.5 + 0.52 * u, 0.55 - 0.62 * v
                return P(x + dx, y + dy - a * dy, z + bb * dz) if giro == 0 else P(x + a * dx, y + dy, z + bb * dz)
            for pm in cara_prims(pid, expresion or PROPIA[pid]):
                if pm[5 if pm[0] == "d" else 3] == "rubor":
                    continue
                if pm[0] == "d":
                    t.poligono([fa(pm[1] + pm[3] * math.cos(k / 9 * math.pi), pm[2] + pm[4] * math.sin(k / 9 * math.pi))
                                for k in range(18)], pm[5])
                else:
                    t.linea([fa(u, v) for u, v in pm[1]], pm[3], max(pm[2] * 95, 4))
    if pid == "duda" and pide == "borrandose":
        borra_tabla(t, "#EFE7D2", iso_p(cxm, cym, 6.0)[1], iso_p(cxm, cym, 2.6)[1])
    ISO_U = u_antes
    return t.np()


def caja_cabeza_iso():
    x, y = iso_p(ISO_C[0], ISO_C[1], 3.2)
    return (x - 270, y - 270, x + 270, y + 270)


# ---------------------------------------------------------------------------------------------------- las hojas
ESTILOS = {
    "papel": dict(nombre="papel recortado", celda=celda_papel, fondo="#EADFC6", texto=C["tinta"], marco="#CDBE9C",
                  cabeza=lambda: caja_cabeza_piezas("papel"),
                  nota="Recortes de cartulina sin línea, por capas, cada una con su sombra. Cuerpo ancho y corto."),
    "collage": dict(nombre="collage", celda=celda_collage, fondo="#F4F1E8", texto=C["tinta"], marco="#D6D0BE",
                    cabeza=lambda: caja_cabeza_piezas("collage"),
                    nota="Recortes con borde blanco de tijera y trama de puntos sobre papel cuadriculado. Cabeza muy grande, cuerpo fino."),
    "neon": dict(nombre="neón", celda=celda_neon, fondo="#0A0718", texto="#F3E9D2", marco="#3A2A66",
                 cabeza=lambda: caja_cabeza_piezas("neon"),
                 nota="Solo el tubo encendido, sin relleno. Figura alta y muy delgada; cada rasgo en su color."),
    "bloque": dict(nombre="caricatura de bloque", celda=celda_bloque, fondo="#F6EEDB", texto=C["tinta"], marco="#D9CBA8",
                   cabeza=lambda: (CW / 2 - 290, SUELO - 105 - 330 + 120 - 290, CW / 2 + 290, SUELO - 105 - 330 + 120 + 290),
                   nota="Cabeza y cuerpo en una sola pieza cuadrada, patas cortas y contorno grueso."),
    "isometrico": dict(nombre="isométrico", celda=celda_isometrico, fondo="#EFE7D2", texto=C["tinta"], marco="#D2C6A4",
                       cabeza=caja_cabeza_iso,
                       nota="Armados con cajas vistas desde arriba, tres tonos por cara y sin línea. Cabeza cúbica."),
}
NOMBRE = {"tan": "Tan", "tin": "Tin"}


def _img(a):
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))


def duo(estilo):
    """Los dos juntos, cada uno con su gesto."""
    E = ESTILOS[estilo]
    im = Image.new("RGB", (W, H), E["fondo"])
    d = ImageDraw.Draw(im)
    for pid, x in (("tan", 270), ("tin", 980)):
        im.paste(_img(E["celda"](pid)).resize((669, 880), Image.LANCZOS), (x, 170))
        d.rectangle([x, 170, x + 669, 170 + 880], outline=E["marco"], width=3)
    d.text((70, 36), f"Tin & Tan · {E['nombre']}", font=palitos.fuente(54), fill=E["texto"])
    d.text((72, 106), E["nota"], font=palitos.fuente(24), fill=E["texto"])
    return im


def hoja(estilo, pid):
    """Hoja completa de un personaje en un estilo: vuelta, poses, expresiones y el lápiz bumerán."""
    E = ESTILOS[estilo]
    im = Image.new("RGB", (W, H), E["fondo"])
    d = ImageDraw.Draw(im)
    d.text((40, 22), f"{NOMBRE.get(pid, pid)} · {E['nombre']}", font=palitos.fuente(46), fill=E["texto"])
    d.text((42, 82), E["nota"] + "  Hoja del 2026-12-05; el diseño oficial sigue siendo palitos.py.", font=palitos.fuente(20),
           fill=E["texto"])
    lados = ("frente", "tres cuartos al otro lado", "espalda") if estilo == "isometrico" else ("frente", "perfil", "espalda")
    fila1 = [(lados[0], dict(vista="frente", pose="firme")), (lados[1], dict(vista="perfil")), (lados[2], dict(vista="espalda")),
             ("pregunta" if pid == "tan" else "explica", dict(pose="gesto")), ("asombro", dict(pose="asombro", expresion="sorpresa"))]
    x = 40
    for rotulo, kw in fila1:                                                    # celdas de 350 × 460
        im.paste(_img(E["celda"](pid, **kw)).resize((350, 460), Image.LANCZOS), (x, 124))
        d.rectangle([x, 124, x + 350, 124 + 460], outline=E["marco"], width=3)
        d.text((x + 4, 590), rotulo, font=palitos.fuente(22), fill=E["texto"])
        x += 350 + 22
    x, caja = 40, tuple(int(v) for v in E["cabeza"]())
    for exp in EXPRESIONES:                                                     # cabezas de 372 × 372
        im.paste(_img(E["celda"](pid, pose="firme", expresion=exp)).crop(caja).resize((372, 372), Image.LANCZOS), (x, 640))
        d.rectangle([x, 640, x + 372, 640 + 372], outline=E["marco"], width=3)
        d.text((x + 4, 1018), exp, font=palitos.fuente(22), fill=E["texto"])
        x += 372 + 22
    rotulo, kw = (("lanza el lápiz bumerán", dict(pose="lanza", expresion="feliz")) if pid == "tan"
                  else ("sin lápiz: mira el vuelo", dict(pose="mira", expresion="sorpresa")))
    im.paste(_img(E["celda"](pid, **kw)).resize((283, 372), Image.LANCZOS), (x, 640))
    d.rectangle([x, 640, x + 283, 640 + 372], outline=E["marco"], width=3)
    d.text((x + 4, 1018), rotulo, font=palitos.fuente(22), fill=E["texto"])
    return im


def _fila(im, d, E, y, w, h, celdas, sep=22):
    x = 40
    for rotulo, pid, kw in celdas:
        im.paste(_img(E["celda"](pid, **kw)).resize((w, h), Image.LANCZOS), (x, y))
        d.rectangle([x, y, x + w, y + h], outline=E["marco"], width=3)
        d.text((x + 4, y + h + 6), rotulo, font=palitos.fuente(22), fill=E["texto"])
        x += w + sep


def hoja_poses(estilo, pid):
    """Las seis poses que completan el juego de `palitos.py`: saluda, señala, piensa, encoge, celebra y camina."""
    E = ESTILOS[estilo]
    im = Image.new("RGB", (W, 590), E["fondo"])
    d = ImageDraw.Draw(im)
    d.text((40, 22), f"{NOMBRE.get(pid, pid)} · {E['nombre']} · poses", font=palitos.fuente(46), fill=E["texto"])
    d.text((42, 82), "Las seis poses que faltaban. Hoja del 2026-12-05; el diseño oficial sigue siendo palitos.py.",
           font=palitos.fuente(20), fill=E["texto"])
    _fila(im, d, E, 124, 296, 390, [
        ("saluda", pid, dict(pose="saluda", expresion="feliz")), ("señala", pid, dict(pose="senala", expresion="feliz")),
        ("piensa", pid, dict(pose="piensa", expresion="duda")), ("encoge", pid, dict(pose="encoge", expresion="duda")),
        ("celebra", pid, dict(pose="celebra", expresion="feliz")),
        ("camina", pid, dict(vista="perfil", pose="camina", expresion="feliz"))], sep=14)
    return im


def hoja_accion(estilo, pid):
    """Poses de acción (pedido del Generador para el short 6): solo en los estilos que conservan cuerpo de palitos."""
    E = ESTILOS[estilo]
    im = Image.new("RGB", (W, 1180), E["fondo"])
    d = ImageDraw.Draw(im)
    d.text((40, 22), f"{NOMBRE.get(pid, pid)} · {E['nombre']} · acción", font=palitos.fuente(46), fill=E["texto"])
    d.text((42, 82), "Poses de acción de perfil, mirando a la derecha (se espejan para el otro lado). Hoja del 2026-12-05.",
           font=palitos.fuente(20), fill=E["texto"])
    pf = dict(vista="perfil")
    _fila(im, d, E, 124, 350, 460, [("camina", pid, dict(pf, pose="camina", expresion="feliz")), ("corre", pid, dict(pf, pose="corre")),
                                    ("salta", pid, dict(pf, pose="salta", expresion="sorpresa")),
                                    ("aterriza", pid, dict(pf, pose="aterriza", expresion="sorpresa")),
                                    ("empuja", pid, dict(pf, pose="empuja", expresion="duda"))])
    ultima = (("lanza el lápiz, sin retorno", pid, dict(pose="lanza_sin", expresion="feliz")) if pid == "tan"
              else ("asiente (firme)", pid, dict(pose="firme", expresion="feliz")))
    _fila(im, d, E, 640, 350, 460, [("golpea con herramienta larga", pid, dict(pf, pose="golpea", expresion="duda")),
                                    ("patada", pid, dict(pf, pose="patada", expresion="duda")),
                                    ("señala", pid, dict(pose="senala", expresion="feliz")),
                                    ("mira hacia arriba", pid, dict(pose="mira", expresion="arriba")), ultima])
    return im


def hoja_duda(estilo):
    """El rival en un estilo: vuelta, las poses de pelea de su ficha y sus dos estados."""
    E = ESTILOS[estilo]
    im = Image.new("RGB", (W, H), E["fondo"])
    d = ImageDraw.Draw(im)
    d.text((40, 22), f"El rival · {E['nombre']}", font=palitos.fuente(46), fill=E["texto"])
    d.text((42, 82), "Cuerpo con manos y pies, cabeza de madeja con dos huecos y rizo de pregunta sin punto. Sin nombre en pantalla. "
           "No está a escala: en escena mide ≈ 1,25 veces a Tin y Tan.", font=palitos.fuente(20), fill=E["texto"])
    otro = "tres cuartos al otro lado" if estilo == "isometrico" else "perfil"
    _fila(im, d, E, 124, 350, 460, [("frente", "duda", dict(pose="parado")), (otro, "duda", dict(vista="perfil", pose="parado")),
                                    ("espalda", "duda", dict(vista="espalda", pose="parado")), ("guardia", "duda", dict(pose="guardia")),
                                    ("golpe", "duda", dict(pose="golpe"))])
    _fila(im, d, E, 640, 283, 372, [("patada", "duda", dict(pose="patada")), ("recibe", "duda", dict(pose="recibe")),
                                    ("caído", "duda", dict(pose="caido")), ("crecida", "duda", dict(pose="crecida")),
                                    ("borrándose", "duda", dict(pose="borrandose"))])
    return im


def _alto_figura(im, fondo):
    """Alto en píxeles de lo dibujado en una celda (lo que no es fondo)."""
    a = np.abs(np.asarray(im.convert("RGB"), dtype=np.int16) - np.array(Image.new("RGB", (1, 1), fondo).getpixel((0, 0)), dtype=np.int16)).sum(axis=2)
    ys, xs = np.where(a.max(axis=1) > 40)[0], np.where(a.max(axis=0) > 40)[0]
    return (ys[0], ys[-1], xs[0], xs[-1]) if len(ys) else (0, im.height - 1, 0, im.width - 1)


def hoja_vuelo(negro="#0B0C14", fucsia="#FF2BD6"):
    """Piloto del universo: vuelo de Tin y Tan, el rival por el aire y sus tres acciones (empuja, aguanta, crece).

    En collage sobre el negro del espacio, con borde de tijera. La fila de «crece» sí está a escala: Tin = 1.
    """
    def cel(pid, **kw):
        return _img(celda_collage(pid, papel=negro, rival=fucsia, **kw))
    im = Image.new("RGB", (W, 1790), negro)
    d = ImageDraw.Draw(im)
    blanco, gris = "#F3E9D2", "#3A3D52"
    d.text((40, 22), "Piloto del universo · vuelo y acciones del rival", font=palitos.fuente(46), fill=blanco)
    d.text((42, 82), "Collage sobre el negro del espacio, de perfil o de frente, mirando a la derecha (se espejan). Fijan la intención: "
           "la que se anima es la del motor. Hoja del 2026-12-05.", font=palitos.fuente(20), fill=blanco)

    def fila(y, w, h, celdas, sep=14):
        x = 40
        for rot, pid, kw in celdas:
            im.paste(cel(pid, **kw).resize((w, h), Image.LANCZOS), (x, y))
            d.rectangle([x, y, x + w, y + h], outline=gris, width=3)
            d.text((x + 4, y + h + 6), rot, font=palitos.fuente(20), fill=blanco)
            x += w + sep
    pf = dict(vista="perfil")
    fila(124, 295, 388, [(f"{NOMBRE[pid]} · {rot}", pid, dict(pf, pose=pose, expresion=exp)) for pid in ("tin", "tan")
                         for rot, pose, exp in (("vuela", "vuela", "feliz"), ("sube", "vuela_sube", "feliz"), ("planea", "planea", "curiosidad"))])
    fila(566, 350, 460, [("el rival · flota (va con ellos)", "duda", dict(pose="flota")),
                         ("despedido (tras el gancho)", "duda", dict(pose="despedido")),
                         ("empuja (estorba)", "duda", dict(pose="empuja")),
                         ("aguanta (crecido no se mueve)", "duda", dict(pose="aguanta")),
                         ("recibe (ya en su hoja)", "duda", dict(pose="recibe"))])
    # crece, a escala: Tin = 1; el rival 1,25 → 1,375 → 1,5
    y0, base = 1090, 1090 + 640
    d.text((40, y0), "Crece, a escala (Tin = 1): 1,25 de siempre → 1,375 → 1,5 crecido, que es el tope. Crece donde nadie puede responder.",
           font=palitos.fuente(20), fill=blanco)
    tin = cel("tin", pose="firme", expresion="feliz")
    t0, t1 = _alto_figura(tin, negro)[:2]
    u = 400 / (t1 - t0)                                          # Tin mide 400 px en esta fila
    x = 200
    for rot, pid, kw, k in (("Tin · 1", "tin", dict(pose="firme", expresion="feliz"), 1.0), ("1,25", "duda", dict(pose="parado"), 1.25),
                            ("1,375", "duda", dict(pose="guardia"), 1.375), ("1,5", "duda", dict(pose="crecida"), 1.5)):
        c = cel(pid, **kw)
        a0, a1, b0, b1 = _alto_figura(c, negro)
        f = (400 * k) / (a1 - a0) if pid == "duda" else u
        c = c.crop((b0, a0, b1 + 1, a1 + 1)).resize((int((b1 - b0 + 1) * f), int((a1 - a0 + 1) * f)), Image.LANCZOS)
        im.paste(c, (x, base - c.height))
        d.text((x + c.width // 2 - 20, base + 8), rot, font=palitos.fuente(22), fill=blanco)
        x += c.width + 150
    d.line([(40, base + 2), (W - 40, base + 2)], fill=gris, width=3)
    return im


LADO_B = dict(papel="#F3E9D2", borde="#FDFBF4", tinta="#141B33")


def hoja_collage_lado_b():
    """Collage con los valores del lado B del short 6 y el rival en sus dos colores, para que el dueño elija viéndolos."""
    E = dict(ESTILOS["collage"], fondo=LADO_B["papel"], texto=LADO_B["tinta"], marco="#CFC3A6")
    f = 760 / 350                                                # de píxeles de hoja a píxeles de celda
    im = Image.new("RGB", (W, 1790), E["fondo"])
    d = ImageDraw.Draw(im)
    d.text((40, 22), "Collage · lado B del short 6", font=palitos.fuente(46), fill=E["texto"])
    d.text((42, 82), "Papel #F3E9D2, tinta #141B33, borde de tijera #FDFBF4 (dirección, sección 3b). Los grosores están medidos en "
           "esta hoja. Contorno solo en la silueta. Prueba.", font=palitos.fuente(20), fill=E["texto"])

    def fila(y, titulo, celdas):
        d.text((40, y), titulo, font=palitos.fuente(26), fill=E["texto"])
        _fila(im, d, E, y + 40, 350, 460, celdas)

    tt = dict(LADO_B, filete=2 * f)
    fila(124, "Tin y Tan · bufanda y lápiz con filete de tinta de 2 px", [
        ("Tan, frente", "tan", dict(tt, expresion="feliz")), ("Tan, perfil", "tan", dict(tt, vista="perfil", expresion="feliz")),
        ("Tan lanza el lápiz", "tan", dict(tt, pose="lanza_sin", expresion="feliz")),
        ("Tin, frente", "tin", dict(tt, expresion="feliz")), ("Tin, perfil", "tin", dict(tt, vista="perfil", expresion="feliz"))])
    for y, titulo, color, px in ((680, "Rival A · fucsia de siempre #FF2BD6 (2,65:1 sobre el papel) con contorno de tinta de 4 px · "
                                  "se queda (medido el 2026-12-05)", "#FF2BD6", 4),
                                 (1236, "Rival B · magenta profundo #C4147F (4,64:1 sobre el papel) con contorno de tinta de 3 px · "
                                  "reserva", "#C4147F", 3)):
        r = dict(LADO_B, rival=color, contorno=px * f)
        fila(y, titulo, [("frente", "duda", dict(r, pose="parado")), ("perfil", "duda", dict(r, vista="perfil", pose="parado")),
                         ("guardia", "duda", dict(r, pose="guardia")), ("golpe", "duda", dict(r, pose="golpe")),
                         ("patada", "duda", dict(r, pose="patada"))])
    return im


# ---- Recortes para poner sobre una foto o un clip real (solicitud cambios/2026-12-05_tin_y_tan_en_escenarios_reales.md) ----
LW, LH = 1800, 1300                                              # lienzo de cada recorte; la celda va centrada arriba
OX = (LW - CW) // 2                                              # el pie queda en (LW / 2, SUELO)
_DE_CABEZA = ("punta de bufanda", "rodete", "cabeza", "bufanda", "gorra", "visera", "botón")
ORDEN_CAPAS = ("borde", "cuerpo", "cabeza", "brazo", "lapiz", "impacto")      # de atrás hacia adelante
POSES_RECORTE = {
    "tan": [("frente", dict(pose="firme")), ("gesto", {}), ("saluda", dict(pose="saluda", expresion="feliz")),
            ("senala", dict(pose="senala", expresion="feliz")), ("perfil", dict(vista="perfil")),
            ("camina", dict(vista="perfil", pose="camina", expresion="feliz")), ("corre", dict(vista="perfil", pose="corre")),
            ("espalda", dict(vista="espalda")), ("lanza", dict(pose="lanza", expresion="feliz"))],
    "duda": [("frente", dict(pose="parado")), ("perfil", dict(vista="perfil", pose="parado")), ("guardia", dict(pose="guardia"))],
}
POSES_RECORTE["tin"] = POSES_RECORTE["tan"][:-1] + [("mira", dict(pose="mira", expresion="sorpresa"))]


def _capa_de(ps, pid):
    """A qué capa va cada pieza: cuerpo (lo de atrás), cabeza (con cara y accesorios), brazo de adelante y lápiz en vuelo."""
    if es_duda(pid):
        return ["impacto" if n == "impacto" else "cabeza" if n in ("madeja", "rizo") else "cuerpo" for n, *_ in ps]
    out, cabeza, vuelo = [], False, False
    for n, _, _, clase, _ in ps:
        if n in _DE_CABEZA or clase in ("cara", "brillo", "rubor"):
            cabeza = True
            out.append("cabeza")
        elif clase == "estela" or vuelo:
            vuelo = True
            out.append("lapiz")
        else:
            out.append("brazo" if cabeza else "cuerpo")
    return out


def recorte(pid, estilo="papel", rival=None, **kw):
    """La figura sin fondo, por capas: lista de (nombre, imagen RGBA de LW × LH), de atrás hacia adelante.

    Solo papel y collage (los estilos de recorte). En papel, la sombra de cada pieza cae solo sobre la figura, nunca sobre
    el fondo. En collage, el borde blanco de tijera es la capa «borde», de toda la figura junta.
    """
    pr = dict(PR[estilo], rival=rival) if rival else PR[estilo]
    ps = partes(pid, pr, **kw)
    de = _capa_de(ps, pid)
    grano = blur(np.random.default_rng(3).random((CH, CW), dtype=np.float32), 1.3)
    cy, cx = np.mgrid[0:CH, 0:CW].astype(np.float32)
    puntos = blur(((np.sin(cx * 0.55 + cy * 0.55) * np.sin(cx * 0.55 - cy * 0.55)) > 0.25).astype(np.float32), 0.8)
    crudas, bajo = [], np.zeros((CH, CW), dtype=np.float32)
    if estilo == "collage":
        todo = np.clip(sum(m for _, m, _, cl, _ in ps if cl not in PLANAS), 0, 1)
        bajo = np.clip(blur(todo, 8) * 7, 0, 1)
        crudas.append(("borde", np.ones((CH, CW, 3), dtype=np.float32) * bajo[..., None], bajo))
    for capa in ORDEN_CAPAS[1:]:
        P, a = np.zeros((CH, CW, 3), dtype=np.float32), np.zeros((CH, CW), dtype=np.float32)      # color premultiplicado

        def encima(color, s):
            P[:] = color * s[..., None] + P * (1 - s[..., None])
            a[:] = s + a * (1 - s)

        for (nombre, m, color, clase, _), c in zip(ps, de):
            if c != capa or (estilo == "collage" and clase == "rubor"):
                continue
            if clase in PLANAS:
                encima(rgb(color), m * (0.75 if clase == "rubor" else 1))
            elif estilo == "papel":
                encima(rgb("#5A4630"), blur(mover(m, 7, 9), 6) * 0.42 * np.maximum(a, bajo))
                encima(rgb(color) * (0.93 + 0.14 * grano[..., None]), m)
                P[:] = np.minimum(P + (np.clip(m - mover(m, 2, 2), 0, 1) * 0.16)[..., None], a[..., None])
            else:
                encima(rgb(color) * (1 - 0.30 * puntos[..., None]), m)
        if a.max() > 0:
            crudas.append((capa, P, a))
            bajo = np.maximum(bajo, a)
    capas = []
    for nombre, P, a in crudas:
        px = np.zeros((LH, LW, 4), dtype=np.float32)
        px[:CH, OX:OX + CW, :3] = P / np.maximum(a, 1e-4)[..., None]
        px[:CH, OX:OX + CW, 3] = a
        capas.append((nombre, Image.fromarray((np.clip(px, 0, 1) * 255).astype(np.uint8), "RGBA")))
    return capas


def junta(capas, sin=()):
    im = Image.new("RGBA", (LW, LH), (0, 0, 0, 0))
    for nombre, capa in capas:
        if nombre not in sin:
            im = Image.alpha_composite(im, capa)
    return im


def sombra_piso(figura, sol=35.0, largo=0.7, aplaste=0.45, fuerza=0.5, difusa=3.0):
    """La sombra de la figura tendida en el piso, en capa aparte (RGBA negro).

    `sol`: hacia dónde cae la sombra, en grados: 0 a la derecha, 90 hacia la cámara, 180 a la izquierda, -90 hacia el fondo.
    `largo`: largo de la sombra en alturas de la figura (sol alto ≈ 0,3; sol bajo ≈ 1,5). `aplaste`: cuánto se acorta por
    la perspectiva del piso. `difusa`: radio del borde (sol duro ≈ 3; nublado ≈ 14).
    """
    sx, sy = largo * math.cos(math.radians(sol)), -largo * math.sin(math.radians(sol)) * aplaste
    if abs(sy) < 0.05:                                          # de costado puro: se le da un mínimo para poder tenderla
        sy = -0.05 if sy <= 0 else 0.05
    alfa = figura.getchannel("A").transform((LW, LH), Image.AFFINE, (1, sx / sy, -sx / sy * SUELO, 0, 1 / sy, SUELO * (1 - 1 / sy)),
                                            resample=Image.BILINEAR).filter(ImageFilter.GaussianBlur(difusa))
    im = Image.new("RGBA", (LW, LH), (0, 0, 0, 0))
    im.putalpha(alfa.point(lambda v: int(v * fuerza)))
    return im


def hoja_recortes(estilo, sol, largo):
    """Comprobación: los recortes con su sombra sobre un fondo claro y otro oscuro, para ver bordes y halos."""
    filas = [(pid, n, kw) for pid in ("tan", "tin", "duda") for n, kw in POSES_RECORTE[pid]]
    w, h, cols = 450, 325, 7
    im = Image.new("RGB", (cols * w, -(-len(filas) // cols) * h * 2), "#000000")
    d = ImageDraw.Draw(im)
    for i, (pid, n, kw) in enumerate(filas):
        capas = recorte(pid, estilo, **kw)
        fig = junta(capas)
        sombra = sombra_piso(junta(capas, sin=("lapiz", "impacto")), sol, largo)
        for k, (suelo, cielo) in enumerate((("#C9B48A", "#BFD8E6"), ("#1E2A24", "#0E1420"))):
            x, y = (i % cols) * w, (i // cols) * h * 2 + k * h
            fondo = Image.new("RGBA", (LW, LH), cielo)
            ImageDraw.Draw(fondo).rectangle([0, SUELO - 190, LW, LH], fill=suelo)
            fondo = Image.alpha_composite(Image.alpha_composite(fondo, sombra), fig)
            im.paste(fondo.convert("RGB").resize((w, h), Image.LANCZOS), (x, y))
            d.text((x + 8, y + 6), f"{pid} · {n}", font=palitos.fuente(18), fill="#000000" if k == 0 else "#FFFFFF")
    return im


def exporta_recortes(carpeta, estilos, sol=35.0, largo=0.7):
    """Escribe <carpeta>/<estilo>/<personaje>_<pose>/ con figura.png, sombra.png y capa_N_<nombre>.png, y recortes.json."""
    import json
    for estilo in estilos:
        if estilo not in ("papel", "collage"):
            print(f"{estilo}: sin recortes (solo papel y collage)")
            continue
        for pid, poses in POSES_RECORTE.items():
            for nombre, kw in poses:
                dest = carpeta / estilo / f"{pid}_{nombre}"
                dest.mkdir(parents=True, exist_ok=True)
                capas = recorte(pid, estilo, **kw)
                junta(capas).save(dest / "figura.png")
                sombra_piso(junta(capas, sin=("lapiz", "impacto")), sol, largo).save(dest / "sombra.png")
                for i, (n, capa) in enumerate(capas, 1):
                    capa.save(dest / f"capa_{i}_{n}.png")
                print(dest)
        (carpeta / estilo / "recortes.json").write_text(json.dumps({
            "lienzo": [LW, LH], "pie": [LW // 2, SUELO], "sombra": {"sol": sol, "largo": largo},
            "orden": "sombra.png debajo; después capa_1, capa_2… (figura.png es todas las capas juntas)",
            "escala": "el rival va al 78 %: en escena mide ≈ 1,25 veces a Tin y Tan",
            "poses": {pid: [n for n, _ in poses] for pid, poses in POSES_RECORTE.items()}}, ensure_ascii=False, indent=1),
            encoding="utf-8")
        hoja_recortes(estilo, sol, largo).save(carpeta / f"hoja_recortes_{estilo}.jpg", quality=88)
        print(carpeta / f"hoja_recortes_{estilo}.jpg")


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    carpeta = Path(sys.argv[1])
    carpeta.mkdir(parents=True, exist_ok=True)
    if "--recortes" in sys.argv:
        num = {a.split("=")[0]: float(a.split("=")[1]) for a in sys.argv if a.startswith(("--sol=", "--largo="))}
        exporta_recortes(carpeta, [a for a in sys.argv[2:] if not a.startswith("--")] or ["papel", "collage"],
                         num.get("--sol", 35.0), num.get("--largo", 0.7))
        return
    if "--relevo" in sys.argv:
        negro, pf = "#0B0C14", dict(vista="perfil")
        im = Image.new("RGB", (W, 640), negro)
        d = ImageDraw.Draw(im)
        d.text((40, 22), "Relevo del lápiz en vuelo · firma dentro de la acción", font=palitos.fuente(46), fill="#F3E9D2")
        d.text((42, 82), "Intención de las cuatro poses; el lápiz en el aire y las medidas, en FIRMA_LAPIZ_BUMERAN.md 4.4. Hoja del 2026-12-05.",
               font=palitos.fuente(20), fill="#F3E9D2")
        x = 40
        for rot, pid, pose, exp in (("1 · Tin lo pasa (sale de su mano)", "tin", "pasa_lapiz", "feliz"), ("2 · Tan lo atrapa", "tan", "atrapa_vuelo", "curiosidad"),
                                    ("3 · Tan toma impulso", "tan", "lanza_vuelo_atras", "curiosidad"), ("4 · Tan lo lanza", "tan", "lanza_vuelo", "feliz")):
            im.paste(_img(celda_collage(pid, papel=negro, pose=pose, expresion=exp, **pf)).resize((350, 460), Image.LANCZOS), (x, 124))
            d.rectangle([x, 124, x + 350, 584], outline="#3A3D52", width=3)
            d.text((x + 4, 590), rot, font=palitos.fuente(20), fill="#F3E9D2")
            x += 372
        im.save(carpeta / "hoja_relevo_del_lapiz_en_vuelo.jpg", quality=90)
        print(carpeta / "hoja_relevo_del_lapiz_en_vuelo.jpg")
        return
    if "--vuelo" in sys.argv:
        hoja_vuelo().save(carpeta / "hoja_vuelo_y_acciones_del_rival.jpg", quality=90)
        print(carpeta / "hoja_vuelo_y_acciones_del_rival.jpg")
        return
    for estilo in ([a for a in sys.argv[2:] if not a.startswith("--")] or ESTILOS):
        salidas = ([(f"variante_{estilo}.png", lambda: duo(estilo))]
                   + [(f"hoja_{estilo}_{pid}.png", lambda pid=pid: hoja(estilo, pid)) for pid in ("tan", "tin")]
                   + [(f"hoja_{estilo}_{pid}_poses.png", lambda pid=pid: hoja_poses(estilo, pid)) for pid in ("tan", "tin")]
                   + [(f"hoja_{estilo}_duda.png", lambda: hoja_duda(estilo))]
                   + ([(f"hoja_{estilo}_{pid}_accion.png", lambda pid=pid: hoja_accion(estilo, pid)) for pid in ("tan", "tin")]
                      if estilo in PR else [])
                   + ([("hoja_collage_lado_b.png", hoja_collage_lado_b)] if estilo == "collage" else []))
        solo = [a[2:] for a in sys.argv if a.startswith("--")]                 # --poses, --duda: solo esas hojas
        for nombre, hace in salidas:
            if solo and not any(k in nombre for k in solo):
                continue
            hace().save(carpeta / nombre)
            print(carpeta / nombre)


if __name__ == "__main__":
    main()
