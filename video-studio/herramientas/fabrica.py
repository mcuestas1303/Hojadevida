#!/usr/bin/env python3
"""Fábrica de personajes y entornos: de una ficha de datos (JSON) a sus láminas, sin créditos.

Pedido del dueño (2026-12-05): «sistematices la creación de sheets, nuevos personajes y nuevos entornos […] debes crear
en masa y lo más barato posible». Método: `video-studio/metodo/3_creador_de_personajes.md`, sección «Fábrica».

Uso:
  python fabrica.py candidatos <carpeta> [cuántos] [semilla]   inventa fichas de personaje y saca una hoja de contacto
  python fabrica.py personaje <carpeta> <ficha.json>…          lámina completa (4 estilos), revisión y cabezas para el motor
  python fabrica.py entorno <carpeta> <ficha.json>…            escribe el entorno del motor, lo graba y arma su lámina
  python fabrica.py entorno-existente <carpeta> <id>…          lámina de un entorno que ya está en el motor
  python fabrica.py universo <carpeta> <universos.json> [id…]  Tin, Tan y el rival en cada universo (lo que cambia al cruzar un portal)
  python fabrica.py real <carpeta> <fondos.json> <universos.json> [id…]   el elenco de cada universo sobre su foto real (9:16)
  python fabrica.py piezas                                     lista las formas, accesorios y utilería disponibles

Personajes: solo la familia de palitos (cabeza de una forma, cuerpo de palitos, accesorios de la biblioteca).
Entornos: cajas y planos del motor de acción (three.js); se graban con `motor_de_accion/render.js` (pide Node y un
navegador: NAVEGADOR=msedge o chrome). Requiere Pillow y numpy.
"""
import colorsys
import json
import math
import os
import random
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import palitos  # noqa: E402
import palitos_variantes as V  # noqa: E402

M = V.Mascara
MOTOR = AQUI.parent / "motor_de_accion"

# ------------------------------------------------------------------------------------------- personajes: las piezas
POLIGONOS = {
    "cuadrado": [(-0.84, -0.84), (0.84, -0.84), (0.84, 0.84), (-0.84, 0.84)],
    "triangulo": [(0, -1.0), (0.98, 0.78), (-0.98, 0.78)],
    "triangulo_invertido": [(-0.98, -0.80), (0.98, -0.80), (0, 0.98)],
    "rombo": [(0, -1.05), (0.95, 0), (0, 1.05), (-0.95, 0)],
    "hexagono": [(math.cos(math.radians(30 + 60 * k)) * 0.95, math.sin(math.radians(30 + 60 * k)) * 0.95) for k in range(6)],
    "trapecio": [(-0.58, -0.84), (0.58, -0.84), (0.98, 0.84), (-0.98, 0.84)],
    "gota": [(0, -1.25)] + [(math.cos(math.radians(a)) * 0.9, 0.12 + math.sin(math.radians(a)) * 0.9) for a in range(-40, 221, 20)],
}
FORMAS = ("circulo", "ovalo", "ancho") + tuple(POLIGONOS)


def forma(nombre, cx, cy, R):
    if nombre == "circulo":
        return M().elipse(cx, cy, R)
    if nombre == "ovalo":
        return M().elipse(cx, cy, R * 0.80, R * 1.06)
    if nombre == "ancho":
        return M().elipse(cx, cy, R * 1.12, R * 0.82)
    pts = [(cx + x * R, cy + y * R) for x, y in POLIGONOS[nombre]]
    return M().poligono(pts).linea(pts + [pts[0]], R * 0.24)


def _acc(tipo, p, a, k):
    """Dibuja un accesorio. `p` añade una pieza; `a` es el accesorio de la ficha; `k` trae cabeza, radio, cuello y vista."""
    (cx, cy), R, (nx, ny), perfil, espalda = k["cab"], k["R"], k["cuello"], k["perfil"], k["espalda"]
    col, col2 = a.get("color", "#7A4B2A"), a.get("color2", a.get("color", "#7A4B2A"))

    def pon(nombre, m, c=col, grosor=0.3):
        p(nombre, m, c, "accesorio", grosor * R)

    if tipo == "rodete":
        p("rodete", M().elipse(cx - (0.45 * R if perfil else 0), cy - (1.12 if perfil else 1.22) * R, 0.44 * R), col, "cabeza", 0.44 * R)
    elif tipo == "orejas":
        for lado in ((-1,) if perfil else (-1, 1)):
            pon("oreja", M().elipse(cx + lado * 0.66 * R, cy - 0.86 * R, 0.36 * R), grosor=0.36)
    elif tipo == "cuernos":
        for lado in ((1,) if perfil else (-1, 1)):
            x = cx + lado * 0.55 * R
            pon("cuerno", M().poligono([(x - 0.2 * R, cy - 0.75 * R), (x + 0.2 * R, cy - 0.75 * R), (x + lado * 0.28 * R, cy - 1.5 * R)]), grosor=0.2)
    elif tipo == "coleta":
        pon("coleta", M().elipse(cx + (-1.08 if perfil else 1.05) * R, cy + 0.15 * R, 0.30 * R, 0.58 * R))
    elif tipo == "pelo_largo":
        pon("pelo", M().elipse(cx - (0.2 * R if perfil else 0), cy + 0.30 * R, 1.13 * R, 1.22 * R), grosor=1.0)
    elif tipo == "gorra":
        pon("gorra", M().gajo(cx, cy - 0.02 * R, 1.05 * R, 196, 344), grosor=0.5)
        if not espalda:
            pon("visera", M().elipse(cx + (0.70 if perfil else 0.10) * R, cy - 0.31 * R, (0.78 if perfil else 1.16) * R, 0.13 * R), col2, 0.13)
    elif tipo == "gorro":
        pon("gorro", M().gajo(cx, cy + 0.05 * R, 1.07 * R, 190, 350), grosor=0.5)
        pon("pompón", M().elipse(cx, cy - 1.08 * R, 0.22 * R), col2, 0.22)
    elif tipo == "sombrero":
        pon("copa", M().poligono([(cx - 0.62 * R, cy - 0.60 * R), (cx - 0.55 * R, cy - 1.45 * R), (cx + 0.55 * R, cy - 1.45 * R), (cx + 0.62 * R, cy - 0.60 * R)]), grosor=0.6)
        pon("ala", M().elipse(cx, cy - 0.62 * R, 1.38 * R, 0.15 * R), col2, 0.15)
    elif tipo == "antena":
        pon("antena", M().linea([(cx, cy - 0.9 * R), (cx + 0.18 * R, cy - 1.62 * R)], 0.09 * R), grosor=0.09)
        pon("bola", M().elipse(cx + 0.18 * R, cy - 1.66 * R, 0.17 * R), col2, 0.17)
    elif tipo == "lazo":
        x, y = cx + (0.0 if perfil else 0.48) * R, cy - 0.98 * R
        pon("lazo", M().poligono([(x, y), (x - 0.42 * R, y - 0.30 * R), (x - 0.42 * R, y + 0.30 * R)])
            .poligono([(x, y), (x + 0.42 * R, y - 0.30 * R), (x + 0.42 * R, y + 0.30 * R)]).elipse(x, y, 0.12 * R), grosor=0.25)
    elif tipo == "pelo_pincho":
        m = M()
        for i in range(5):
            x = cx + (-0.72 + 0.36 * i) * R
            m.poligono([(x - 0.24 * R, cy - 0.70 * R), (x + 0.24 * R, cy - 0.70 * R), (x + 0.06 * R, cy - (1.30 + 0.14 * (i % 2)) * R)])
        pon("pelo", m, grosor=0.2)
    elif tipo == "auriculares":
        pon("diadema", M().linea(V.arco_pts(cx, cy, 1.07 * R, 1.07 * R, 205, 335, 14), 0.12 * R), grosor=0.12)
        for lado in ((-1,) if perfil else (-1, 1)):
            pon("casco", M().elipse(cx + lado * (0.15 if perfil else 1.0) * R, cy + 0.05 * R, (0.34 if perfil else 0.20) * R, 0.36 * R), col2, 0.2)
    elif tipo == "bufanda":
        x0 = nx - 0.62 * R if perfil else nx - 0.23 * R if espalda else nx + 0.18 * R
        pon("punta de bufanda", M().poligono([(x0, ny), (x0 + 0.46 * R, ny + 0.04 * R), (x0 + 0.60 * R, ny + 1.05 * R), (x0 + 0.20 * R, ny + 1.12 * R)]), col2)
        pon("bufanda", M().elipse(nx, ny - 0.04 * R, 0.66 * R, 0.23 * R), grosor=0.24)
    elif tipo == "corbata" and not espalda:
        x = nx + (0.12 * R if perfil else 0)
        pon("corbata", M().poligono([(x - 0.13 * R, ny + 0.05 * R), (x + 0.13 * R, ny + 0.05 * R), (x + 0.20 * R, ny + 0.85 * R), (x, ny + 1.05 * R), (x - 0.20 * R, ny + 0.85 * R)]), grosor=0.2)
    elif tipo == "bigote" and not espalda:
        x = cx + (0.62 if perfil else 0) * R
        pon("bigote", M().linea([(x - 0.30 * R, cy + 0.30 * R), (x, cy + 0.22 * R), (x + 0.30 * R, cy + 0.30 * R)], 0.10 * R), grosor=0.1)


    else:
        _acc_universo(tipo, p, a, k, pon, col, col2)


def _acc_universo(tipo, p, a, k, pon, col, col2):
    """Accesorios de época para las versiones de otro universo. Los de cuerpo cuelgan de la cadera o del cuello."""
    (cx, cy), R, (nx, ny), (hx, hy), perfil, espalda = k["cab"], k["R"], k["cuello"], k["cadera"], k["perfil"], k["espalda"]
    ancho = 0.34 if perfil else 0.52
    if tipo == "hueso":                                          # atraviesa el rodete (o la madeja)
        x0, x1, y = cx - (1.0 if perfil else 0.72) * R, cx + (0.1 if perfil else 0.72) * R, cy - (1.12 if perfil else 1.22) * R
        if k.get("duda"):                                        # al rival no se le tapa el rizo: va bajo la madeja
            x0, x1, y = cx - 0.62 * R, cx + 0.62 * R, cy + 1.02 * R
        m = M().linea([(x0, y), (x1, y)], 0.11 * R)
        for x in (x0, x1):
            m.elipse(x, y - 0.08 * R, 0.10 * R).elipse(x, y + 0.08 * R, 0.10 * R)
        pon("hueso", m, grosor=0.1)
    elif tipo == "plumas":
        for i, dx in enumerate((-0.30, 0.0, 0.30)):
            x = cx + dx * R - (0.3 * R if perfil else 0)
            pon("pluma", M().elipse(x, cy - 1.28 * R, 0.13 * R, 0.42 * R), (col, col2, col)[i], 0.13)
    elif tipo == "visera" and not espalda:                       # la saliente al frente de Tin, sola
        pon("visera", M().elipse(cx + (0.70 if perfil else 0.10) * R, cy - 0.31 * R, (0.78 if perfil else 1.16) * R, 0.13 * R), col2, 0.13)
    elif tipo == "banda":
        pon("banda", M().linea(V.arco_pts(cx, cy, 1.0 * R, 1.0 * R, 200, 340, 14), 0.16 * R), grosor=0.16)
    elif tipo == "nemes":                                        # tocado de tela: cae a los lados hasta los hombros
        (k.get("atras") or p)("caída del tocado", M().poligono([(cx - 0.95 * R, cy - 0.55 * R), (cx + (0.2 if perfil else 0.95) * R, cy - 0.55 * R),
                            (cx + (0.3 if perfil else 1.22) * R, ny + 0.45 * R), (cx - 1.22 * R, ny + 0.45 * R)]), col2, "accesorio", 0.5 * R)
        pon("tocado", M().gajo(cx, cy + 0.02 * R, 1.08 * R, 186, 354), grosor=0.5)
    elif tipo == "yelmo":
        pon("yelmo", M().gajo(cx, cy + 0.10 * R, 1.08 * R, 180, 360), grosor=0.5)
        if not espalda and a.get("nasal", True):                # el nasal tapa los ojos: Tin no lo lleva (lentes)
            x = cx + (0.78 if perfil else 0) * R
            pon("nasal", M().linea([(x, cy - 0.05 * R), (x, cy + 0.42 * R)], 0.14 * R), col2, 0.14)
        pon("cresta", M().linea([(cx - 0.05 * R, cy - 1.02 * R), (cx - 0.05 * R, cy - 1.38 * R)], 0.16 * R), col2, 0.16)
    elif tipo == "corona":
        y = cy - 0.86 * R
        pts = [(cx - 0.60 * R, y)] + [(cx + (-0.60 + 0.30 * i) * R, y - (0.48 if i % 2 else 0.14) * R) for i in range(5)] + [(cx + 0.60 * R, y)]
        pon("corona", M().poligono(pts + [(cx + 0.60 * R, y + 0.14 * R), (cx - 0.60 * R, y + 0.14 * R)]), grosor=0.2)
    elif tipo == "casco_burbuja":                                # un aro: la cabeza se sigue viendo entera
        rr, yy = (1.12, cy + 0.10 * R) if k.get("duda") else (1.42, cy - 0.12 * R)     # al rival le queda chico: el rizo sale
        pon("casco", M().linea(V.arco_pts(cx, yy, rr * R, rr * R, 0, 360, 40), 0.10 * R), grosor=0.1)
        pon("aro del cuello", M().elipse(nx, ny + 0.02 * R, 0.78 * R, 0.20 * R), col2, 0.2)
    elif tipo == "collar":                                       # colmillos o cuentas
        n = 3 if perfil else 5
        for i in range(n):
            x = nx + (i - (n - 1) / 2) * 0.24 * R
            pon("cuenta", M().poligono([(x - 0.09 * R, ny + 0.06 * R), (x + 0.09 * R, ny + 0.06 * R), (x, ny + 0.36 * R)]), (col, col2)[i % 2], 0.09)
    elif tipo == "collar_ancho":
        pon("collar", M().elipse(nx, ny + 0.10 * R, 0.80 * R, 0.30 * R), grosor=0.3)
        pon("cuenta del collar", M().elipse(nx, ny + 0.24 * R, 0.14 * R), col2, 0.14)
    elif tipo == "capa":
        (k.get("atras") or p)("capa", M().poligono([(nx - 0.45 * R, ny), (nx + 0.45 * R, ny), (nx + (0.4 if perfil else 0.95) * R, hy + 0.75 * R),
                                                  (nx - 0.95 * R, hy + 0.75 * R)]), col, "accesorio", 0.5 * R)
        pon("broche", M().elipse(nx, ny + 0.05 * R, 0.16 * R), col2, 0.16)
    elif tipo == "mochila" and not espalda:
        (k.get("atras") or p)("mochila", M().poligono([(nx - (0.75 if perfil else 0.5) * R, ny + 0.1 * R), (nx + (0.0 if perfil else 0.5) * R, ny + 0.1 * R),
                                                     (nx + (0.0 if perfil else 0.5) * R, hy - 0.1 * R), (nx - (0.75 if perfil else 0.5) * R, hy - 0.1 * R)]), col, "accesorio", 0.4 * R)
    elif tipo in ("taparrabo", "faldellin"):
        y0, y1 = hy - 0.42 * R, hy + (0.62 if tipo == "taparrabo" else 0.78) * R
        arriba = [(hx - ancho * R, y0), (hx + ancho * R, y0)]
        if tipo == "taparrabo":                                  # borde de piel, en picos
            n = 4 if perfil else 6
            abajo = [(hx + (ancho * 1.25) * R * (1 - 2 * i / n), y1 - (0.20 * R if i % 2 else 0)) for i in range(n + 1)]
        else:
            abajo = [(hx + ancho * 1.3 * R, y1), (hx - ancho * 1.3 * R, y1)]
        pon("falda", M().poligono(arriba + abajo), grosor=0.4)
        pon("cinto", M().linea(arriba, 0.14 * R), col2, 0.14)
    elif tipo == "tunica":
        pon("túnica", M().poligono([(nx - 0.30 * R, ny + 0.12 * R), (nx + 0.30 * R, ny + 0.12 * R), (hx + ancho * 1.25 * R, hy + 0.80 * R),
                                    (hx - ancho * 1.25 * R, hy + 0.80 * R)]), grosor=0.4)
        pon("cinto", M().linea([(hx - ancho * 0.8 * R, hy - 0.35 * R), (hx + ancho * 0.8 * R, hy - 0.35 * R)], 0.12 * R), col2, 0.12)
    elif tipo == "cinturon":
        pon("cinturón", M().linea([(hx - 0.30 * R, hy - 0.30 * R), (hx + 0.30 * R, hy - 0.30 * R)], 0.16 * R), grosor=0.16)
        pon("hebilla", M().elipse(hx, hy - 0.30 * R, 0.13 * R), col2, 0.13)


DETRAS = ("rodete", "orejas", "cuernos", "coleta", "pelo_largo", "plumas", "nemes", "capa", "mochila")
DELANTE = ("gorra", "gorro", "sombrero", "antena", "lazo", "pelo_pincho", "auriculares", "bufanda", "corbata", "bigote",
           "hueso", "banda", "visera", "yelmo", "corona", "casco_burbuja", "collar", "collar_ancho", "taparrabo", "faldellin", "tunica", "cinturon")
ARRIBA = ("rodete", "orejas", "cuernos", "gorra", "gorro", "sombrero", "antena", "lazo", "pelo_pincho", "auriculares")   # uno solo por cabeza
OJOS = ("punto", "grande", "raya", "pestana", "lentes")


def _dibuja_cabeza(p, dis, k):
    for a in dis.get("accesorios", []):
        if a["tipo"] in DETRAS:
            _acc(a["tipo"], p, a, k)
    if dis.get("base") != "duda":                                # el rival ya trae su madeja: solo se le pega lo del universo
        p("cabeza", forma(dis.get("forma", "circulo"), *k["cab"], k["R"]), dis["color"], "cabeza", k["R"])
    for a in dis.get("accesorios", []):
        if a["tipo"] in DELANTE:
            _acc(a["tipo"], p, a, k)


def _luz(h, v=1.0, s_min=0.55):
    r, g, b = (int(h.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4))
    hh, s, _ = colorsys.rgb_to_hsv(r, g, b)
    return "#%02X%02X%02X" % tuple(int(c * 255) for c in colorsys.hsv_to_rgb(hh, max(s * 0.8, s_min) if s > 0.15 else s, v))


def registra(ficha):
    """Da de alta un personaje de ficha para que lo dibujen todos los estilos de piezas."""
    d = dict(ficha)
    d["dibuja"] = _dibuja_cabeza
    d.setdefault("color", "#2B2420")
    d["neon"] = {"cuerpo": _luz(d.get("cuerpo") or d["color"], 1.0, 0.35), "cabeza": _luz(d["color"])}
    d["neon"] = {"tin": {"cuerpo": "#FFD08A", "cabeza": "#FF8A2E"}, "tan": {"cuerpo": "#7CFFF0", "cabeza": "#3FE8D8"},
                 "duda": {"cuerpo": "#FF2BD6", "cabeza": "#FF2BD6"}}.get(d.get("base"), d["neon"])
    V.DISENOS[d["id"]] = d
    return d


# el estilo «tinta»: relleno plano con contorno de línea, el más cercano al dibujo oficial de palitos.py
V.PR["tinta"] = dict(R=104, pierna=1.75, torso=1.45, cuello=0.10, brazo=1.0, grosor=0.15, abre=0.34, rival="#2B2420")


def celda_tinta(pid, papel="#F3E9D2", linea="#2B2420", **kw):
    v = np.ones((V.CH, V.CW, 3), dtype=np.float32) * V.rgb(papel)
    R = V.PR["tinta"]["R"]
    for nombre, m, color, clase, _ in V.partes(pid, V.PR["tinta"], **kw):
        if clase == "rubor":
            V.sobre(v, V.rgb(color), m * 0.75)
        elif clase in V.PLANAS or clase == "cuerpo":
            V.sobre(v, V.rgb(linea if color == "tinta" else color), m)
        else:
            V.sobre(v, V.rgb(linea), V._engorda(m, 0.075 * R))
            V.sobre(v, V.rgb(color), m)
    return v


V.ESTILOS["tinta"] = dict(nombre="tinta (línea y relleno plano)", celda=celda_tinta, fondo="#F3E9D2", texto=V.C["tinta"], marco="#CFC3A6",
                          cabeza=lambda: V.caja_cabeza_piezas("tinta"), nota="Relleno plano con contorno de tinta y cuerpo de línea.")
ESTILOS_FABRICA = ("tinta", "papel", "collage", "neon")


# --------------------------------------------------------------------------------------------- personajes: revisión
def _lum(h):
    c = [int(h.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contraste(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def _tono(h):
    r, g, b = (int(h.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return colorsys.rgb_to_hsv(r, g, b)


import functools  # noqa: E402


@functools.lru_cache(maxsize=None)
def silueta(pid, alto=90):
    """La figura de frente como se ve en miniatura (90 px de alto): máscara y color medio de la cabeza."""
    ps = V.partes(pid, V.PR["tinta"], pose="firme")
    m = np.clip(sum(x[1] for x in ps if x[3] not in V.PLANAS), 0, 1)
    ys, xs = np.where(m > 0.5)
    rec = Image.fromarray((m[ys.min():ys.max() + 1, xs.min():xs.max() + 1] * 255).astype(np.uint8))
    lienzo = Image.new("L", (alto, alto), 0)
    rec.thumbnail((alto, alto), Image.LANCZOS)
    lienzo.paste(rec, ((alto - rec.width) // 2, alto - rec.height))
    return np.asarray(lienzo, dtype=np.float32) / 255


ELENCO = {"tan": "#2F7F7A", "tin": "#E07A2E", "duda": "#FF2BD6"}        # con quién no se puede confundir


def revisa(ficha, otros=()):
    """Comprobaciones automáticas de una ficha. Devuelve (errores, avisos). No sustituye mirar la lámina."""
    errores, avisos = [], []
    pid, col = ficha["id"], ficha["color"]
    paletas = {p.stem[0].upper(): json.loads(p.read_text(encoding="utf-8"))["colores"] for p in sorted((MOTOR / "paletas").glob("*.json"))}
    for letra, c in paletas.items():
        k = contraste(col, c["fondo"])
        if k < 1.6:
            avisos.append(f"cabeza sobre el fondo de la paleta {letra}: {k:.1f}:1; depende del contorno de tinta")
        if contraste(c["linea"], c["fondo"]) < 3:
            avisos.append(f"línea sobre el fondo de la paleta {letra}: menos de 3:1")
    h, s, v = _tono(col)
    for otro, c in list(ELENCO.items()) + [(o["id"], o["color"]) for o in otros if o["id"] != pid]:
        h2, s2, _ = _tono(c)
        dh = min(abs(h - h2), 1 - abs(h - h2)) * 360
        if s > 0.25 and s2 > 0.25 and dh < 25:
            sil = float((np.minimum(silueta(pid), silueta(otro)).sum()) / max(np.maximum(silueta(pid), silueta(otro)).sum(), 1))
            (errores if (otro in ELENCO and sil > 0.80) else avisos).append(
                f"color de cabeza a {dh:.0f}° del de «{otro}» y siluetas iguales en un {sil * 100:.0f} %")
    arriba = [a["tipo"] for a in ficha.get("accesorios", []) if a["tipo"] in ARRIBA]
    if len(arriba) > 1:
        errores.append(f"dos accesorios en lo alto de la cabeza ({', '.join(arriba)}): se tapan")
    if ficha.get("forma", "circulo") not in FORMAS or ficha.get("ojos", "punto") not in OJOS:
        errores.append("forma u ojos que no están en la biblioteca")
    if not ficha.get("accesorios") and ficha.get("forma", "circulo") == "circulo":
        avisos.append("cabeza redonda sin accesorios: en miniatura solo la distingue el color")
    return errores, avisos


# ---------------------------------------------------------------------------------------------- personajes: salidas
COLORES = ["#7C4DCC", "#C8553D", "#3A6FD8", "#6BA83A", "#D94F8C", "#8C6A3F", "#4AA3C7", "#B8B24A", "#5B5F97", "#E8B33B",
           "#9B3D5A", "#3F8F5F"]
NEUTROS = ["#7A4B2A", "#23615D", "#C9932A", "#4A3A30", "#2B2420", "#9C6A44", "#FFF8EC"]


def inventa(n, semilla=1):
    """Fichas de candidatos: combina forma, color, ojos y accesorios sin repetir forma y color con el elenco."""
    rng, fichas, vistos = random.Random(semilla), [], set()
    while len(fichas) < n:
        f = dict(forma=rng.choice(FORMAS), color=rng.choice(COLORES), ojos=rng.choice(OJOS), mano=rng.choice((-1, 1)))
        if (f["forma"], f["color"]) in vistos:
            continue
        vistos.add((f["forma"], f["color"]))
        acc = [dict(tipo=rng.choice(ARRIBA), color=rng.choice(NEUTROS), color2=rng.choice(NEUTROS))] if rng.random() < 0.8 else []
        if rng.random() < 0.45:
            acc.append(dict(tipo=rng.choice(("bufanda", "corbata", "coleta", "pelo_largo", "bigote")), color=rng.choice(NEUTROS + COLORES[:4])))
        if rng.random() < 0.35:
            f["objeto"], f["objeto_punta"] = rng.choice(COLORES), rng.choice(NEUTROS)
        f.update(id=f"cand_{semilla}_{len(fichas) + 1:02d}", accesorios=acc)
        fichas.append(f)
    return fichas


def _celda(estilo, pid, w, h, **kw):
    return V._img(V.ESTILOS[estilo]["celda"](pid, **kw)).resize((w, h), Image.LANCZOS)


def contacto(fichas, ruta):
    """Hoja de contacto barata: cada candidato de frente y de perfil en tinta, y cómo queda a 90 px."""
    cols, w, h = 6, 300, 250
    im = Image.new("RGB", (cols * w, -(-len(fichas) // cols) * (h + 34)), "#F3E9D2")
    d = ImageDraw.Draw(im)
    for i, f in enumerate(fichas):
        registra(f)
        x, y = (i % cols) * w, (i // cols) * (h + 34)
        a = _celda("tinta", f["id"], 152, 200, pose="firme")
        b = _celda("tinta", f["id"], 152, 200, vista="perfil")
        im.paste(a, (x + 2, y + 30)); im.paste(b.crop((30, 0, 152, 200)), (x + 154, y + 30))
        im.paste(a.resize((68, 90), Image.LANCZOS), (x + 228, y + 140))
        err, avi = revisa(f, fichas)
        d.text((x + 6, y + 4), f["id"] + ("  ✗" if err else "  !" if avi else ""), font=palitos.fuente(18), fill="#B81414" if err else "#2B2420")
        d.text((x + 6, y + 234), f"{f['forma']} · {f['ojos']} · " + ", ".join(a["tipo"] for a in f["accesorios"]), font=palitos.fuente(13), fill="#2B2420")
    im.save(ruta, quality=90)
    return im


def lamina_personaje(ficha, carpeta):
    """La lámina completa de un personaje: cuatro estilos × (vuelta, gesto, camina, corre) y sus cuatro expresiones."""
    pid = registra(ficha)["id"]
    w, h, cab = 250, 329, 150
    vistas = [("frente", dict(pose="firme")), ("perfil", dict(vista="perfil")), ("espalda", dict(vista="espalda")), ("gesto", {}),
              ("saluda", dict(pose="saluda")), ("camina", dict(vista="perfil", pose="camina")), ("corre", dict(vista="perfil", pose="corre"))]
    W = 40 + len(vistas) * (w + 8) + 2 * (cab + 8) + 20
    im = Image.new("RGB", (W, 150 + len(ESTILOS_FABRICA) * (h + 40)), "#EDE6D6")
    d = ImageDraw.Draw(im)
    err, avi = revisa(ficha)
    d.text((40, 20), f"{ficha.get('nombre', pid)} · lámina de fábrica", font=palitos.fuente(42), fill="#2B2420")
    d.text((42, 76), f"{ficha.get('forma', 'circulo')}, ojos {ficha.get('ojos', 'punto')}, " + ", ".join(a["tipo"] for a in ficha.get("accesorios", []))
           + f" · cabeza {ficha['color']} · " + ("; ".join(err + avi) or "revisión automática sin avisos"), font=palitos.fuente(17), fill="#2B2420")
    d.text((42, 104), "Candidato: no está en el elenco hasta que tenga pedido, ficha cerrada y el sí del dueño.", font=palitos.fuente(17), fill="#B81414")
    for j, estilo in enumerate(ESTILOS_FABRICA):
        E, y = V.ESTILOS[estilo], 150 + j * (h + 40)
        d.text((40, y - 26), E["nombre"], font=palitos.fuente(20), fill="#2B2420")
        x = 40
        for rotulo, kw in vistas:
            im.paste(_celda(estilo, pid, w, h, **kw), (x, y))
            if j == len(ESTILOS_FABRICA) - 1:
                d.text((x + 4, y + h + 4), rotulo, font=palitos.fuente(16), fill="#2B2420")
            x += w + 8
        caja = tuple(int(v) for v in E["cabeza"]())
        for k, exp in enumerate(V.EXPRESIONES):
            c = V._img(E["celda"](pid, pose="firme", expresion=exp)).crop(caja).resize((cab, cab), Image.LANCZOS)
            im.paste(c, (x + (k % 2) * (cab + 8), y + (k // 2) * (cab + 8)))
    ruta = Path(carpeta) / f"lamina_{pid}.jpg"
    im.save(ruta, quality=90)
    return ruta, err, avi


def cabezas_motor(ficha, carpeta):
    """Cabezas de perfil sin fondo para el motor de acción: una carpeta por paleta, 512 px, radio de cabeza 112 px."""
    pid, R = registra(ficha)["id"], V.PR["tinta"]["R"]
    cx, cy = V.esqueleto(V.PR["tinta"])["cab"]
    lado = int(512 / 112 * R)
    for pal in sorted((MOTOR / "paletas").glob("*.json")):
        linea = json.loads(pal.read_text(encoding="utf-8"))["colores"]["linea"]
        dest = Path(carpeta) / "sprites" / pal.stem
        dest.mkdir(parents=True, exist_ok=True)
        for exp in V.EXPRESIONES:
            ps = V.partes(pid, V.PR["tinta"], vista="perfil", expresion=exp)
            P, a = np.zeros((V.CH, V.CW, 3), dtype=np.float32), np.zeros((V.CH, V.CW), dtype=np.float32)
            for (nombre, m, color, clase, _), capa in zip(ps, V._capa_de(ps, pid)):
                if capa != "cabeza":
                    continue
                for col, s in (([(linea, V._engorda(m, 0.075 * R))] if clase not in V.PLANAS else [])
                               + [(linea if color == "tinta" else color, m * (0.75 if clase == "rubor" else 1))]):
                    P[:] = V.rgb(col) * s[..., None] + P * (1 - s[..., None])
                    a[:] = s + a * (1 - s)
            px = np.dstack([P / np.maximum(a, 1e-4)[..., None], a])
            im = Image.fromarray((np.clip(px, 0, 1) * 255).astype(np.uint8), "RGBA")
            im = im.crop((int(cx - lado / 2), int(cy - lado / 2), int(cx - lado / 2) + lado, int(cy - lado / 2) + lado))
            im.resize((512, 512), Image.LANCZOS).save(dest / f"{pid}_{exp}.png")
    return Path(carpeta) / "sprites"


# ------------------------------------------------------------------------------------------------ entornos: utilería
# Cada pieza: lista de cajas (dx, y del centro, dz, ancho, alto, fondo, color de la paleta, borde). Unidades del motor.
UTILERIA = {
    "caja": [(0, 0.3, 0, 0.7, 0.6, 0.6, "utileria", 0.05)],
    "pila_de_cajas": [(-0.4, 0.3, 0, 0.75, 0.6, 0.6, "utileria", 0.05), (0.4, 0.3, 0.05, 0.7, 0.6, 0.6, "utileria", 0.05),
                      (0, 0.88, 0, 0.7, 0.55, 0.55, "utileria", 0.05), (0, 1.36, 0.02, 0.5, 0.42, 0.45, "utileria", 0.05)],
    "estante": [(0, 1.3, 0, 1.8, 2.6, 0.5, "bloque_lejos", 0.05)] + [(0, 0.5 + 0.65 * i, 0.04, 1.7, 0.07, 0.5, "linea", 0) for i in range(4)]
               + [(-0.6 + 0.3 * k, 0.72 + 0.65 * i, 0.08, 0.2, 0.34, 0.3, ("acento", "utileria", "bloque_cerca")[(i + k) % 3], 0.03) for i in range(3) for k in range(5)],
    "mostrador": [(0, 0.5, 0, 2.2, 1.0, 0.7, "bloque_cerca", 0.05), (0, 1.03, 0, 2.3, 0.07, 0.8, "linea", 0)],
    "mesa": [(0, 0.78, 0, 1.6, 0.08, 0.8, "utileria", 0.04)] + [(sx * 0.7, 0.37, sz * 0.3, 0.08, 0.74, 0.08, "linea", 0) for sx in (-1, 1) for sz in (-1, 1)],
    "silla": [(0, 0.45, 0, 0.5, 0.07, 0.5, "utileria", 0.04), (0, 0.85, -0.22, 0.5, 0.75, 0.07, "utileria", 0.04)]
             + [(sx * 0.2, 0.21, sz * 0.2, 0.06, 0.42, 0.06, "linea", 0) for sx in (-1, 1) for sz in (-1, 1)],
    "monitor": [(0, 0.55, 0, 0.9, 0.58, 0.08, "sombra", 0.06), (0, 0.16, 0, 0.1, 0.24, 0.06, "linea", 0), (0, 0.03, 0, 0.4, 0.05, 0.2, "linea", 0)],
    "torre_pc": [(0, 0.5, 0, 0.5, 1.0, 0.6, "bloque_cerca", 0.05), (0.1, 0.8, 0.31, 0.1, 0.1, 0.02, "linea", 0), (0, 0.6, 0.31, 0.3, 0.05, 0.02, "linea", 0)],
    "farol": [(0, 2.15, 0, 0.14, 4.3, 0.14, "linea", 0), (0.4, 4.25, 0, 0.9, 0.1, 0.1, "linea", 0), (0.8, 4.12, 0, 0.5, 0.16, 0.3, "linea", 0),
              (0.8, 4.02, 0, 0.4, 0.06, 0.24, "fuego_nucleo", 0)],
    "cartel_de_pie": [(0, 1.5, 0, 1.1, 1.5, 0.08, "acento", 0.06), (0, 0.38, 0, 0.1, 0.75, 0.08, "linea", 0), (0, 0.03, 0, 0.6, 0.06, 0.4, "linea", 0)],
    "puerta": [(0, 1.15, 0, 1.2, 2.3, 0.1, "utileria", 0.06), (0.42, 1.1, 0.07, 0.1, 0.1, 0.04, "linea", 0)],
    "ventana": [(0, 2.3, 0, 1.6, 1.3, 0.06, "fondo", 0.07), (0, 2.3, 0.04, 0.06, 1.3, 0.02, "linea", 0), (0, 2.3, 0.04, 1.6, 0.06, 0.02, "linea", 0)],
    "pizarra": [(0, 2.2, 0, 2.6, 1.5, 0.08, "sombra", 0.07), (0, 1.4, 0.08, 2.6, 0.06, 0.16, "utileria", 0.03)],
    "arbol": [(0, 0.9, 0, 0.3, 1.8, 0.3, "utileria", 0.05), (0, 2.5, 0, 1.7, 1.5, 1.7, "acento", 0.06), (0.1, 3.5, 0, 1.1, 0.9, 1.1, "acento", 0.06)],
    "banco": [(0, 0.45, 0, 1.7, 0.08, 0.5, "utileria", 0.04), (-0.7, 0.21, 0, 0.08, 0.42, 0.45, "linea", 0), (0.7, 0.21, 0, 0.08, 0.42, 0.45, "linea", 0)],
    "barril": [(0, 0.5, 0, 0.7, 1.0, 0.7, "utileria", 0.05), (0, 0.28, 0, 0.74, 0.06, 0.74, "linea", 0), (0, 0.72, 0, 0.74, 0.06, 0.74, "linea", 0)],
    "edificio": [(0, 4.0, 0, 3.0, 8.0, 3.0, "bloque_lejos", 0.08)] + [(-0.8 + 0.8 * k, 1.6 + 1.5 * i, 1.52, 0.45, 0.7, 0.02, "sombra", 0.03) for i in range(4) for k in range(3)],
    "cohete": [(0, 1.6, 0, 0.8, 2.4, 0.8, "bloque_cerca", 0.06), (0, 3.1, 0, 0.5, 0.6, 0.5, "acento", 0.05), (-0.55, 0.5, 0, 0.3, 1.0, 0.1, "acento", 0.04),
               (0.55, 0.5, 0, 0.3, 1.0, 0.1, "acento", 0.04), (0, 2.0, 0.41, 0.34, 0.34, 0.02, "sombra", 0.04)],
    "pantalla_grande": [(0, 2.4, 0, 3.2, 1.9, 0.1, "sombra", 0.07), (0, 2.4, 0.06, 2.9, 1.6, 0.02, "acento", 0)],
    "podio": [(0, 0.2, 0, 2.4, 0.4, 1.0, "bloque_cerca", 0.05), (0, 0.6, 0, 0.9, 0.4, 0.9, "bloque_cerca", 0.05)],
    "maquina": [(0, 0.9, 0, 0.9, 1.8, 0.7, "acento", 0.06), (0, 1.3, 0.36, 0.6, 0.5, 0.02, "sombra", 0.04), (0, 0.75, 0.38, 0.5, 0.1, 0.1, "linea", 0)],
}


def entorno_js(f):
    """El archivo del motor (`entornos/<id>.js`) de una ficha de entorno, con el contrato de la biblioteca."""
    rompibles = [p["id"] for p in f["piezas"] if p.get("rompible")]
    medidas = {"ancho": f.get("ancho", 9), "fondo_z": f.get("fondo_z", -6.5), "C1": -1.0, "C2": -2.7, "C3": -4.6}
    medidas.update({p["id"]: [p["x"], p["z"]] for p in f["piezas"]})
    L = [f"// Entorno «{f.get('nombre', f['id'])}». Escrito por herramientas/fabrica.py desde su ficha; no se edita a mano: se cambia la ficha.",
         "// Contrato: construir({THREE, escena, caja, C}) → { cajones, pilar, piezas, MEDIDAS }. Cada pieza: { grupo, cajas }.",
         f"export const FICHA = {json.dumps(dict(id=f['id'], temas=f.get('temas', []), rompibles=rompibles, no_se_toca=f.get('no_se_toca', []), creado=f.get('creado', time.strftime('%Y-%m-%d')), fabrica=True), ensure_ascii=False)};",
         f"export const MEDIDAS = {json.dumps(medidas)};",
         f"const PIEZAS = {json.dumps([[p['id'], p['x'], p['z'], p.get('escala', 1), p.get('giro', 0), UTILERIA[p['tipo']]] for p in f['piezas']])};",
         "export function construir({ THREE, escena, caja, C }) {",
         "  const piezas = {};"]
    pared = f.get("pared")
    if pared:
        z, a, w = medidas["fondo_z"], pared.get("alto", 4.4), medidas["ancho"] + 0.6
        L += [f"  {{ const m = new THREE.Mesh(new THREE.PlaneGeometry({w}, {a}), new THREE.MeshBasicMaterial({{ color: C.{pared.get('color', 'bloque_lejos')} }})); m.position.set(0, {a / 2}, {z}); escena.add(m);",
              f"    const r = caja({w}, 0.14, 0.1, C.linea, 0); r.position.set(0, {a}, {z + 0.04}); escena.add(r); const s = caja({w}, 0.12, 0.08, C.linea, 0); s.position.set(0, 0.06, {z + 0.05}); escena.add(s); }}"]
    L += ["  for (const [id, x, z, esc, giro, cajas] of PIEZAS) {",
          "    const grupo = new THREE.Group(), lista = [];",
          "    for (const [dx, y, dz, w, h, d, color, borde] of cajas) { const c = caja(w, h, d, C[color] || C.utileria, borde); c.position.set(dx, y, dz); grupo.add(c); lista.push(c); }",
          "    grupo.scale.setScalar(esc); grupo.rotation.y = giro; grupo.position.set(x, 0, z); escena.add(grupo); piezas[id] = { grupo, cajas: lista };",
          "  }",
          "  return { cajones: [], pilar: new THREE.Group(), piezas, MEDIDAS };",
          "}", ""]
    return "\n".join(L)


def revisa_entorno(f):
    errores, avisos = [], []
    ids = [p["id"] for p in f["piezas"]]
    if len(set(ids)) != len(ids):
        errores.append("hay piezas con el mismo id")
    for p in f["piezas"]:
        if p["tipo"] not in UTILERIA:
            errores.append(f"«{p['tipo']}» no está en la utilería")
            continue
        medio = max(abs(c[0]) + c[3] / 2 for c in UTILERIA[p["tipo"]]) * p.get("escala", 1)
        if abs(p["x"]) + medio > f.get("ancho", 9) / 2 + 0.6:
            avisos.append(f"{p['id']} se sale del ancho ({p['x']:+.1f})")
        if abs(p["x"]) < 1.9 and -0.6 < p["z"] < 0.6:
            avisos.append(f"{p['id']} tapa la marca de Tin y Tan (x ±1,28, z 0)")
        if p["z"] > -0.2 and max(c[1] + c[4] / 2 for c in UTILERIA[p["tipo"]]) * p.get("escala", 1) > 1.2:
            avisos.append(f"{p['id']} es alto y está delante de los personajes: puede tapar la franja de subtítulos")
    if not any(p.get("rompible") for p in f["piezas"]):
        avisos.append("no hay nada que se rompa: un video de acción lo necesita")
    if not f.get("temas"):
        errores.append("sin temas: no se podrá encontrar en el catálogo")
    return errores, avisos


def _graba(entorno, salida):
    """Graba las tres vistas del entorno con el motor, una vez por paleta. Devuelve {paleta: [fotogramas]}."""
    entorno_env = dict(os.environ, NAVEGADOR=os.environ.get("NAVEGADOR", "msedge"))
    fotos = {}
    for pal in sorted((MOTOR / "paletas").glob("*.json")):
        dest = Path(salida) / pal.stem
        r = subprocess.run(["node", "render.js", str(dest.resolve()), "3", pal.stem, entorno, "1", "vista_entorno"], cwd=MOTOR, env=entorno_env,
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        fs = sorted((dest / "fotogramas").glob("f_*.jpg"))
        if len(fs) < 3:
            raise RuntimeError(f"el motor no grabó «{entorno}» con {pal.stem}:\n{r.stdout[-600:]}\n{r.stderr[-600:]}")
        if "error de página" in r.stdout:
            raise RuntimeError(f"el entorno «{entorno}» da error en el motor: {r.stdout[-600:]}")
        fotos[pal.stem] = fs[:3]
    return fotos


def lamina_entorno(entorno, carpeta, ficha=None):
    """La lámina de un entorno: tres vistas (con personajes, desde arriba, vacío) en las tres paletas, y su ficha."""
    t0 = time.time()
    fotos = _graba(entorno, Path(carpeta) / "_fotogramas" / entorno)
    w, h = 300, 533
    im = Image.new("RGB", (60 + 3 * (w + 10) + 640, 130 + 3 * (h + 34)), "#EDE6D6")
    d = ImageDraw.Draw(im)
    d.text((40, 20), f"Entorno · {(ficha or {}).get('nombre', entorno)}", font=palitos.fuente(42), fill="#2B2420")
    d.text((42, 78), "Grabado con el motor de acción: es lo mismo que sale en el video. Tin y Tan en su marca; el rival, a 1,5 veces.",
           font=palitos.fuente(17), fill="#2B2420")
    for j, rotulo in enumerate(("con los personajes", "desde arriba", "vacío")):
        for i, (pal, fs) in enumerate(fotos.items()):
            x, y = 40 + i * (w + 10), 130 + j * (h + 34)
            im.paste(Image.open(fs[j]).convert("RGB").resize((w, h), Image.LANCZOS), (x, y))
            d.text((x + 4, y + h + 4), f"{pal[0].upper()} · {rotulo}", font=palitos.fuente(16), fill="#2B2420")
    x, y = 60 + 3 * (w + 10), 130
    fuente_js = MOTOR / "entornos" / f"{entorno}.js"
    if ficha:
        err, avi = revisa_entorno(ficha)
        lineas = [("Temas", ", ".join(ficha.get("temas", []))), ("Ancho y fondo", f"{ficha.get('ancho', 9)} u · pared en z = {ficha.get('fondo_z', -6.5)}"),
                  ("Se rompe", ", ".join(p["id"] for p in ficha["piezas"] if p.get("rompible")) or "nada"),
                  ("No se toca", ", ".join(ficha.get("no_se_toca", [])) or "—"),
                  ("Piezas", ", ".join(f"{p['id']} ({p['tipo']})" for p in ficha["piezas"])),
                  ("Revisión automática", "; ".join(err + avi) or "sin avisos")]
    else:
        cat = {e["id"]: e for e in json.loads((MOTOR / "catalogo.json").read_text(encoding="utf-8"))["entornos"]}.get(entorno, {})
        lineas = [("Temas", ", ".join(cat.get("temas", []))), ("Se rompe", ", ".join(cat.get("rompibles", []))),
                  ("No se toca", ", ".join(cat.get("no_se_toca", [])) or "—"), ("Usado en", ", ".join(cat.get("usada_en", []))),
                  ("Nota del catálogo", cat.get("nota", "")), ("Origen", f"escrito a mano: {fuente_js.name}")]
    for titulo, texto in lineas:
        d.text((x, y), titulo, font=palitos.fuente(22), fill="#B81414")
        y += 30
        linea = ""
        for palabra in texto.split():
            if d.textlength(linea + " " + palabra, font=palitos.fuente(17)) > 600:
                d.text((x, y), linea, font=palitos.fuente(17), fill="#2B2420"); y += 23; linea = palabra
            else:
                linea = (linea + " " + palabra).strip()
        d.text((x, y), linea, font=palitos.fuente(17), fill="#2B2420")
        y += 40
    ruta = Path(carpeta) / f"lamina_entorno_{entorno}.jpg"
    im.save(ruta, quality=88)
    return ruta, time.time() - t0


def fabrica_entorno(ficha, carpeta, conservar=False):
    """De la ficha al entorno del motor y a su lámina. Si no se conserva, el .js se borra al terminar (era una prueba)."""
    err, avi = revisa_entorno(ficha)
    if err:
        raise ValueError(f"{ficha['id']}: " + "; ".join(err))
    js = MOTOR / "entornos" / f"{ficha['id']}.js"
    if js.exists() and "fabrica.py" not in js.read_text(encoding="utf-8")[:400]:
        raise ValueError(f"{js.name} ya existe y está escrito a mano: no se pisa")
    js.write_text(entorno_js(ficha), encoding="utf-8", newline="\n")
    try:
        ruta, seg = lamina_entorno(ficha["id"], carpeta, ficha)
    finally:
        if not conservar:
            js.unlink()
    return ruta, seg, avi


# ------------------------------------------------------------------------------ versiones de otro universo (portal)
BASES = {   # lo que NO cambia al cruzar un portal: forma y color de cabeza, ojos, mano del gesto y el único lápiz
    "tin": dict(base="tin", forma="circulo", color="#E07A2E", ojos="lentes", mano=1, objeto="amarillo", objeto_punta="tomate", lapiz=True),
    "tan": dict(base="tan", forma="circulo", color="#2F7F7A", ojos="pestana", mano=-1),
    "duda": dict(base="duda"),
}
OFICIAL = {"tin": [{"tipo": "gorra", "color": "#7A4B2A", "color2": "#9C6A44"}],
           "tan": [{"tipo": "rodete", "color": "#23615D"}, {"tipo": "bufanda", "color": "#E8B33B", "color2": "#C9932A"}], "duda": []}


def version_de_universo(base, uid, accesorios, nombre=""):
    """La ficha de Tin, Tan o el rival en otro universo: mismos rasgos fijos, accesorios de ese universo."""
    return dict(BASES[base], id=f"{base}_{uid}", nombre=nombre or f"{base.capitalize()} · {uid}", accesorios=accesorios)


def lamina_universo(u, carpeta):
    """Una lámina por universo: Tin, Tan y el rival de la hoja de origen junto a los de ese universo, y qué cambia."""
    w, h = 250, 329
    filas = [("tin", [("frente", dict(pose="firme")), ("perfil", dict(vista="perfil")), ("espalda", dict(vista="espalda")),
                      ("gesto", {}), ("camina", dict(vista="perfil", pose="camina")), ("corre", dict(vista="perfil", pose="corre"))]),
             ("tan", [("frente", dict(pose="firme")), ("perfil", dict(vista="perfil")), ("espalda", dict(vista="espalda")),
                      ("gesto", {}), ("camina", dict(vista="perfil", pose="camina")), ("corre", dict(vista="perfil", pose="corre"))]),
             ("duda", [("frente", dict(pose="parado")), ("perfil", dict(vista="perfil", pose="parado")), ("guardia", dict(pose="guardia")),
                       ("golpe", dict(pose="golpe")), ("patada", dict(pose="patada")), ("recibe", dict(pose="recibe"))])]
    W, x_txt = 40 + 7 * (w + 8) + 20 + 520, 40 + 7 * (w + 8) + 20
    im = Image.new("RGB", (W, 140 + 3 * (h + 44)), "#EDE6D6")
    d = ImageDraw.Draw(im)
    d.text((40, 20), f"Universo · {u['nombre']}", font=palitos.fuente(42), fill="#2B2420")
    d.text((42, 76), "A la izquierda, el de la hoja de origen. Lo demás es su versión de este universo: es otro personaje con los mismos rasgos.",
           font=palitos.fuente(17), fill="#2B2420")
    d.text((42, 102), "Candidato: no entra a ningún video hasta que tenga el sí del dueño.", font=palitos.fuente(17), fill="#B81414")
    for j, (base, vistas) in enumerate(filas):
        f = registra(version_de_universo(base, u["id"], u[base]["accesorios"]))
        y = 150 + j * (h + 44)
        d.text((40, y - 24), {"tin": "Tin", "tan": "Tan", "duda": "El rival"}[base], font=palitos.fuente(20), fill="#2B2420")
        im.paste(_celda("tinta", base, w, h, **vistas[0][1]), (40, y))
        d.text((44, y + h + 2), "origen", font=palitos.fuente(15), fill="#2B2420")
        for i, (rot, kw) in enumerate(vistas):
            x = 40 + (i + 1) * (w + 8)
            im.paste(_celda("tinta", f["id"], w, h, **kw), (x, y))
            d.text((x + 4, y + h + 2), rot, font=palitos.fuente(15), fill="#2B2420")
    y = 150
    for titulo, texto in [("No cambia", u.get("no_cambia", "Forma y color de la cabeza, lentes de Tin, pestañas de Tan, proporciones, la mano del gesto y el lápiz: hay un solo lápiz y es el mismo en todos los universos. El rival conserva la madeja, el rizo sin punto y los dos huecos.")),
                          ("Tin aquí", u["tin"]["texto"]), ("Tan aquí", u["tan"]["texto"]), ("El rival aquí", u["duda"]["texto"]),
                          ("Voz de Tin", u["tin"]["voz"]), ("Voz de Tan", u["tan"]["voz"]), ("Sonido del rival", u["duda"]["voz"]),
                          ("Entorno", u.get("entorno", "—"))]:
        d.text((x_txt, y), titulo, font=palitos.fuente(20), fill="#B81414"); y += 27
        for linea in palitos.envolver(texto, palitos.fuente(15), 500) if hasattr(palitos, "envolver") else _envuelve(d, texto, palitos.fuente(15), 500):
            d.text((x_txt, y), linea, font=palitos.fuente(15), fill="#2B2420"); y += 20
        y += 12
    ruta = Path(carpeta) / f"universo_{u['id']}.jpg"
    im.save(ruta, quality=90)
    return ruta


def _envuelve(d, texto, fuente, ancho):
    out, linea = [], ""
    for pal in texto.split():
        if d.textlength((linea + " " + pal).strip(), font=fuente) > ancho and linea:
            out.append(linea); linea = pal
        else:
            linea = (linea + " " + pal).strip()
    return out + [linea]


# ------------------------------------------------------------------------------- el cartón sobre una foto real
def _figura_real(pid, alto_px, sol, largo, difusa, estilo="collage", escala=1.0, **kw):
    """La figura recortada con su sombra de piso, a escala: (imagen RGBA, x del eje, y del suelo) dentro de esa imagen."""
    fig = V.junta(V.recorte(pid, estilo, **kw))
    todo = Image.alpha_composite(V.sombra_piso(fig, sol=sol, largo=largo, difusa=difusa), fig)
    caja = V.junta(V.recorte("tin", estilo, pose="firme")).getbbox() if pid not in _ALTO_TIN else _ALTO_TIN[pid]
    _ALTO_TIN.setdefault("tin", caja)
    f = alto_px / (V.SUELO - _ALTO_TIN["tin"][1]) * escala
    todo = todo.resize((int(V.LW * f), int(V.LH * f)), Image.LANCZOS)
    return todo, (V.OX + V.CW / 2) * f, V.SUELO * f


_ALTO_TIN = {}


def sobre_real(fondo, universo, raiz, carpeta, estilo="collage"):
    """Tin, Tan y el rival de un universo sobre su foto real, en 9:16 (1080 × 1920). Es una imagen fija de prueba."""
    foto = Image.open(Path(raiz) / fondo["archivo"]).convert("RGB")
    w, h = foto.size
    cw = min(w, int(h * 9 / 16))
    ch = min(h, int(cw * 16 / 9))
    x0 = int((w - cw) * fondo.get("encuadre", 0.5))
    lienzo = foto.crop((x0, h - ch, x0 + cw, h)).resize((1080, 1920), Image.LANCZOS).convert("RGBA")
    ysuelo, alto = fondo["suelo"] * 1920, fondo["alto"] * 1920
    escena = [("duda", 0.50, -0.035, 1.5, dict(pose="guardia")), ("tan", 0.24, 0, 1.0, dict(vista="perfil")),
              ("tin", 0.76, 0, 1.0, dict(vista="perfil", pose="camina"))]
    for base, x, dy, esc, kw in escena:
        f = registra(version_de_universo(base, universo["id"], universo[base]["accesorios"]))
        fig, ex, ey = _figura_real(f["id"], alto, fondo["sol"], fondo["largo"], fondo.get("difusa", 4), estilo, esc * (0.78 if base == "duda" else 1) / (V.DUDA_ESC if base == "duda" else 1), **kw)
        if base == "tin":                                        # Tin mira hacia el centro
            fig = fig.transpose(Image.FLIP_LEFT_RIGHT); ex = fig.width - ex
        capa = Image.new("RGBA", lienzo.size, (0, 0, 0, 0))
        capa.paste(fig, (int(x * 1080 - ex), int(ysuelo + dy * 1920 - ey)))
        lienzo = Image.alpha_composite(lienzo, capa)
    d = ImageDraw.Draw(lienzo)
    credito = f"Foto: {fondo['autor']} · {fondo['licencia'].split(';')[0]}"
    d.text((24, 1920 - 44), credito, font=palitos.fuente(22), fill="#FFFFFF", stroke_width=3, stroke_fill="#000000")
    ruta = Path(carpeta) / f"real_{universo['id']}_{fondo['id']}.jpg"
    lienzo.convert("RGB").save(ruta, quality=90)
    return ruta


def _un_real(arg):
    fondo, universo, raiz, carpeta = arg
    t = time.time()
    return f"{sobre_real(fondo, universo, raiz, carpeta)}  {time.time() - t:.0f} s"


def _un_universo(arg):
    u, carpeta = arg
    t = time.time()
    return f"{lamina_universo(u, carpeta)}  {time.time() - t:.0f} s"


def _un_personaje(arg):
    f, carpeta, motor = arg
    t = time.time()
    sal, err, avi = lamina_personaje(f, carpeta)
    if motor:
        cabezas_motor(f, carpeta)
    return f"{sal}  {time.time() - t:.0f} s  errores: {err or 'ninguno'}  avisos: {avi or 'ninguno'}"


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == "piezas":
        print("Formas de cabeza:", ", ".join(FORMAS)); print("Ojos:", ", ".join(OJOS))
        print("Accesorios:", ", ".join(DETRAS + DELANTE)); print("Utilería de entorno:", ", ".join(UTILERIA))
        return
    carpeta = Path(a[1]); carpeta.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    if a[0] == "candidatos":
        n, semilla = int(a[2]) if len(a) > 2 else 24, int(a[3]) if len(a) > 3 else 1
        fichas = inventa(n, semilla)
        (carpeta / f"candidatos_{semilla}.json").write_text(json.dumps(fichas, ensure_ascii=False, indent=1), encoding="utf-8")
        contacto(fichas, carpeta / f"candidatos_{semilla}.jpg")
        print(f"{n} candidatos en {time.time() - t0:.0f} s en {carpeta / f'candidatos_{semilla}.jpg'}")
    elif a[0] == "personaje":
        fichas = []
        for ruta in [x for x in a[2:] if not x.startswith("--")]:
            j = json.loads(Path(ruta).read_text(encoding="utf-8"))
            fichas += j if isinstance(j, list) else [j]
        from concurrent.futures import ProcessPoolExecutor
        import os
        with ProcessPoolExecutor(max_workers=min(len(fichas), max(1, (os.cpu_count() or 2) - 1))) as ex:
            for linea in ex.map(_un_personaje, [(f, str(carpeta), "--motor" in a) for f in fichas]):
                print(linea)
        print(f"{len(fichas)} personajes en {time.time() - t0:.0f} s")
    elif a[0] == "universo":
        us = json.loads(Path(a[2]).read_text(encoding="utf-8"))["universos"]
        us = [u for u in us if not a[3:] or u["id"] in a[3:]]
        from concurrent.futures import ProcessPoolExecutor
        with ProcessPoolExecutor(max_workers=min(len(us), 3)) as ex:
            for linea in ex.map(_un_universo, [(u, str(carpeta)) for u in us]):
                print(linea)
        print(f"{len(us)} universos en {time.time() - t0:.0f} s")
    elif a[0] == "real":
        fondos = json.loads(Path(a[2]).read_text(encoding="utf-8"))["fondos"]
        us = {u["id"]: u for u in json.loads(Path(a[3]).read_text(encoding="utf-8"))["universos"]}
        trabajo = [(f, us[f["universo"]], str(Path(a[2]).parent), str(carpeta)) for f in fondos if f.get("universo") in us and (not a[4:] or f["id"] in a[4:])]
        from concurrent.futures import ProcessPoolExecutor
        with ProcessPoolExecutor(max_workers=min(len(trabajo), 3)) as ex:
            for linea in ex.map(_un_real, trabajo):
                print(linea)
        print(f"{len(trabajo)} mezclas en {time.time() - t0:.0f} s")
    elif a[0] == "entorno":
        for ruta in [x for x in a[2:] if not x.startswith("--")]:
            fichas = json.loads(Path(ruta).read_text(encoding="utf-8"))
            for f in (fichas if isinstance(fichas, list) else [fichas]):
                sal, seg, avi = fabrica_entorno(f, carpeta, conservar="--conservar" in a)
                print(f"{sal}  {seg:.0f} s  avisos: {avi or 'ninguno'}")
    elif a[0] == "entorno-existente":
        for entorno in a[2:]:
            sal, seg = lamina_entorno(entorno, carpeta)
            print(f"{sal}  {seg:.0f} s")
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
