"""Lee las estadísticas del canal con la API oficial de YouTube (Analytics, solo lectura) y las guarda con fecha y hora.

Para qué sirve: que ninguna conversación dependa de abrir Studio en un navegador ni de que el dueño inicie sesión cada
vez. Con el permiso dado UNA vez, esto corre solo (a mano, o en una tarea programada).

Qué necesita, una sola vez (lo hace el dueño; ver `video-studio/estadisticas/LEER_STUDIO_SIN_NAVEGADOR.md`):
  1. `Canal YouTube/publicador/credenciales/client_secret.json` (cliente de escritorio de Google Cloud).
  2. `publicar.py autorizar --canal en`, que guarda `token_en.json` con el permiso `yt-analytics.readonly`.
Este guion NO autoriza, NO sube y NO cambia nada: solo lee. Usa el mismo permiso que ya aprobó el dueño el 2026-11-21.

Uso (con el Python del publicador, que es el que tiene las librerías de Google):
  "C:/Users/HP/Desktop/Proyectos Claude/Canal YouTube/.venv/Scripts/python.exe" video-studio/herramientas/leer_studio_api.py
  ... leer_studio_api.py --canal en --dias 28 --credenciales "<carpeta de credenciales>"

Escribe `video-studio/estadisticas/datos/AAAA-MM-DD_HHMM_api_<canal>.json` y un resumen `.md` al lado (no se suben).
Cada consulta va por separado: si una métrica o dimensión no existe o no trae datos, se anota el error y se sigue.
La API no da todo lo que muestra Studio: lo que falte se dice en el resumen, no se rellena.
"""
import argparse
import json
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

ESTUDIO = Path(__file__).resolve().parent.parent
DATOS = ESTUDIO / "estadisticas" / "datos"
CREDENCIALES = Path("C:/Users/HP/Desktop/Proyectos Claude/Canal YouTube/publicador/credenciales")
ALCANCE = ["https://www.googleapis.com/auth/youtube.force-ssl",
           "https://www.googleapis.com/auth/yt-analytics.readonly"]
BASICAS = "views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,subscribersGained,subscribersLost,likes,shares,comments"


def servicios(carpeta, canal):
    try:
        from google.auth.transport.requests import Request
        from google.oauth2.credentials import Credentials
        from googleapiclient.discovery import build
    except ImportError:
        sys.exit("Faltan las librerías de Google. Corré este guion con el Python de «Canal YouTube/.venv».")
    token = Path(carpeta) / f"token_{canal}.json"
    if not token.exists():
        sys.exit(f"Falta {token}. El permiso no está dado todavía: lo da el dueño una vez con "
                 f"«publicar.py autorizar --canal {canal}» (ver estadisticas/LEER_STUDIO_SIN_NAVEGADOR.md).")
    cred = Credentials.from_authorized_user_file(str(token), ALCANCE)
    if not cred.valid:
        if cred.expired and cred.refresh_token:
            cred.refresh(Request())
            token.write_text(cred.to_json(), encoding="utf-8")
        else:
            sys.exit("El permiso venció y no se puede renovar solo. El dueño tiene que volver a autorizar.")
    return (build("youtube", "v3", credentials=cred, cache_discovery=False),
            build("youtubeAnalytics", "v2", credentials=cred, cache_discovery=False))


def consulta(ya, nombre, salida, **kw):
    """Corre una consulta de Analytics; guarda filas o el error. Nunca detiene el guion."""
    try:
        r = ya.reports().query(ids="channel==MINE", **kw).execute()
        cab = [c["name"] for c in r.get("columnHeaders", [])]
        salida[nombre] = {"columnas": cab, "filas": r.get("rows", []), "pedido": kw}
    except Exception as e:  # noqa: BLE001  (se anota tal cual; no se rellena)
        salida[nombre] = {"error": str(e)[:400], "pedido": kw}
    return salida[nombre]


def tabla(bloque):
    if not bloque or "error" in bloque:
        return f"_No se pudo leer: {bloque.get('error', 'sin respuesta') if bloque else 'sin respuesta'}_\n"
    if not bloque["filas"]:
        return "_La API no devolvió filas (sin datos suficientes)._\n"
    cab = bloque["columnas"]
    lineas = ["| " + " | ".join(cab) + " |", "|" + "---|" * len(cab)]
    for fila in bloque["filas"]:
        lineas.append("| " + " | ".join(str(round(x, 2)) if isinstance(x, float) else str(x) for x in fila) + " |")
    return "\n".join(lineas) + "\n"


def main():
    ap = argparse.ArgumentParser(description="Lector de estadísticas del canal por la API oficial (solo lectura)")
    ap.add_argument("--canal", default="en")
    ap.add_argument("--dias", type=int, default=28)
    ap.add_argument("--credenciales", default=str(CREDENCIALES))
    a = ap.parse_args()

    yt, ya = servicios(a.credenciales, a.canal)
    ahora = datetime.now().astimezone()
    hoy = date.today()
    desde, hasta = (hoy - timedelta(days=a.dias)).isoformat(), hoy.isoformat()

    yo = yt.channels().list(part="id,snippet,statistics,contentDetails", mine=True).execute()["items"][0]
    lista = yo["contentDetails"]["relatedPlaylists"]["uploads"]
    ids, pagina = [], None
    while True:
        r = yt.playlistItems().list(part="contentDetails", playlistId=lista, maxResults=50, pageToken=pagina).execute()
        ids += [i["contentDetails"]["videoId"] for i in r.get("items", [])]
        pagina = r.get("nextPageToken")
        if not pagina:
            break
    videos = {}
    for k in range(0, len(ids), 50):
        r = yt.videos().list(part="snippet,statistics,status,contentDetails", id=",".join(ids[k:k + 50])).execute()
        for v in r.get("items", []):
            videos[v["id"]] = {"titulo": v["snippet"]["title"], "publicado": v["snippet"]["publishedAt"],
                               "visibilidad": v["status"]["privacyStatus"], "para_ninos": v["status"].get("madeForKids"),
                               "duracion": v["contentDetails"]["duration"], "contadores": v.get("statistics", {})}

    lectura = {"leido": ahora.isoformat(timespec="seconds"), "fuente": "YouTube Data API v3 y YouTube Analytics API v2",
               "canal": {"id": yo["id"], "titulo": yo["snippet"]["title"], "contadores": yo.get("statistics", {})},
               "periodo": {"desde": desde, "hasta": hasta}, "videos": videos, "canal_consultas": {}, "por_video": {}}

    c = lectura["canal_consultas"]
    rango = dict(startDate=desde, endDate=hasta)
    consulta(ya, "totales", c, metrics=BASICAS, **rango)
    consulta(ya, "vistas_interesadas", c, metrics="engagedViews", **rango)
    consulta(ya, "por_dia", c, metrics="views,estimatedMinutesWatched,subscribersGained", dimensions="day", sort="day", **rango)
    consulta(ya, "por_video", c, metrics=BASICAS, dimensions="video", sort="-views", maxResults=50, **rango)
    consulta(ya, "trafico", c, metrics="views,estimatedMinutesWatched", dimensions="insightTrafficSourceType", sort="-views", **rango)
    consulta(ya, "edad_y_genero", c, metrics="viewerPercentage", dimensions="ageGroup,gender", **rango)
    consulta(ya, "paises", c, metrics="views,estimatedMinutesWatched", dimensions="country", sort="-views", maxResults=15, **rango)
    consulta(ya, "dispositivos", c, metrics="views,estimatedMinutesWatched", dimensions="deviceType", sort="-views", **rango)
    consulta(ya, "suscritos_o_no", c, metrics="views", dimensions="subscribedStatus", **rango)

    for vid, info in videos.items():
        if info["visibilidad"] != "public":
            continue
        p = lectura["por_video"].setdefault(vid, {})
        inicio = info["publicado"][:10]
        r = dict(startDate=inicio, endDate=hasta, filters=f"video=={vid}")
        consulta(ya, "totales", p, metrics=BASICAS, **r)
        consulta(ya, "vistas_interesadas", p, metrics="engagedViews", **r)
        consulta(ya, "retencion", p, metrics="audienceWatchRatio,relativeRetentionPerformance",
                 dimensions="elapsedVideoTimeRatio", sort="elapsedVideoTimeRatio", **r)
        consulta(ya, "trafico", p, metrics="views", dimensions="insightTrafficSourceType", sort="-views", **r)
        consulta(ya, "busquedas", p, metrics="views", dimensions="insightTrafficSourceDetail", sort="-views", maxResults=10,
                 startDate=inicio, endDate=hasta, filters=f"video=={vid};insightTrafficSourceType==YT_SEARCH")
        consulta(ya, "edad_y_genero", p, metrics="viewerPercentage", dimensions="ageGroup,gender", **r)
        consulta(ya, "paises", p, metrics="views", dimensions="country", sort="-views", maxResults=10, **r)
        consulta(ya, "por_dia", p, metrics="views,subscribersGained", dimensions="day", sort="day", **r)

    DATOS.mkdir(parents=True, exist_ok=True)
    base = DATOS / f"{ahora:%Y-%m-%d_%H%M}_api_{a.canal}"
    base.with_suffix(".json").write_text(json.dumps(lectura, ensure_ascii=False, indent=1), encoding="utf-8")

    md = [f"# Lectura por la API oficial — {yo['snippet']['title']} ({yo['id']})", "",
          f"Leído el {ahora:%Y-%m-%d a las %H:%M (%z)} por `herramientas/leer_studio_api.py`, solo lectura. "
          f"Periodo del canal: {desde} a {hasta}. Cifras tal como las devuelve la API, sin interpretar.", "",
          "**Lo que la API no da y Studio sí:** «se quedó a mirar» frente a «descartado» del feed de Shorts, impresiones de "
          "Shorts, y el aviso «No hay suficientes datos» (aquí llega como tabla vacía).", "",
          f"Contadores públicos del canal: {json.dumps(yo.get('statistics', {}), ensure_ascii=False)}", "",
          "## Canal"]
    for nombre in c:
        md += [f"### {nombre}", tabla(c[nombre])]
    md.append("## Por video (desde que se publicó)")
    for vid, p in lectura["por_video"].items():
        md += [f"### {videos[vid]['titulo']} · `{vid}` · publicado {videos[vid]['publicado']}"]
        for nombre in p:
            md += [f"**{nombre}**", tabla(p[nombre])]
    base.with_suffix(".md").write_text("\n".join(md), encoding="utf-8")
    fallos = [n for n in c if "error" in c[n]] + [f"{v}:{n}" for v, p in lectura["por_video"].items() for n in p if "error" in p[n]]
    print(f"Leído {lectura['leido']} · {len(videos)} videos · guardado en {base.name}.json y .md")
    if fallos:
        print("Consultas que la API rechazó (quedan anotadas con su error):", ", ".join(fallos))


if __name__ == "__main__":
    main()
