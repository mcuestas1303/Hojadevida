"""Lee la página pública de un canal de YouTube y guarda las cifras con fecha y hora. No necesita sesión ni permisos.

Para qué sirve: tener todos los días, sin que nadie abra un navegador, lo que YouTube muestra a cualquiera: suscriptores,
número de videos y vistas de cada Short. NO sustituye a Studio: las vistas públicas cuentan desde el primer fotograma y
no traen vistas interesadas, retención, «se quedó a mirar», edad, país ni tráfico. Para eso está `leer_studio_api.py`.

Uso:
  python video-studio/herramientas/leer_canal_publico.py                # canal Tin & Tan
  python video-studio/herramientas/leer_canal_publico.py @OtroCanal

Escribe `video-studio/estadisticas/datos/AAAA-MM-DD_HHMM_publico_<canal>.json` (carpeta que no se sube) y añade una
fila por video a `publico_<canal>.csv` en la misma carpeta, para ver la serie día a día. Solo biblioteca estándar.
"""
import csv
import json
import re
import sys
import urllib.request
from datetime import datetime
from pathlib import Path

DATOS = Path(__file__).resolve().parent.parent / "estadisticas" / "datos"
AGENTE = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"


def bajar(url):
    pedido = urllib.request.Request(url, headers={"User-Agent": AGENTE, "Accept-Language": "en-US,en;q=0.9",
                                                  "Cookie": "CONSENT=YES+1; SOCS=CAI"})
    with urllib.request.urlopen(pedido, timeout=40) as r:
        return r.read().decode("utf-8", "replace")


def datos_iniciales(html):
    m = re.search(r"var ytInitialData\s*=\s*(\{.*?\});\s*</script>", html, re.S)
    if not m:
        sys.exit("La página no trae ytInitialData: YouTube cambió el formato o pidió consentimiento. No se guardó nada.")
    return json.loads(m.group(1))


def numero(texto):
    """'1.2K views' -> 1200 ; '534 views' -> 534 ; '2 subscribers' -> 2. Devuelve None si no hay número."""
    m = re.search(r"([\d.,]+)\s*([KMB]?)", texto or "", re.I)
    if not m:
        return None
    base = float(m.group(1).replace(",", ""))
    return int(base * {"": 1, "K": 1e3, "M": 1e6, "B": 1e9}[m.group(2).upper()])


def recorrer(nodo, encontrados):
    if isinstance(nodo, dict):
        if "shortsLockupViewModel" in nodo:
            v = nodo["shortsLockupViewModel"]
            meta = v.get("overlayMetadata", {})
            encontrados.append({
                "id": v.get("onTap", {}).get("innertubeCommand", {}).get("reelWatchEndpoint", {}).get("videoId"),
                "titulo": meta.get("primaryText", {}).get("content"),
                "vistas_texto": meta.get("secondaryText", {}).get("content"),
            })
        for valor in nodo.values():
            recorrer(valor, encontrados)
    elif isinstance(nodo, list):
        for valor in nodo:
            recorrer(valor, encontrados)


def main():
    canal = sys.argv[1] if len(sys.argv) > 1 else "@TinandTan"
    ahora = datetime.now().astimezone()
    data = datos_iniciales(bajar(f"https://www.youtube.com/{canal}/shorts?hl=en&gl=US"))
    shorts = []
    recorrer(data, shorts)
    cabecera = json.dumps(data.get("header", {}))
    subs = re.search(r'"content":\s*"([^"]*subscribers?)"', cabecera)
    videos = re.search(r'"content":\s*"([^"]*videos?)"', cabecera)
    for s in shorts:
        s["vistas"] = numero(s["vistas_texto"])
    lectura = {
        "fuente": f"https://www.youtube.com/{canal}/shorts (página pública; no es Studio)",
        "leido": ahora.isoformat(timespec="seconds"),
        "canal": canal,
        "suscriptores_texto": subs.group(1) if subs else None,
        "suscriptores": numero(subs.group(1)) if subs else None,
        "videos_texto": videos.group(1) if videos else None,
        "shorts": shorts,
        "aviso": "Vistas públicas redondeadas por YouTube, contadas desde el primer fotograma. No son vistas interesadas.",
    }
    if not shorts:
        sys.exit("No encontré ningún Short en la página. No se guardó nada.")
    DATOS.mkdir(parents=True, exist_ok=True)
    nombre = re.sub(r"[^a-z0-9]+", "_", canal.lower()).strip("_")
    salida = DATOS / f"{ahora:%Y-%m-%d_%H%M}_publico_{nombre}.json"
    salida.write_text(json.dumps(lectura, ensure_ascii=False, indent=1), encoding="utf-8")
    serie = DATOS / f"publico_{nombre}.csv"
    nueva = not serie.exists()
    with serie.open("a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if nueva:
            w.writerow(["leido", "suscriptores", "id", "titulo", "vistas", "vistas_texto"])
        for s in shorts:
            w.writerow([lectura["leido"], lectura["suscriptores"], s["id"], s["titulo"], s["vistas"], s["vistas_texto"]])
    print(f"Leído {lectura['leido']} · {lectura['suscriptores_texto']} · {lectura['videos_texto']}")
    for s in shorts:
        print(f"  {s['vistas_texto']:>12}  {s['id']}  {s['titulo']}")
    print(f"Guardado en {salida.name} y en {serie.name}")


if __name__ == "__main__":
    main()
