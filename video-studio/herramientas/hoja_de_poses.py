"""Dibuja la hoja de un grupo del banco de poses (bancos/pose/<grupo>.json) desde los mismos datos que lee el motor.

    python herramientas/hoja_de_poses.py <carpeta_de_salida> [grupo ...]      (sin grupos: todos)
    python herramientas/hoja_de_poses.py <carpeta_de_salida> --piloto-v2      (hojas de las poses de emoción del piloto v2)

Trae a Python la geometría de motor_de_accion/esqueleto2.js (columna en curva, cadera y hombros girados, largo de
miembro, manos y pies) y usa la cabeza, la bufanda y la paleta de palitos.py. De perfil, como el motor. 0 créditos.
Cada celda lleva la figura grande y, abajo a la derecha, la misma a 90 px de alto (tamaño de teléfono).
No hace: `apl` (aplastarse) ni el estirar conservando el área (`est` solo alarga); la bufanda no gira con el torso.
"""
import json
import math
import random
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
CARAS_NUEVAS = {"parpadeo": {"ojos": "cerrados_suave", "cejas": (0, 0, 0), "boca": "sonrisa", "rubor": True},
                "sorpresa_suave": {"ojos": "grandes", "cejas": (-0.14, -0.14, 0), "boca": "suave", "rubor": False},
                "suspenso": {"ojos": "grandes", "cejas": (-0.1, -0.1, 0.18), "boca": "plana", "rubor": False},
                "calma": {"ojos": "punto", "cejas": (-0.03, -0.03, 0), "boca": "suave", "rubor": True}}
# el rival (ficha de la Duda): más alto y de línea más gruesa; su cabeza aquí es de referencia, la oficial es la del motor
PR_RIVAL = dict(cuello=0.18, torso=1.9, brazo=0.95, ante=0.9, muslo=1.05, pierna=1.0, g=0.19, mano=0.13, pie=(0.26, 0.12), sube=1.0, cabeza=1.3)
P.PALETA["lapiz2"] = "#8F8779"                                   # la segunda pasada del trazo de cuaderno: tinta al 50 % sobre la hoja
P.PALETA["gris_moneda"] = "#D9D6CF"


def esqueleto(pose, mira, PR=PR):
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


def figura(lz, pid, pose, cara, cx, base, R, mira=1, trazo="tinta", lapiz="_", objeto=None):
    """Dibuja la pose con el punto más bajo en `base` y el centro horizontal en `cx`; R = px por radio del motor.
    trazo «cuaderno»: línea al 82 % y una segunda pasada corrida, más clara (la técnica de después del cruce)."""
    if trazo == "cuaderno":
        _figura(lz, pid, pose, cara, cx, base, R, mira, 0.82, "lapiz2", (0.045, 0.03), lapiz, None)
        return _figura(lz, pid, pose, cara, cx, base, R, mira, 0.82, "tinta", (0, 0), lapiz, objeto)
    return _figura(lz, pid, pose, cara, cx, base, R, mira, 1, "tinta", (0, 0), lapiz, objeto)


def _madeja(pl, c, r, mira, tinta, g):
    az = random.Random(7)
    for k in range(7):
        rx, ry, a0, dx, dy = r * az.uniform(.62, 1), r * az.uniform(.55, .92), az.uniform(0, 3.14), r * az.uniform(-.14, .14), r * az.uniform(-.12, .12)
        pl.linea([(c[0] + dx + rx * math.cos(i / 24 * 6.2832) * math.cos(a0) - ry * math.sin(i / 24 * 6.2832) * math.sin(a0),
                   c[1] + dy + rx * math.cos(i / 24 * 6.2832) * math.sin(a0) + ry * math.sin(i / 24 * 6.2832) * math.cos(a0)) for i in range(25)], ancho=g * 0.8, tinta=tinta)
    pl.linea([(c[0] + r * .3 * math.cos(a) * 1.0, c[1] - r * 1.38 + r * .3 * math.sin(a)) for a in [math.radians(x) for x in range(150, 421, 15)]]
             + [(c[0] + r * .05, c[1] - r * 1.0)], ancho=g * 0.8, tinta=tinta)                                # el rizo de pregunta, sin punto
    if tinta == "tinta":
        for ox in (.25, .62):
            pl.elipse(c[0] + mira * r * ox, c[1] - r * .05, r * .13, r * .19, relleno="papel", contorno=None)


def _figura(lz, pid, pose, cara, cx, base, R, mira, gk, tinta, corr, lapiz, objeto):
    PR = PR_RIVAL if pid == "duda" else globals()["PR"]
    PR = {**PR, "g": PR["g"] * gk}
    e, p = esqueleto(pose, mira, PR)
    solo_cuerpo = tinta != "tinta"
    ox, oy = cx - (e["x"][0] + e["x"][1]) / 2 * R + corr[0] * R, base - e["bajo"] * R + corr[1] * R
    pl = P.Pluma(lz, ox, oy, R)

    def miembro(k):
        pl.linea([e["bases"][k], e[k][0], e[k][1]], ancho=PR["g"], tinta=tinta)
        q = e[k][1]
        if k[0] == "a":
            if p["mano"].get(k) == "abierta":
                c = e[k][0]; n = math.hypot(q[0] - c[0], q[1] - c[1]) or 1; u = ((q[0] - c[0]) / n, (q[1] - c[1]) / n); v = (-u[1], u[0])
                pl.circulo(q[0], q[1], PR["mano"] * 0.9, relleno=tinta, contorno=None)
                for s in (-1, 0, 1):
                    pl.linea([q, (q[0] + u[0] * 0.3 + v[0] * 0.13 * s, q[1] + u[1] * 0.3 + v[1] * 0.13 * s)], ancho=PR["g"] * 0.6, tinta=tinta)
            else:
                pl.circulo(q[0], q[1], PR["mano"] * 1.35, relleno=tinta, contorno=None)
        else:
            a = math.radians(p["pie"].get(k, 0)) * mira
            d = mira * PR["pie"][0] * 0.6
            pts = [(q[0] + (d + PR["pie"][0] * math.cos(t)) * math.cos(a) - PR["pie"][1] * math.sin(t) * math.sin(a),
                    q[1] + (d + PR["pie"][0] * math.cos(t)) * math.sin(a) + PR["pie"][1] * math.sin(t) * math.cos(a))
                   for t in [i * math.pi / 8 for i in range(16)]]
            pl.poligono(pts, relleno=tinta, contorno=None)

    for k in ("lB", "aB"):
        miembro(k)
    a, m, b = e["cadera"], e["medio"], e["cuello"]
    kx, ky = 2 * m[0] - (a[0] + b[0]) / 2, 2 * m[1] - (a[1] + b[1]) / 2
    pl.linea([((1 - t) ** 2 * a[0] + 2 * t * (1 - t) * kx + t * t * b[0], (1 - t) ** 2 * a[1] + 2 * t * (1 - t) * ky + t * t * b[1])
              for t in [i / 12 for i in range(13)]], ancho=PR["g"], tinta=tinta)
    for par in (("lB", "lF"), ("aB", "aF")):
        if e["bases"][par[0]][0] != e["bases"][par[1]][0]:
            pl.linea([e["bases"][par[0]], e["bases"][par[1]]], ancho=PR["g"], tinta=tinta)
    if pid == "duda":
        _madeja(pl, e["cabeza"], PR["cabeza"], mira, tinta, PR["g"])
        for k in ("lF", "aF"):
            miembro(k)
        return (e["bajo"] - e["alto"]) * R
    if solo_cuerpo:
        for k in ("lF", "aF"):
            miembro(k)
        return 0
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
    if objeto and objeto.get("id") == "moneda":                 # la moneda, de canto tres cuartos sobre la palma
        q, d = e[objeto["en"]][1], objeto["diametro_R"] / 2
        pl.elipse(q[0] + mira * 0.12, q[1] - 0.2, d, d * 0.42, relleno="gris_moneda", contorno="tinta", ancho=0.05)
        pl.elipse(q[0] + mira * 0.12, q[1] - 0.2, d * 0.5, d * 0.2, relleno=None, contorno="tinta", ancho=0.03)
    mano_lapiz = ("aF" if pid == "tin" else None) if lapiz == "_" else lapiz
    if mano_lapiz:                                               # el lápiz, siguiendo al antebrazo de la mano que lo lleva
        q, c = e[mano_lapiz][1], e[mano_lapiz][0]
        an = math.atan2(q[1] - c[1], q[0] - c[0]) - mira * 1.15
        u = (math.cos(an), math.sin(an)); L = 0.95
        pl.linea([(q[0] - u[0] * 0.5 * L, q[1] - u[1] * 0.5 * L), (q[0] + u[0] * 0.62 * L, q[1] + u[1] * 0.62 * L)], ancho=0.26)
        pl.linea([(q[0] - u[0] * 0.42 * L, q[1] - u[1] * 0.42 * L), (q[0] + u[0] * 0.5 * L, q[1] + u[1] * 0.5 * L)], ancho=0.16, tinta="mostaza")
        pl.linea([(q[0] - u[0] * 0.46 * L, q[1] - u[1] * 0.46 * L), (q[0] - u[0] * 0.38 * L, q[1] - u[1] * 0.38 * L)], ancho=0.16, tinta="tomate")
    return (e["bajo"] - e["alto"]) * R


def alto_en_R(pose, pid="tin"):
    e, _ = esqueleto(pose, 1, PR_RIVAL if pid == "duda" else PR)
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


def hoja_libre(celdas, titulo, ruta, trazo="tinta", minis=(90,), cols=4):
    """celdas: (pid, entrada). Cada celda: figura grande y, a la derecha, la misma a cada alto de `minis` (px de un cuadro de 1080)."""
    cols = min(len(celdas), cols)
    filas = (len(celdas) + cols - 1) // cols
    cw, ch = 640, 640
    lz = P.Lienzo(cols * cw, 110 + filas * ch)
    P.titulo(lz, titulo, 40, 30, tam=38)
    for i, (pid, x) in enumerate(celdas):
        x0, y0 = (i % cols) * cw, 110 + (i // cols) * ch
        h, w = alto_en_R(x["pose"], pid)
        kw = dict(trazo=trazo, lapiz=x.get("lapiz", "_"), objeto=x.get("objeto"))
        figura(lz, pid, x["pose"], x["cara"] or "feliz", x0 + 230, y0 + 500, min(420 / h, 400 / w, 70), **kw)
        base = y0 + 500
        for m in minis:                                           # el alto se mide contra el personaje de pie (≈ 6,2 R)
            figura(lz, pid, x["pose"], x["cara"] or "feliz", x0 + cw - 90, base, m / 6.2, **kw)
            base -= int(m * h / 6.2) + 26
        P.etiqueta(lz, x["id"], x0 + 250, y0 + 520)
        P.etiqueta(lz, f"{pid} · cara: {x['cara'] or 'sin cara'}", x0 + 250, y0 + 556)
    lz.guardar(ruta)
    print(ruta)


def piloto_v2(sal):
    lee = lambda g: {x["id"]: x for x in json.loads((BANCO / f"{g}.json").read_text(encoding="utf-8"))}
    E, L, V = lee("emociones"), lee("lanzamiento"), lee("rival")
    celdas = lambda ids, src: [(pid, src[i]) for i in ids for pid in src[i]["para"]]
    hoja_libre(celdas(["GES-tan-E09-3", "GES-tin-E09-3", "POS-E02-carga", "GES-tin-E02-4", "GES-tin-E02-4b"], E),
               "Piloto v2 · E09 curiosidad y E02 entusiasmo (borrador)", sal / "hoja_e09_e02.jpg", minis=(150,))
    hoja_libre(celdas(["POS-E08-carga", "GES-tan-E08-4", "GES-tin-E08-4", "POS-E04-aire", "GES-tin-E04-4"], E),
               "Piloto v2 · E08 triunfo y E04 sorpresa (borrador)", sal / "hoja_e08_e04.jpg", minis=(150,))
    hoja_libre(celdas(["GES-tin-E14-2", "GES-tin-E14-2-levanta"], E) + [("tin", V["POS-recibe-empuje-vuelo"])],
               "Piloto v2 · E14 suspenso en vuelo y Tin empujado (borrador)", sal / "hoja_e14_vuelo.jpg", minis=(216,))
    remate = celdas(["GES-tan-E10-3", "GES-tan-E10-3b", "GES-tin-E05-5", "GES-tan-E05-5", "GES-tin-E31-3", "GES-tan-E31-3"], E) \
        + celdas(["POS-lanza-abierto-carga", "POS-lanza-abierto-suelta", "POS-sigue-lapiz"], L)
    hoja_libre(remate, "Piloto v2 · tramos 10 a 13 en trazo de cuaderno: a 52 %, 18 % y 15 % del alto (borrador)",
               sal / "hoja_remate_cuaderno.jpg", trazo="cuaderno", minis=(194, 162))
    hoja_libre([("duda", V[i]) for i in ("POS-rival-empuja-vuelo-carga", "POS-rival-empuja-vuelo", "POS-rival-encogido")],
               "Piloto v2 · el rival: empuje en vuelo y encogido (cabeza de referencia)", sal / "hoja_rival.jpg", minis=(150,))
    # escalones del rival junto a Tin, en trazo de cuaderno
    esc = json.loads((BANCO / "rival_escalones.json").read_text(encoding="utf-8"))["escalones"]
    guardia = {"t": 6, "c": 0, "aF": [30, 100], "aB": [20, 90], "lF": [18, 4], "lB": [-18, -8]}
    lz = P.Lienzo(1900, 760)
    P.titulo(lz, "Escalones del rival junto a Tin: 1,25 · 1,4 · 1,5 y pequeño tras el remate (cabeza de referencia)", 40, 30, tam=34)
    R = 46
    for i, s in enumerate(esc):
        x = 240 + i * 440
        pose = V["POS-rival-encogido"]["pose"] if s["veces"] < 1 else guardia
        figura(lz, "tin", json.loads((BANCO / "espera.json").read_text(encoding="utf-8"))[0]["pose"], "feliz", x - 110, 640, R, trazo="cuaderno")
        hR, _ = alto_en_R(guardia, "duda")
        figura(lz, "duda", pose, None, x + 110, 640, R * 6.2 * s["veces"] / hR if s["veces"] >= 1 else R * 6.2 * s["veces"] / alto_en_R(pose, "duda")[0], mira=-1, trazo="cuaderno")
        P.etiqueta(lz, f"{s['id']} · {s['veces']}", x, 668)
    lz.guardar(sal / "hoja_rival_escalones.jpg")
    print(sal / "hoja_rival_escalones.jpg")


def main():
    P.EXPRESIONES.update(CARAS_NUEVAS)
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sal = Path(sys.argv[1]); sal.mkdir(parents=True, exist_ok=True)
    if "--piloto-v2" in sys.argv:
        return piloto_v2(sal)
    grupos = sys.argv[2:] or sorted(f.stem for f in BANCO.glob("*.json"))
    for g in grupos:
        for pid in ("tin", "tan"):
            hoja(g, pid, sal / f"hoja_{g}_{pid}.jpg")
            print(sal / f"hoja_{g}_{pid}.jpg")
    hoja_parpadeo(sal / "hoja_parpadeo.jpg")


if __name__ == "__main__":
    main()
