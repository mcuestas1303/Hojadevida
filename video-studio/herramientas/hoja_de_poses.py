"""Dibuja la hoja de un grupo del banco de poses (bancos/pose/<grupo>.json) desde los mismos datos que lee el motor.

    python herramientas/hoja_de_poses.py <carpeta_de_salida> [grupo ...]      (sin grupos: todos)

Trae a Python la geometría de motor_de_accion/esqueleto2.js (columna en curva, cadera y hombros girados, largo de
miembro, manos y pies) y usa la cabeza, la bufanda y la paleta de palitos.py. De perfil, como el motor. 0 créditos.
Cada celda lleva la figura grande y, abajo a la derecha, la misma a 90 px de alto (tamaño de teléfono).
No hace: `apl` (aplastarse) ni el estirar conservando el área (`est` solo alarga); la bufanda no gira con el torso.
"""
import json
import math
import sys
from pathlib import Path

from PIL import Image

import palitos as P

RAIZ = Path(__file__).resolve().parent.parent
BANCO = RAIZ / "bancos" / "pose"
# las de escena.html (PROP), en radios de cabeza del motor; la cabeza del motor mide 1,16 R
PR = dict(cuello=0.18, torso=1.45, brazo=0.78, ante=0.72, muslo=0.85, pierna=0.80, g=0.125, mano=0.11, pie=(0.22, 0.10), sube=0.9, cabeza=1.16)
NEUTRO = dict(t=0, c=0, col=0, cad=0, hom=0, est=1, lar={}, mano={}, pie={})
ANCHO_CADERA, ANCHO_HOMBRO = 0.2, 0.26
# caras que todavía no están en palitos.EXPRESIONES (se suman aquí hasta que el dueño vea la hoja)
CARAS_NUEVAS = {"parpadeo": {"ojos": "cerrados_suave", "cejas": (0, 0, 0), "boca": "sonrisa", "rubor": True}}


def esqueleto(pose, mira):
    p = {**NEUTRO, **pose}
    est = p["est"]
    pt = lambda o, a, l: (o[0] + mira * math.sin(math.radians(a)) * l, o[1] + math.cos(math.radians(a)) * l)
    cadera = (0.0, 0.0)
    medio = pt(cadera, 180 - (p["t"] - p["col"] / 2), PR["torso"] * est / 2)
    arriba = 180 - (p["t"] + p["col"] / 2)
    cuello = pt(medio, arriba, PR["torso"] * est / 2)
    hombro = pt(medio, arriba, PR["torso"] * est / 2 - 0.22)
    cabeza = pt(cuello, arriba, PR["cuello"] + PR["sube"])
    dc = mira * math.sin(math.radians(p["cad"])) * ANCHO_CADERA
    dh = mira * math.sin(math.radians(p["hom"])) * ANCHO_HOMBRO
    bases = {"aF": (hombro[0] + dh, hombro[1]), "aB": (hombro[0] - dh, hombro[1]), "lF": (dc, 0.0), "lB": (-dc, 0.0)}
    e = dict(cadera=cadera, medio=medio, cuello=cuello, cabeza=cabeza, bases=bases, giro=(p["t"] + p["col"] / 2) * 0.6 + p["c"])
    for k in bases:
        brazo, L = k[0] == "a", p["lar"].get(k, 1)
        a = pt(bases[k], p[k][0], (PR["brazo"] if brazo else PR["muslo"]) * L)
        e[k] = (a, pt(a, p[k][1], (PR["ante"] if brazo else PR["pierna"]) * L))
    pts = [e["lF"][1], e["lB"][1], e["aF"][1], e["aB"][1]]
    e["bajo"] = max(max(q[1] for q in pts[:2]) + PR["pie"][1], max(q[1] for q in pts[2:]) + PR["mano"], cabeza[1] + PR["cabeza"])
    e["alto"] = min(cabeza[1] - PR["cabeza"] - 0.3, min(q[1] for q in pts))
    e["x"] = (min([cabeza[0] - PR["cabeza"]] + [q[0] for q in pts]), max([cabeza[0] + PR["cabeza"]] + [q[0] for q in pts]))
    return e, p


def figura(lz, pid, pose, cara, cx, base, R, mira=1):
    """Dibuja la pose con el punto más bajo en `base` y el centro horizontal en `cx`; R = px por radio del motor."""
    e, p = esqueleto(pose, mira)
    ox, oy = cx - (e["x"][0] + e["x"][1]) / 2 * R, base - e["bajo"] * R
    pl = P.Pluma(lz, ox, oy, R)

    def miembro(k):
        pl.linea([e["bases"][k], e[k][0], e[k][1]], ancho=PR["g"])
        q = e[k][1]
        if k[0] == "a":
            if p["mano"].get(k) == "abierta":
                c = e[k][0]; n = math.hypot(q[0] - c[0], q[1] - c[1]) or 1; u = ((q[0] - c[0]) / n, (q[1] - c[1]) / n); v = (-u[1], u[0])
                pl.circulo(q[0], q[1], PR["mano"] * 0.9, relleno="tinta", contorno=None)
                for s in (-1, 0, 1):
                    pl.linea([q, (q[0] + u[0] * 0.3 + v[0] * 0.13 * s, q[1] + u[1] * 0.3 + v[1] * 0.13 * s)], ancho=PR["g"] * 0.6)
            else:
                pl.circulo(q[0], q[1], PR["mano"] * 1.35, relleno="tinta", contorno=None)
        else:
            a = math.radians(p["pie"].get(k, 0)) * mira
            d = mira * PR["pie"][0] * 0.6
            pts = [(q[0] + (d + PR["pie"][0] * math.cos(t)) * math.cos(a) - PR["pie"][1] * math.sin(t) * math.sin(a),
                    q[1] + (d + PR["pie"][0] * math.cos(t)) * math.sin(a) + PR["pie"][1] * math.sin(t) * math.cos(a))
                   for t in [i * math.pi / 8 for i in range(16)]]
            pl.poligono(pts, relleno="tinta", contorno=None)

    for k in ("lB", "aB"):
        miembro(k)
    a, m, b = e["cadera"], e["medio"], e["cuello"]
    kx, ky = 2 * m[0] - (a[0] + b[0]) / 2, 2 * m[1] - (a[1] + b[1]) / 2
    pl.linea([((1 - t) ** 2 * a[0] + 2 * t * (1 - t) * kx + t * t * b[0], (1 - t) ** 2 * a[1] + 2 * t * (1 - t) * ky + t * t * b[1])
              for t in [i / 12 for i in range(13)]], ancho=PR["g"])
    for par in (("lB", "lF"), ("aB", "aF")):
        if e["bases"][par[0]][0] != e["bases"][par[1]][0]:
            pl.linea([e["bases"][par[0]], e["bases"][par[1]]], ancho=PR["g"])
    if "bufanda" in P.PERSONAJES[pid]["accesorios"]:
        P.bufanda(P.Pluma(lz, ox + b[0] * R, oy + b[1] * R, R * PR["cabeza"]), "perfil", mira, -0.05, 0.0)
    rc = R * PR["cabeza"]
    medio = int(math.ceil(2.2 * rc))
    capa = P._Capa(2 * medio * P.SS)
    P.cabeza(capa, pid, medio, medio, rc, cara, "perfil", mira)
    girada = capa.img.rotate(-e["giro"] * mira, resample=Image.BICUBIC, center=(medio * P.SS, medio * P.SS))
    lz.img.paste(girada, (int(round((ox + e["cabeza"][0] * R - medio) * P.SS)), int(round((oy + e["cabeza"][1] * R - medio) * P.SS))), girada)
    for k in ("lF", "aF"):
        miembro(k)
    if pid == "tin":                                             # el lápiz, en la mano de delante, siguiendo al antebrazo
        q, c = e["aF"][1], e["aF"][0]
        an = math.atan2(q[1] - c[1], q[0] - c[0]) - mira * 1.15
        u = (math.cos(an), math.sin(an)); L = 0.95
        pl.linea([(q[0] - u[0] * 0.5 * L, q[1] - u[1] * 0.5 * L), (q[0] + u[0] * 0.62 * L, q[1] + u[1] * 0.62 * L)], ancho=0.26)
        pl.linea([(q[0] - u[0] * 0.42 * L, q[1] - u[1] * 0.42 * L), (q[0] + u[0] * 0.5 * L, q[1] + u[1] * 0.5 * L)], ancho=0.16, tinta="mostaza")
        pl.linea([(q[0] - u[0] * 0.46 * L, q[1] - u[1] * 0.46 * L), (q[0] - u[0] * 0.38 * L, q[1] - u[1] * 0.38 * L)], ancho=0.16, tinta="tomate")
    return (e["bajo"] - e["alto"]) * R


def alto_en_R(pose):
    e, _ = esqueleto(pose, 1)
    return e["bajo"] - e["alto"], e["x"][1] - e["x"][0]


def hoja(grupo, pid, ruta):
    entradas = [x for x in json.loads((BANCO / f"{grupo}.json").read_text(encoding="utf-8")) if x["pose"] and pid in x["para"]]
    cols = min(len(entradas), 3)
    filas = (len(entradas) + cols - 1) // cols
    cw, ch = 640, 620
    lz = P.Lienzo(cols * cw, 110 + filas * ch)
    P.titulo(lz, f"{P.PERSONAJES[pid]['nombre']} · {grupo} (banco de poses, borrador)", 40, 30, tam=40)
    for i, x in enumerate(entradas):
        cx, y0 = (i % cols) * cw + cw // 2 - 50, 110 + (i // cols) * ch
        h, w = alto_en_R(x["pose"])
        R = min(430 / h, 470 / w, 70)
        figura(lz, pid, x["pose"], x["cara"], cx, y0 + 500, R)
        figura(lz, pid, x["pose"], x["cara"], (i % cols) * cw + cw - 80, y0 + 500, min(90 / h, 130 / w))
        P.etiqueta(lz, x["id"], cx, y0 + 520)
        P.etiqueta(lz, f"cara: {x['cara']}", cx, y0 + 556)
    lz.guardar(ruta)


def hoja_parpadeo(ruta):
    lz = P.Lienzo(1280, 520)
    P.titulo(lz, "Parpadeo (cara nueva, borrador): grande y a tamaño de teléfono", 40, 30, tam=36)
    for i, (pid, cara) in enumerate([(a, b) for a in ("tin", "tan") for b in ("feliz", "parpadeo")]):
        x = 170 + i * 310
        P.cabeza(lz, pid, x, 270, 110, cara, "perfil", 1)
        P.cabeza(lz, pid, x + 150, 340, 17, cara, "perfil", 1)          # la cabeza de una figura de 90 px de alto
        P.etiqueta(lz, f"{pid} · {cara}", x, 440)
    lz.guardar(ruta)


def main():
    P.EXPRESIONES.update(CARAS_NUEVAS)
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sal = Path(sys.argv[1]); sal.mkdir(parents=True, exist_ok=True)
    grupos = sys.argv[2:] or sorted(f.stem for f in BANCO.glob("*.json"))
    for g in grupos:
        for pid in ("tin", "tan"):
            hoja(g, pid, sal / f"hoja_{g}_{pid}.jpg")
            print(sal / f"hoja_{g}_{pid}.jpg")
    hoja_parpadeo(sal / "hoja_parpadeo.jpg")


if __name__ == "__main__":
    main()
