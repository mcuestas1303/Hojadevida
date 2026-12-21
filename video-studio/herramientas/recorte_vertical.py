#!/usr/bin/env python3
"""Short vertical desde un video largo ya pintado, sin repintar: ventana cuadrada que sigue a los personajes, franja de texto
arriba y subtítulos abajo. Gratis. Parte de los fotogramas SIN subtítulos y de `pistas.json` (dónde está cada personaje).

  python herramientas/recorte_vertical.py <plan.json> [--muestra k1,k2,…]     (--muestra: solo esos fotogramas del Short, en una hoja)

plan.json: {"largo": "<carpeta con fotogramas/ y pistas.json>", "lista": "<lista de unir_tramos del largo>",
  "proyecto_largo": "…", "proyecto": "<del Short: aquí quedan sus tiempos y su voz>", "trabajo": "<carpeta de trabajo>",
  "gancho": ["renglón", …], "clave": "palabra en mostaza", "fondo": "#…", "texto": "#…",
  "bloques": [{"desde": 330, "hasta": 495, "lineas": [3]}, …] (opcional en cada uno: "arriba" y "clave" cambian la franja; "largo", otra
  carpeta con la misma cuenta de fotogramas; "ancho", lado de la ventana en px, fijo o [[fotograma, px], …] para un
  acercamiento suave: hasta 1080 es cuadrada, más de 1080 se achica; `pistas.json` tiene que ser de ESA pintura, sin cámara de edición encima; "corre", px a la derecha; "fondo" y "texto";
  "cifras": [[455, "≈ 200 m"], …] renglón chico bajo el gancho desde ese fotograma del largo; null lo apaga; "chico": renglón chico fijo;
  "funde": fotogramas que se mezclan con el final del bloque anterior, para que un cambio de oscuro a claro no sea un golpe de luz), "musica": [...], "sonidos": [...], …}
Deja en <trabajo>: video.mp4 (mudo), eventos.json y lista.json, que se une con `unir_tramos.py` (voz, efectos y música).
Falla si un personaje se sale de la ventana, si una línea queda cortada o si un subtítulo no entra en dos renglones.
"""
import json, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
from PIL import Image, ImageColor, ImageDraw, ImageFont

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from armar_tramo import parejos

W, H, L, Y0 = 1080, 1920, 1080, 330            # lienzo, lado de la ventana y dónde empieza
MOSTAZA, AIRE = "#E8B33B", 24
fuente = lambda t: ImageFont.truetype(str(AQUI / "fuentes/InterDisplay-Medium.otf"), t)
lee = lambda f: json.loads(Path(f).read_text(encoding="utf-8"))


def ancho_de(q):
    if not q or not q.get("v"): return []
    return [q["c"][0] - 1.25 * q["r"], q["c"][0] + 1.25 * q["r"]] + [q[k][0] for k in ("m", "mb", "pa", "k", "pie") if q.get(k)]


def anchos(w, a, b):
    if not isinstance(w, list): return np.full(b - a, float(w))
    k, v = zip(*w); i = np.clip(np.searchsorted(k, np.arange(a, b), "right") - 1, 0, len(k) - 2); k, v = np.array(k, float), np.array(v, float)
    u = np.clip((np.arange(a, b) - k[i]) / (k[i + 1] - k[i]), 0, 1); return v[i] + (v[i + 1] - v[i]) * u * u * (3 - 2 * u)


def ventana(P, a, b, corre=0, L=np.array(L)):
    """x izquierda de la ventana en cada fotograma del bloque: suave, y con los dos personajes adentro."""
    c, lim = [], []
    for k in range(a, b):
        x = ancho_de(P[k]["tin"]) + ancho_de(P[k]["tan"]); x = [min(max(v, 0), 1920) for v in x] or [960]
        lim.append((min(x), max(x))); c.append((min(x) + max(x)) / 2 + corre)
    c = np.array(c); r = 20; g = np.exp(-np.arange(-r, r + 1) ** 2 / (2 * 8.0 ** 2)); c = np.convolve(np.pad(c, r, mode="edge"), g / g.sum(), mode="valid")
    x0 = np.clip(c - L / 2, 0, 1920 - L)
    fuera = [a + i for i, (m, M) in enumerate(lim) if m < x0[i] - 1 or M > x0[i] + L[i] + 1]
    return x0, fuera


def tandas(t, f0, f1, tope=40):
    """Subtítulo en tandas de dos renglones como mucho, partido donde termina una oración o en «;», sin cambiar palabras. Con tres
    renglones el último quedaba bajo los botones de Shorts (continuidad, 2026-12-20: nada de texto por debajo de y 1540)."""
    P = []
    for x in re.split(r"(?<=[.!?…;])\s+", t):
        if P and len(parejos(P[-1] + " " + x, tope).splitlines()) <= 2: P[-1] += " " + x
        else: P.append(x)
    if any(len(parejos(x, tope).splitlines()) > 2 for x in P): raise SystemExit(f"NO PASA: «{t}» no se deja partir en tandas de dos renglones")
    n, a, o = sum(map(len, P)), f0, []
    for i, x in enumerate(P):
        b = f1 if i == len(P) - 1 else a + round((f1 - f0) * len(x) / n); o.append((a, b, parejos(x, tope).splitlines())); a = b + 1
    return o


def renglones(d, lineas, tam, y, color, clave="", paso=1.16, tono=MOSTAZA):
    f = fuente(tam)
    for t in lineas:
        partes = re.split(f"({re.escape(clave)})", t) if clave else [t]; an = sum(d.textlength(p, font=f, features=["ss01"]) for p in partes)
        if an > W - 2 * 50: raise SystemExit(f"NO PASA: «{t}» no entra a {tam} px")
        x = (W - an) / 2
        for p in partes:
            d.text((x, y), p, font=f, fill=tono if p == clave and clave else color, features=["ss01"]); x += d.textlength(p, font=f, features=["ss01"])
        y += tam * paso


def main():
    c = lee(sys.argv[1]); largo, trab, py, pl = (Path(c[k]) for k in ("largo", "trabajo", "proyecto", "proyecto_largo"))
    P = lee(largo / "pistas.json"); U = lee(c["lista"]); tl = {l["n"]: l for l in lee(c.get("tiempos") or pl / "05_audio/tiempos_para_acciones.json")["lineas"]}
    sub = {int(x.split("·", 1)[0]): x.split("·", 1)[1].strip() for x in (Path(c.get("subtitulos") or pl / "02_prompt/subtitulos_es.txt")).read_text(encoding="utf-8").splitlines() if "·" in x}
    marcas = [{**m, "f0": m["f0"] + f0, "f1": m["f1"] + f0} for t in U["tramos"] for r, f0 in t["eventos"] for m in lee(r)["medidas"]["marcas"]]
    mapa, lineas, mk, son, cambia, fallas, n = [], [], [], [], {}, [], 0
    for b in c["bloques"]:
        a, z = b["desde"], b["hasta"]; w = anchos(b.get("ancho", L), a, z); x0, fuera = ventana(lee(Path(b["largo"]) / "pistas.json") if "largo" in b else P, a, z, b.get("corre", 0), w)
        if fuera: fallas.append(f"bloque {a}–{z}: un personaje fuera de la ventana en {len(fuera)} fotogramas ({fuera[0]}…{fuera[-1]})")
        mapa += [(k, x0[k - a], b, w[k - a]) for k in range(a, z)]
        for q in b["lineas"]:
            l = tl[q]
            if l["f0"] < a or l["f1"] >= z: fallas.append(f"la línea {q} ({l['f0']}–{l['f1']}) queda cortada en {a}–{z}")
            lineas.append({**l, "f0": l["f0"] - a + n, "f1": l["f1"] - a + n})
        for m in marcas:
            sostenida = m["f1"] - m["f0"] > 60
            if (m["f1"] >= a and m["f0"] < z) if sostenida else a <= m["f0"] < z:
                f = {**m, "f0": max(m["f0"], a) - a + n, "f1": min(m["f1"], z - 1) - a + n}; mk.append(f)
                if str(m["f0"]) in U.get("cambia", {}): cambia[str(f["f0"])] = U["cambia"][str(m["f0"])]
        for s in U.get("sonidos", ()):
            h = s.get("hasta")
            if (h > a and s["cuadro"] < z) if h else a <= s["cuadro"] < z: son.append({"nombre": s["nombre"], "cuadro": max(s["cuadro"], a) - a + n, **({"hasta": min(h, z) - a + n} if h else {})})
        n += z - a

    def pinta(i, texto=True):
        k, x, b, an = mapa[i]; tinta = b.get("texto", c["texto"]); im = Image.new("RGB", (W, H), ImageColor.getrgb(b.get("fondo", c["fondo"]))); d = ImageDraw.Draw(im)
        hh = min(an, L); al = round(L * hh / an); y = (L - hh) / 2
        with Image.open(Path(b.get("largo", largo)) / f"fotogramas/f_{k:04d}.jpg") as f:
            im.paste(f.convert("RGB").resize((L, al), Image.BICUBIC, box=(x, y, x + an, y + hh)), (0, Y0 + (L - al) // 2))
        if not texto: return im
        t = b.get("arriba") or c["gancho"]; tam = c.get("tam_gancho", 84); renglones(d, t, tam, Y0 - 104 - len(t) * tam * 1.16, tinta, b.get("clave", c.get("clave", "")), tono=b.get("tono_clave", MOSTAZA))
        ch = b.get("chico") or next((x for q, x in reversed(b.get("cifras", [])) if k >= q), None)
        if ch: renglones(d, [ch], 54, Y0 - 90, b.get("tono_chico", MOSTAZA))
        l = next((l for l in lineas if l["f0"] <= i <= l["f1"]), None)
        if l:
            s = next(x for p, q, x in tandas(sub[l["n"]], l["f0"], l["f1"]) if p <= i <= q)
            renglones(d, s, 50, Y0 + L + 10, tinta, paso=1.2)
        return im

    def final(i):
        j = i
        while j and mapa[j - 1][2] is mapa[i][2]: j -= 1
        m = mapa[i][2].get("funde", 0); u = (i - j + 1) / (m + 1)
        return pinta(i) if i - j >= m or not j else Image.blend(pinta(j - 1, False), pinta(i), u * u * (3 - 2 * u))

    if "--muestra" in sys.argv:
        ks = [int(v) for v in sys.argv[sys.argv.index("--muestra") + 1].split(",")]; hoja = Image.new("RGB", (len(ks) * 270, 480))
        for j, i in enumerate(ks): hoja.paste(final(i).resize((270, 480)), (j * 270, 0))
        trab.mkdir(parents=True, exist_ok=True); hoja.save(trab / "muestra.jpg", quality=88)
    else:
        if fallas: raise SystemExit("NO PASA: " + "; ".join(fallas))
        shutil.rmtree(trab / "fotogramas", ignore_errors=True); (trab / "fotogramas").mkdir(parents=True)
        with ThreadPoolExecutor(6) as ex: list(ex.map(lambda i: final(i).save(trab / f"fotogramas/f_{i:04d}.jpg", quality=95), range(n)))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-r", "30", "-i", str(trab / "fotogramas/f_%04d.jpg"), "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", str(trab / "video.mp4")], check=True)
        (trab / "eventos.json").write_text(json.dumps({"fps": 30, "medidas": {"marcas": mk}}, ensure_ascii=False), encoding="utf-8")
        au = py / "05_audio"; au.mkdir(parents=True, exist_ok=True); (au / "tiempos_para_acciones.json").write_text(json.dumps({"fps": 30, "lineas": lineas}, ensure_ascii=False, indent=1), encoding="utf-8")
        for f in ("toma_voz.wav", "tiempos_de_toma.json"): shutil.copy2(pl / "05_audio" / f, au / f)
        (trab / "lista.json").write_text(json.dumps({"proyecto": str(py), "tramos": [{"video": str(trab / "video.mp4"), "desde": 0, "n": n, "eventos": [[str(trab / "eventos.json"), 0]]}], "musica": c.get("musica", []),
            "cambia": cambia, "sonidos": son + c.get("sonidos", []), "baja": c.get("baja", []), "niveles": U.get("niveles", {})}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({"fotogramas": n, "segundos": round(n / 30, 1), "lineas": [(l["n"], l["f0"], l["f1"]) for l in lineas], "fallas": fallas}, ensure_ascii=False))


if __name__ == "__main__":
    main()
