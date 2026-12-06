#!/usr/bin/env python3
"""Barrido semanal del Motor (MOTOR_DE_CONTENIDO.md, sección 7b): tres lecturas públicas con salida fija.

  1. rss            Tendencias del día de Google Trends, por país (pista de qué medir; no es demanda del tema).
  2. autocompletado Sugerencias de la búsqueda de YouTube por semilla y país (la pregunta tal como se escribe).
  3. youtube        Búsqueda de YouTube con filtro «este mes», ordenada por vistas (oferta que respondió; contraste).

Uso:
  python video-studio/herramientas/barrido.py todo  [--semillas comercial/semillas_barrido.json]
  python video-studio/herramientas/barrido.py rss
  python video-studio/herramientas/barrido.py autocompletado
  python video-studio/herramientas/barrido.py youtube "size comparison universe" "how big is the sun"

Escribe en comercial/barridos/AAAA-MM-DD/ (o --salida): rss.tsv, autocompletado.tsv, youtube.tsv y LEEME.md con
la fecha, la hora, lo que se leyó, lo que falló y lo que este programa NO lee.

Lo que NO hace, y hay que decir en la tabla como «falta»: el tablero «Explorar» de Trends (peso del tema corto, sus
25 consultas, «Rising» y «Breakout») se lee a mano en el navegador porque la página limita las consultas; Studio
tampoco se lee aquí. No puntúa (eso es puntuar_tema.py) y no decide. Solo consulta páginas públicas con las semillas:
no manda ningún dato del canal ni del dueño.
"""
import argparse
import datetime
import json
import pathlib
import re
import sys
import time
import urllib.parse
import urllib.request

BASE = pathlib.Path(__file__).resolve().parent.parent
AGENTE = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"


def abrir(url, espera=30):
    pet = urllib.request.Request(url, headers={"User-Agent": AGENTE, "Accept-Language": "en-US,en"})
    return urllib.request.urlopen(pet, timeout=espera).read().decode("utf-8", "replace")


def limpio(t):
    return re.sub(r"\s+", " ", (t or "").replace("\t", " ")).strip()


def leer_rss(paises, carpeta, registro):
    filas, fallos = [], []
    for geo in paises:
        try:
            x = abrir("https://trends.google.com/trending/rss?geo=" + geo.upper())
            items = re.findall(r"<item>(.*?)</item>", x, flags=re.S)
            for it in items:
                def campo(etq):
                    m = re.search(r"<%s>(.*?)</%s>" % (etq, etq), it, flags=re.S)
                    return limpio(m.group(1)) if m else ""
                filas.append((geo.upper(), campo("title"), campo("ht:approx_traffic"), campo("pubDate")))
            if not items:
                fallos.append(f"rss {geo}: la página abrió sin tendencias")
        except Exception as e:  # una lectura que falla se anota; no se rellena
            fallos.append(f"rss {geo}: {e}")
        time.sleep(1)
    escribir(carpeta / "rss.tsv", ("pais", "tendencia", "trafico_aprox", "publicada"), filas)
    registro.append((f"RSS diario de Trends: {len(filas)} tendencias en {len(paises)} países", fallos))


def leer_autocompletado(semillas, paises, carpeta, registro):
    filas, fallos = [], []
    for rubro, lista in semillas.items():
        for s in lista:
            for gl in paises:
                u = ("https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&hl=en&gl=%s&q=%s"
                     % (gl.lower(), urllib.parse.quote(s)))
                try:
                    sugerencias = json.loads(abrir(u, 20))[1]
                    for pos, sug in enumerate(sugerencias, start=1):
                        filas.append((rubro, gl.upper(), s, pos, limpio(sug)))
                    if not sugerencias:
                        filas.append((rubro, gl.upper(), s, 0, "(sin sugerencias)"))
                except Exception as e:
                    fallos.append(f"autocompletado {gl} «{s}»: {e}")
                time.sleep(0.5)
    escribir(carpeta / "autocompletado.tsv", ("rubro", "pais", "semilla", "posicion", "sugerencia"), filas)
    n = sum(len(v) for v in semillas.values())
    registro.append((f"Autocompletado de YouTube: {n} semillas × {len(paises)} países, {len(filas)} renglones", fallos))


def _videos(o, out):
    if isinstance(o, dict):
        v = o.get("videoRenderer")
        if v:
            def g(k):
                d = v.get(k, {})
                return limpio(d.get("simpleText") or "".join(r.get("text", "") for r in d.get("runs", [])))
            out.append((g("title"), g("viewCountText"), g("publishedTimeText"), g("ownerText"), g("lengthText")))
        for x in o.values():
            _videos(x, out)
    elif isinstance(o, list):
        for x in o:
            _videos(x, out)


def leer_youtube(consultas, paises, carpeta, registro, cuantos=5):
    filas, fallos = [], []
    for q in consultas:
        for gl in paises:
            # sp=CAMSAggE: subido «este mes», orden por vistas
            u = ("https://www.youtube.com/results?search_query=%s&sp=CAMSAggE&gl=%s&hl=en"
                 % (urllib.parse.quote_plus(q), gl.upper()))
            try:
                h = abrir(u)
                m = re.search(r"var ytInitialData = (\{.*?\});</script>", h, flags=re.S)
                if not m:
                    raise ValueError("la página no trae resultados legibles")
                out = []
                _videos(json.loads(m.group(1)), out)
                for pos, t in enumerate(out[:cuantos], start=1):
                    filas.append((q, gl.upper(), pos) + t)
                if not out:
                    filas.append((q, gl.upper(), 0, "(sin videos este mes)", "", "", "", ""))
            except Exception as e:
                fallos.append(f"youtube {gl} «{q}»: {e}")
            time.sleep(2)
    escribir(carpeta / "youtube.tsv",
             ("consulta", "pais", "posicion", "titulo", "vistas", "edad", "canal", "duracion"), filas)
    registro.append((f"Búsqueda de YouTube «este mes» por vistas: {len(consultas)} consultas × {len(paises)} países, "
                     f"{len(filas)} renglones (es oferta, no búsqueda)", fallos))


def escribir(ruta, cabecera, filas):
    with open(ruta, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\t".join(cabecera) + "\n")
        for f in filas:
            fh.write("\t".join(str(c) for c in f) + "\n")


def leeme(carpeta, ahora, paises, registro):
    with open(carpeta / "LEEME.md", "a", encoding="utf-8", newline="\n") as fh:
        fh.write(f"# Barrido del {ahora:%Y-%m-%d} · leído a las {ahora:%H:%M} (hora del PC) · países: "
                 f"{', '.join(p.upper() for p in paises)}\n\n")
        fh.write("Hecho con `herramientas/barrido.py`. Toda lectura caduca: una semana en tendencia, un mes en tema "
                 "estable (motor 7b).\n\n")
        for linea, fallos in registro:
            fh.write(f"- {linea}.\n")
            for f in fallos:
                fh.write(f"  - **Falló y no se rellenó:** {f}\n")
        fh.write("\n**Falta, y se lee a mano:** tablero «Explorar» de Trends con filtro de búsqueda de YouTube (peso "
                 "del tema corto, 25 consultas, «Rising», «Breakout») y Studio. Sin esa lectura la puerta P1 no pasa.\n\n")


def main():
    ap = argparse.ArgumentParser(description="Barrido semanal del Motor (lecturas públicas)")
    ap.add_argument("que", choices=("todo", "rss", "autocompletado", "youtube"))
    ap.add_argument("consultas", nargs="*", help="consultas para «youtube» (si no, las del archivo de semillas)")
    ap.add_argument("--semillas", default=str(BASE / "comercial" / "semillas_barrido.json"))
    ap.add_argument("--paises", help="códigos separados por coma; por defecto, los del archivo de semillas")
    ap.add_argument("--salida", help="carpeta de salida; por defecto comercial/barridos/AAAA-MM-DD/")
    a = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    conf = json.loads(pathlib.Path(a.semillas).read_text(encoding="utf-8"))
    paises = [p.strip() for p in a.paises.split(",")] if a.paises else conf["paises"]
    ahora = datetime.datetime.now()
    carpeta = pathlib.Path(a.salida) if a.salida else BASE / "comercial" / "barridos" / ahora.strftime("%Y-%m-%d")
    carpeta.mkdir(parents=True, exist_ok=True)
    registro = []
    if a.que in ("todo", "rss"):
        leer_rss(paises, carpeta, registro)
    if a.que in ("todo", "autocompletado"):
        leer_autocompletado(conf["autocompletado"], paises, carpeta, registro)
    if a.que in ("todo", "youtube"):
        consultas = a.consultas or conf.get("youtube", [])
        if consultas:
            leer_youtube(consultas, conf.get("paises_youtube", paises[:1]), carpeta, registro)
        else:
            registro.append(("Búsqueda de YouTube: sin consultas; no se leyó", []))
    leeme(carpeta, ahora, paises, registro)
    fallos = sum(len(f) for _, f in registro)
    print(f"Barrido escrito en {carpeta} · lecturas con fallo: {fallos}")
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
