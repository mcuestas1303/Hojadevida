#!/usr/bin/env python3
"""Composición final de un short de acción de Tin & Tan: la capa fija del canal, igual en todos los videos.

Toma los fotogramas del motor de acción y les pone encima, en 2D, lo que llevan TODOS los videos del canal:
  - la firma del lápiz bumerán (apertura f0–f29 y cierre) con Tin y Tan de `palitos.py` (`efectos.lapiz_bumeran`) y la portada;
  - los cuadros de impacto, los invertidos, las radiales y el claro de la explosión (los fotogramas vienen de la línea de tiempo);
  - la capa de datos sobre tarjeta de papel y los subtítulos en español quemados en su franja.
Lo único propio de cada video está en `<proyecto>/codigo/video.py` (plantilla: `plantillas/video_de_accion.py`): textos de
portada y de datos, fecha del sello, dónde quedan el objeto y las caras en la portada. Aquí no se escribe nada de un video.
Sale del `componer.py` del short 4 (v5, pasó la puerta); comprobado que da los mismos píxeles con los datos del short 4.

Uso: python herramientas/componer_canal.py <proyecto> <carpeta de fotogramas del motor> [--video] [--solo 0,82,...] [--salida <carpeta>]
"""
import json
import math
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

import importlib.util

AQUI = Path(__file__).resolve().parent
PROY = Path(sys.argv[1]) if Path(sys.argv[1]).is_dir() else AQUI.parent / "proyectos" / sys.argv[1]
PROY = PROY.resolve()
sys.path.insert(0, str(AQUI))
_s = importlib.util.spec_from_file_location("video", PROY / "codigo" / "video.py")
V = importlib.util.module_from_spec(_s); _s.loader.exec_module(V)      # lo propio de este video
import efectos as fx  # noqa: E402
import palitos  # noqa: E402
from efectos import Capa, LienzoCapa  # noqa: E402

HORIZ = getattr(V, "FORMATO", "9x16") == "16x9"          # video largo: 1920×1080 (plantilla de ejemplo: el piloto TIN-EN-L-001)
FIRMA_EN_MOTOR = getattr(V, "FIRMA_EN_MOTOR", False)     # True: la firma del lápiz la dibuja el motor (FIRMA_LAPIZ_BUMERAN.md 4.4); aquí no se pone encima
W, H, FPS = (1920, 1080, 30) if HORIZ else (1080, 1920, 30)
VERSION = V.VERSION
TL = json.loads((PROY / "05_audio" / "linea_de_tiempo.json").read_text(encoding="utf-8"))
MED = {}                          # medidas del motor (dónde cae en el cuadro cada impacto y la explosión); las carga main()
N, K = TL["N"], TL["K"]
L = {f["id"]: f for f in TL["lineas"]}
# Estilo de la capa fija. Por defecto, el de la hoja clara (short 4). Un video con otra paleta declara ESTILO en su video.py.
E = dict(texto=(27, 27, 34), panel=(244, 241, 234), borde=(27, 27, 34), sombra=(27, 27, 34), acento=(255, 210, 31), texto_placa=None,
         claro=(255, 244, 184), sub_texto=None, sub_panel=None, sub_borde=None, radiales=None, n_radiales=26,
         claro_modo="estallido",      # «estallido» (forma plana opaca) o «mascara» (mancha clara con máscara circular y opacidad ≤ 0,45)
         subr_bajo=False,             # True: el subrayado va debajo de la letra (texto claro sobre fondo oscuro)
         portada_tarjeta=False,       # True: el texto de portada va sobre tarjeta opaca (cuando detrás hay pared y no cielo liso)
         negativo=None,               # (oscuro, claro) de la escena: los cuadros invertidos cambian uno por otro (si falta, tinta y papel de la hoja clara)
         mezcla_invertidos=0.55, radio_invertidos=300,     # el negativo no debe alcanzar a Tin ni a Tan
         largo_radiales=2600,         # hasta dónde llegan las líneas radiales, en px desde el centro
         firma_tinta="#1B1B22")
E.update(getattr(V, "ESTILO", {}))
TINTA, ACENTO, PANEL, CLARO = E["texto"], E["acento"], E["panel"], E["claro"]
ANCHO_BARRA = 430                 # largo de una barra de medida al 100 %
FECHA_SELLO = V.FECHA_SELLO      # fecha de la relectura del remate; se actualiza el día de publicar (dirección, D5)
BANDA = (876, 1052) if HORIZ else (1376, 1552)      # franja de subtítulos (v3: abajo; antes 905–1085, en mitad del cuadro)
DATOS_Y = (60, 330) if HORIZ else (380, 700)        # zona de la capa de datos
X0 = 100
SUB_TOPE = 1500 if HORIZ else 760                   # ancho máximo de un renglón de subtítulo
SUB_DESDE = 0 if FIRMA_EN_MOTOR else 30             # sin la portada 2D encima, el subtítulo puede entrar desde el primer fotograma
PORTADA_F = getattr(V, "PORTADA_F", (0, 30))        # con la firma en el motor: fotogramas en que se ve el texto de portada
PORTADA_Y = getattr(V, "PORTADA_Y", 396)

# ---------------------------------------------------------------- firma del lápiz bumerán y portada
SUELO, ALTO = 1651.0, 487.0
X_TAN, X_TIN = 0.24 * W, 0.75 * W
PORTADA_GEO = dict(R=ALTO / 5.53, x_tan=X_TAN, x_tin=X_TIN, suelo=SUELO, texto=(100, 400, 760, 700),
                   **getattr(V, "PORTADA_GEO", {}))             # objeto del tema y caras, medidos en el fotograma 0 del motor
DX_CUERPO = 0.5
GEO = None if FIRMA_EN_MOTOR else fx.geometria_firma(PORTADA_GEO, subir=0.0, dx_cuerpo=DX_CUERPO)


palitos.PALETA.update({"tinta": E["firma_tinta"]})     # la tinta de la paleta C, la misma de la pelea (antes la firma salía en tinta parda)


def plano_firma(placa, c):
    """Tin y Tan de la portada y el lápiz bumerán sobre la placa del motor (la tienda, entera o rota)."""
    est = fx.lapiz_bumeran(c, GEO)
    tan, tin = est["tan"], est["tin"]
    lz = LienzoCapa(W, H)
    palitos.dibujar(lz, "tan", X_TAN + DX_CUERPO * tan["dx"], SUELO, ALTO, pose=tan["pose"], expresion="curiosidad",
                    vista="perfil", mira=1, viento=tan["viento"], objeto=tan["objeto"], giro_objeto=tan["giro_objeto"],
                    cabeza_giro=tan["cabeza_giro"])
    palitos.dibujar(lz, "tin", X_TIN, SUELO + tin["dy"], ALTO, pose="parado", expresion="curiosidad", vista="perfil",
                    mira=-1, objeto=False, cabeza_giro=tin["cabeza_giro"])
    capas = [fx.capa_sombra_contacto(X_TAN, SUELO, 180), fx.capa_sombra_contacto(X_TIN, SUELO, 180),
             Capa(lz.resultado(), z=0.0, nombre="principal")] + fx.pintar_lapiz_volador(est, GEO)
    return fx.componer(capas, fx.Camara(), fondo=placa)


# ---------------------------------------------------------------- texto
def fuente(tam):
    return fx.fuente(int(round(tam)))


def ancho(s, tam):
    return fuente(tam).getlength(s, features=fx.RASGOS)


def ancho_seg(t, estilo, tam):
    """Ancho de un segmento; la barra de medida reserva siempre su largo final, para que la tarjeta no cambie al dibujarse."""
    if estilo.startswith("barra"):
        return 0.45 * tam + ANCHO_BARRA * float(estilo.split(":")[2])
    return ancho(t, tam)


@lru_cache(maxsize=256)
def bloque(renglones, semilla=7):
    """renglones: tupla de (tam, ((texto, estilo), ...)); estilo: '' tinta, 'placa' franja llena, 'subr' subrayado (40 %
    inferior, para nombres de marca), 'punt' subrayado a puntos (hipótesis), 'sello' recuadro de tinta, 'barra:ahora:final' barra de medida (fracciones del largo). Devuelve (imagen RGBA, cajas de cada renglón)."""
    rng = np.random.default_rng(semilla)
    m = 40
    anchos = [sum(ancho_seg(t, e, tam) for t, e in segs) for tam, segs in renglones]
    alto = sum(int(tam * 1.42) for tam, _ in renglones)
    img = Image.new("RGBA", (int(max(anchos)) + 2 * m, alto + 2 * m), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    y, cajas = m, []
    for (tam, segs), aw in zip(renglones, anchos):
        f = fuente(tam)
        asc = 0.74 * tam                       # altura de las mayúsculas de Inter Display
        base = y + int(tam * 1.02)
        x = float(m)
        for t, estilo in segs:
            w = ancho_seg(t, estilo, tam)
            if estilo.startswith("barra"):     # barra de medida suelta: ("", "barra:ahora:final"); sin eje ni marcas
                largo = max(6, ANCHO_BARRA * float(estilo.split(":")[1]))
                d.rounded_rectangle([x + 0.45 * tam, base - asc, x + 0.45 * tam + largo, base], radius=int(0.10 * tam), fill=ACENTO + (255,))
            j = lambda a: float(rng.uniform(-a, a))
            if estilo == "placa":
                cae = 0.035 * w * 0.5         # ≈ 2° de inclinación de trazo de mano
                p = [(x - 0.14 * tam + j(4), base - asc - 0.20 * tam + cae + j(3)), (x + w + 0.14 * tam + j(4), base - asc - 0.20 * tam - cae + j(3)),
                     (x + w + 0.18 * tam + j(4), base + 0.24 * tam - cae + j(3)), (x - 0.18 * tam + j(4), base + 0.24 * tam + cae + j(3))]
                d.polygon(p, fill=ACENTO + (255,))
            elif estilo == "subr" and E["subr_bajo"]:
                cae = 0.035 * w * 0.5
                p = [(x - 0.04 * tam + j(4), base + 0.07 * tam + cae + j(2)), (x + w + 0.05 * tam + j(4), base + 0.07 * tam - cae + j(2)),
                     (x + w + 0.02 * tam + j(4), base + 0.19 * tam - cae + j(2)), (x - 0.07 * tam + j(4), base + 0.19 * tam + cae + j(2))]
                d.polygon(p, fill=ACENTO + (255,))
            elif estilo == "subr":
                cae = 0.035 * w * 0.5
                p = [(x - 0.06 * tam + j(5), base - 0.36 * asc + cae + j(3)), (x + w + 0.08 * tam + j(5), base - 0.36 * asc - cae + j(3)),
                     (x + w + 0.03 * tam + j(5), base + 0.10 * tam - cae + j(3)), (x - 0.10 * tam + j(5), base + 0.10 * tam + cae + j(3))]
                d.polygon(p, fill=ACENTO + (255,))
            elif estilo == "punt":             # subrayado a puntos: lo que se nombra es una hipótesis, nadie lo ha visto (receta, rótulo de la Nube de Oort)
                rp, paso = 0.055 * tam, 0.26 * tam
                for i in range(int((w + 0.1 * tam) / paso) + 1):
                    cx, cy = x - 0.02 * tam + i * paso, base + 0.14 * tam + j(1.5)
                    d.ellipse([cx - rp, cy - rp, cx + rp, cy + rp], fill=ACENTO + (255,))
            elif estilo == "sello":
                d.rounded_rectangle([x - 0.3 * tam, base - asc - 0.28 * tam, x + w + 0.3 * tam, base + 0.3 * tam], radius=int(0.2 * tam),
                                    outline=E["borde"] + (255,), width=max(3, int(0.07 * tam)), fill=PANEL + (235,))
            x += w
        x = float(m)
        for t, estilo in segs:
            d.text((x, base), t, font=f, fill=((E["texto_placa"] or TINTA) if estilo == "placa" else TINTA) + (255,), anchor="ls", features=fx.RASGOS)
            x += ancho_seg(t, estilo, tam)
        cajas.append((m, base - asc, m + aw, base))
        y += int(tam * 1.42)
    return img, m, cajas


@lru_cache(maxsize=32)
def tarjeta(tam, m):
    """Tarjeta de papel opaca con borde de tinta, del tamaño del bloque de texto: el dato se lee igual sobre la pared, el
    humo o el fuego (tinta sobre #F4F1EA ≈ 15:1)."""
    img = Image.new("RGBA", tam, (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    a = 16
    d.rounded_rectangle([m - 30 + 7, m - a + 9, tam[0] - m + 30 + 7, tam[1] - m + a + 9], radius=20, fill=E["sombra"] + (255,))      # sombra dura de tinta, de viñeta
    d.rounded_rectangle([m - 30, m - a, tam[0] - m + 30, tam[1] - m + a], radius=20, fill=PANEL + (255,), outline=E["borde"] + (255,), width=5)
    return img


def pegar(base, img, x, y, esc=1.0, alfa=1.0):
    if alfa <= 0:
        return
    im = img
    if esc != 1.0:
        im = img.resize((max(1, int(img.width * esc)), max(1, int(img.height * esc))), Image.LANCZOS)
        y += (img.height - im.height) / 2
    if alfa < 1:
        im = im.copy()
        im.putalpha(im.getchannel("A").point(lambda v: int(v * alfa)))
    base.paste(im, (int(round(x)), int(round(y))), im)


def R(tam, *segs):
    return (tam, tuple((s if isinstance(s, tuple) else (s, "")) for s in segs))


# Capa de datos: (entra, sale, y del tope, renglones). Un dato a la vez; entra con golpe de 5 f, se asienta y no se mueve.
def datos():
    return V.datos(K, L, R, FECHA_SELLO)


DATOS = datos()
PORTADA_TXT = V.portada(R)


def capa_datos(base, f, medidas=None):
    for f0, f1, y, rens, nombre in DATOS:
        if not (f0 <= f < f1):
            continue
        if callable(rens):                     # renglones que cambian con el fotograma (una barra que se dibuja)
            rens = rens(f)
        img, m, cajas = bloque(rens)
        crece = nombre.startswith("tarjeta ") and nombre != "tarjeta 1"                     # la tarjeta que crece no vuelve a entrar
        sigue = nombre.startswith("tarjeta ") and any(d[0] == f1 and d[4].startswith("tarjeta ") for d in DATOS)   # ni sale si le sigue otra
        t = f - f0 if not crece else 9
        esc = 1.0 if t >= 5 else 0.86 + 0.14 * fx.eo(t / 5.0) + 0.05 * math.sin(math.pi * t / 5.0)
        alfa = min(1.0, (t + 1) / 2.0) * (min(1.0, (f1 - f) / 3.0) if not sigue else 1.0)
        pegar(base, tarjeta(img.size, m), X0 - m, y - m, esc, alfa)
        pegar(base, img, X0 - m, y - m, esc, alfa)
        if medidas is not None and t == 5:
            medidas.setdefault("datos", []).append({"dato": nombre, "entra": f0, "quieto_desde": f0 + 5, "sale": f1, "quieto_f": f1 - 3 - (f0 + 5),
                                                    "caja": [X0, y + int(cajas[0][1] - m), X0 + img.width - 2 * m, y + img.height - 2 * m]})


def partir(texto, tam, tope):
    """Uno o dos renglones equilibrados (sin palabra huérfana)."""
    if ancho(texto, tam) <= tope:
        return [texto]
    pal = texto.split(" ")                  # el espacio duro ( ) no se parte: «Redemption 2»
    cortes = [(max(ancho(" ".join(pal[:i]), tam), ancho(" ".join(pal[i:]), tam)), i) for i in range(1, len(pal))]
    _, i = min(cortes)
    return [" ".join(pal[:i]), " ".join(pal[i:])]


@lru_cache(maxsize=32)
def panel_subtitulo(texto):
    tam = 48 if HORIZ else 54
    ren = partir(texto, tam, SUB_TOPE)
    assert len(ren) <= 2 and max(ancho(r, tam) for r in ren) <= SUB_TOPE + 40, texto
    aw = max(ancho(r, tam) for r in ren)
    alto = int(len(ren) * tam * 1.3 + 34)
    assert alto <= BANDA[1] - BANDA[0], texto
    img = Image.new("RGBA", (int(aw) + 72, alto), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, img.width - 1, img.height - 1], radius=22, fill=(E["sub_panel"] or PANEL) + (255,), outline=(E["sub_borde"] or E["borde"]) + (255,), width=3)     # opaco: 15:1 sobre cualquier fondo
    for i, r in enumerate(ren):
        d.text((img.width / 2, 17 + int(tam * 1.02) + i * tam * 1.3), r, font=fuente(tam), fill=(E["sub_texto"] or TINTA) + (255,), anchor="ms", features=fx.RASGOS)
    return img


def subtitulos(base, f):
    ls = TL["lineas"]
    for i, l in enumerate(ls):
        sig = ls[i + 1]["f0"] if i + 1 < len(ls) else N
        a, b = max(l.get("sub_f0", l["f0"]), SUB_DESDE), min(l.get("sub_f1", l["f1"] + 4), K["cierre"], sig)      # sale cuando entra el siguiente: nunca dos a la vez
        if a <= f < b:
            img = panel_subtitulo(l["es"])
            pegar(base, img, *lugar_subtitulo(img))


def lugar_subtitulo(img):
    """En vertical, centrado en su franja. En 16:9, apoyado en el borde de abajo de la franja: los personajes vuelan justo encima."""
    return (W - img.width) / 2, (BANDA[1] - img.height) if HORIZ else (BANDA[0] + BANDA[1]) / 2 - img.height / 2


# ---------------------------------------------------------------- cuadros de impacto y explosión
@lru_cache(maxsize=4)
def lineas_radiales(cx, cy, n, dentro, semilla, fuera=2600):
    rng = np.random.default_rng(semilla)
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for i in range(n):
        a = i / n * 2 * math.pi + rng.uniform(-0.05, 0.05)
        r0 = dentro * rng.uniform(0.85, 1.35)
        w = rng.uniform(0.008, 0.028)
        p0 = (cx + math.cos(a) * r0, cy + math.sin(a) * r0)
        d.polygon([p0, (cx + math.cos(a - w) * fuera, cy + math.sin(a - w) * fuera), (cx + math.cos(a + w) * fuera, cy + math.sin(a + w) * fuera)], fill=(E["radiales"] or TINTA) + (255,))
    return img


@lru_cache(maxsize=4)
def estallido_claro(cx, cy, r, semilla):
    """Claro de la explosión: estallido plano de la paleta (#FFF4B8) con borde de tinta y escalón duro. Sin transparencia."""
    rng = np.random.default_rng(semilla)
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    n = 22
    pts = [(cx + math.cos(i / n * 2 * math.pi) * r * (1.0 if i % 2 else 0.74) * rng.uniform(0.92, 1.08), cy + math.sin(i / n * 2 * math.pi) * r * (1.0 if i % 2 else 0.74) * rng.uniform(0.92, 1.08)) for i in range(n)]
    d.polygon(pts, fill=CLARO + (255,))
    d.line(pts + [pts[0]], fill=E["borde"] + (255,), width=12, joint="curve")
    return img


def efectos_post(img, f):
    P = TL["post"]
    if f in P["impacto"]:
        k = P["impacto"].index(f)
        cx, cy = MED.get(V.IMPACTOS_PX[k // 2], (W // 2, H // 2))
        r = lineas_radiales(int(cx), int(cy), 30, 470, 11 + k // 2)
        img.paste(r, (0, 0), r)
    elif f in P["invertidos"]:                 # una sola vez, 2 f, con máscara circular y a media mezcla
        cx, cy = MED.get("explosion_px", (540, 700))
        m = fx.mascara_circulo(int(cx), int(cy), E["radio_invertidos"], suave=6.0)
        if E["negativo"]:
            a = np.asarray(img, dtype=np.float32)
            neg = np.clip(np.array(E["negativo"][0], dtype=np.float32) + np.array(E["negativo"][1], dtype=np.float32) - a, 0, 255)
            mm = (m * E["mezcla_invertidos"])[:, :, None]
            img = Image.fromarray(np.clip(a * (1 - mm) + neg * mm + 0.5, 0, 255).astype(np.uint8))
        else:
            img = fx.negativo_paleta(img, mascara=m, mezcla=E["mezcla_invertidos"])
    elif f in P["radiales"]:
        cx, cy = MED.get("radiales_px", (540, 760))
        r = lineas_radiales(int(cx), int(cy), E["n_radiales"], 520 if E["n_radiales"] > 12 else 150, 31 + (f - P["radiales"][0]) // 2, E["largo_radiales"])
        img.paste(r, (0, 0), r)
    elif f in P["claro"]:                      # estallido plano de la paleta, ≤ 30 % del cuadro, 4 f; nunca blanco pleno
        cx, cy = MED.get("claro_px", (540, 740))
        k = f - P["claro"][0]
        if E["claro_modo"] == "mascara":       # mancha clara con máscara circular (≤ 30 % del cuadro) y opacidad ≤ 0,45; nunca a pantalla completa
            m = fx.mascara_circulo(int(cx), int(cy), 360 + 30 * k, suave=30.0) * (0.45 * (1 - k / (len(P["claro"]) + 1)))
            a = np.asarray(img, dtype=np.float32)
            return Image.fromarray(np.clip(a * (1 - m[:, :, None]) + np.array(CLARO, dtype=np.float32) * m[:, :, None] + 0.5, 0, 255).astype(np.uint8))
        e = estallido_claro(int(cx), int(cy), 330 + 40 * k, 5 + k // 2)
        img.paste(e, (0, 0), e)
    return img


def fotograma(carpeta, f, medidas=None):
    img = Image.open(carpeta / f"f_{f:04d}.jpg").convert("RGB")
    if f in getattr(V, "CORTES_SUAVES", ()) and f > 0:     # corte con un fotograma de mezcla: parte en dos un salto de luz de pantalla completa
        img = Image.blend(Image.open(carpeta / f"f_{f - 1:04d}.jpg").convert("RGB"), img, 0.5)
    if FIRMA_EN_MOTOR:                                     # la firma ya viene en los fotogramas: solo texto de portada, datos y subtítulos
        img = efectos_post(img, f)
        if PORTADA_F[0] <= f < PORTADA_F[1]:
            bl, m, _ = bloque(PORTADA_TXT, 3)
            alfa = min(1.0, (f - PORTADA_F[0] + 1) / 2.0, (PORTADA_F[1] - f) / 3.0)
            pegar(img, tarjeta(bl.size, m), X0 - m, PORTADA_Y - m, 1.0, alfa)
            pegar(img, bl, X0 - m, PORTADA_Y - m, 1.0, alfa)
        capa_datos(img, f, medidas)
        subtitulos(img, f)
        return img
    firma = f < 30 or f >= K["cierre"]
    borra = (40, 110, 50)[f - (K["cierre"] - 2)] if K["cierre"] - 2 <= f <= K["cierre"] else 0     # el borrón de 3 f de la firma
    if firma:
        img = plano_firma(img, f if f < 30 else f - N).convert("RGB")
        if borra:
            img = fx.borron(img, borra)        # v3: se emborrona la escena, nunca el texto
        bl, m, _ = bloque(PORTADA_TXT, 3)
        if E["portada_tarjeta"]:
            pegar(img, tarjeta(bl.size, m), X0 - m, 396 - m)
        pegar(img, bl, X0 - m, 396 - m)
    else:
        img = efectos_post(img, f)
        if borra:
            img = fx.borron(img, borra)
        capa_datos(img, f, medidas)
        subtitulos(img, f)
    return img


def main():
    carpeta = Path(sys.argv[2])
    ev = carpeta.parent / "eventos.json"
    if ev.is_file():
        MED.update({k: v for k, v in json.loads(ev.read_text())["medidas"].items() if k.endswith("_px")})
        if getattr(V, "PICO_PX", None) in MED:                 # una sola medida del motor para los tres efectos del pico
            for k in ("explosion_px", "radiales_px", "claro_px"):
                MED.setdefault(k, MED[V.PICO_PX])
    solo = None
    if "--solo" in sys.argv:
        solo = [int(x) for x in sys.argv[sys.argv.index("--solo") + 1].split(",")]
    salida = Path(sys.argv[sys.argv.index("--salida") + 1]) if "--salida" in sys.argv else PROY / "06_final"
    (salida / "fotogramas").mkdir(parents=True, exist_ok=True)
    medidas = {"firma": {"pasa": True, "despejes_px": None, "nota": "la firma la dibuja el motor"} if FIRMA_EN_MOTOR else fx.comprobar_firma(GEO, N), "portada": PORTADA_GEO, "fecha_sello": FECHA_SELLO}
    if "--video" in sys.argv:
        mp4 = salida / f"{V.NOMBRE}_{VERSION}_sin_audio.mp4"
        ff = subprocess.Popen(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                               "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "15", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(mp4)], stdin=subprocess.PIPE)
        lum = []
        for f in range(N):
            img = fotograma(carpeta, f, medidas)
            lum.append(fx.luminosidad(img))
            if f == getattr(V, "MINIATURA_F", 0):
                img.save(salida / "miniatura.png")
            if f % 6 == 0 or f in TL["post"]["impacto"] + TL["post"]["invertidos"] + TL["post"]["claro"]:
                img.resize((W // 2, H // 2), Image.LANCZOS).save(salida / "fotogramas" / f"f_{f:04d}.jpg", quality=88)
            ff.stdin.write(img.tobytes())
            if f % 100 == 0:
                print("fotograma", f, flush=True)
        ff.stdin.close(); ff.wait()
        mezcla = PROY / "05_audio" / "mezcla_final.wav"          # si ya está la mezcla (sonido_canal.py), deja también el video con audio
        if mezcla.is_file():
            subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(mp4), "-i", str(mezcla), "-c:v", "copy", "-c:a", "aac", "-b:a", "256k",
                            "-ar", "48000", "-movflags", "+faststart", str(salida / f"{V.NOMBRE}_{VERSION}.mp4")], check=True)
        medidas["destellos"] = fx.comprobar_destellos(lum, estricto=False)
        (PROY / "07_revision").mkdir(exist_ok=True)
        (PROY / "07_revision" / "medidas_composicion.json").write_text(json.dumps(medidas, indent=1, ensure_ascii=False, default=str) + "\n", encoding="utf-8")
        print("destellos:", {k: v for k, v in medidas["destellos"].items() if k != "limites"})
        print("firma:", medidas["firma"])
    else:
        for f in (solo or range(N)):
            fotograma(carpeta, f, medidas).save(salida / "fotogramas" / f"p_{f:04d}.jpg", quality=90)
        print("firma:", medidas["firma"]["pasa"], medidas["firma"]["despejes_px"])


if __name__ == "__main__":
    main()
