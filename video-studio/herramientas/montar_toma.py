#!/usr/bin/env python3
"""Voz montada desde UNA toma (piezas con partitura; la voz va antes del render). Una sola copia para todos los videos. 0 créditos.

Uso: python herramientas/montar_toma.py <proyecto> [--seco <carpeta de la medida en seco>] [--salida <carpeta>]
                                                   [--estirado atempo|rubberband] [--sin-estirar]

Corta cada línea de la toma (`05_audio/<toma>`, NO se regenera ni se toca) por donde dice `05_audio/tiempos_de_toma.json`
(`t0`, `t1`) y la pone en la pieza en el fotograma `f_voz` de `02_prompt/partitura.json`. No cambia la velocidad, salvo la línea
que traiga `velocidad_de_montaje` en la partitura (se estira con ffmpeg conservando el tono; `--sin-estirar` la deja como salió).
Cada corte lleva un margen de silencio antes y después (nunca al ras) y un fundido de 8 ms; el programa mira la energía de la
toma y solo corta donde hay silencio (ventana de 10 ms bajo −50 dBFS). Si no encuentra silencio en el margen, lo dice.

Lee además `receta.json` (`voz[].es`: el subtítulo de cada línea) y, si existe, `codigo/video.py`:
  `claves(seco, partitura)` → K (fotogramas con nombre: golpes, remate, N, cierre); `post(K)`; `SUBTITULO_DESDE` / `SUBTITULO_HASTA`.
Con `--seco` copia de la medida en seco lo que el sonido y la composición necesitan (eventos, jugadas, láminas, lápiz suelto) a
`05_audio/medida_en_seco.json`: así `video.py` no lleva fotogramas escritos a mano y la medida no se pierde con la carpeta temporal.

Escribe en `05_audio/` (o en `--salida`, y entonces no toca el proyecto):
  voz_montada.wav            la pista de voz de la pieza (48 kHz mono), con cada línea en su fotograma
  voz_NN_<quien>.wav         el corte de cada línea, tal como quedó montado (para `medir_voz.py` y `partitura_medida.py`)
  linea_de_tiempo.json/.md   `"toma"`, y por línea: fotograma de inicio y fin en la pieza, de dónde sale en la toma, márgenes y
                             nivel de la señal en cada corte; `tramos_f`: dónde empieza cada frase dentro de la línea
  02_prompt/subtitulos.srt y subtitulos_es.srt   archivos de trabajo. NUNCA se suben a YouTube: el subtítulo va quemado.
NO PASA si la toma no es la medida (sha256), si una línea no cabe en su sitio (pisa a la siguiente), si su duración real difiere
de la partitura en más de 2 fotogramas o si un corte cae sobre señal (más de −45 dBFS). Límite: mide energía, no oye; un corte
limpio en la medida puede sonar brusco. La pista la oye una persona antes de firmar.
"""
import hashlib
import importlib.util
import json
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

AQUI = Path(__file__).resolve().parent
SR = 48000
FUNDIDO = 0.008                    # 8 ms en cada corte
PRE, POST = 0.15, 0.30             # hasta dónde se busca el silencio antes y después de cada línea, en segundos de toma
PRE_SIG = 0.10                     # lo que se le reserva, en la pieza, al margen de entrada de la línea siguiente
COLCHON = 0.06                     # silencio que se deja entre la voz y el corte
GANANCIA_DB = -3.0                 # la pista baja 3 dB: al pasar la toma a 48 kHz hay picos entre muestras por encima del techo; la mezcla fija el nivel final
SILENCIO_DB, SENAL_DB = -50.0, -45.0
PAUSA_FRASE = 0.15                 # una pausa interna de 0,15 s o más separa dos frases de una línea


def leer(ruta):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(ruta), "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32).astype(np.float64)


def guardar(ruta, x):
    y = np.clip(np.round(x * 32767.0), -32768, 32767).astype("<i2")
    with wave.open(str(ruta), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes())


def nivel(x, t, ancho=0.010):
    """Nivel RMS en dBFS de una ventana de `ancho` segundos centrada en t."""
    a = max(0, int((t - ancho / 2) * SR)); v = x[a:a + int(ancho * SR)]
    return 20 * np.log10(np.sqrt((v ** 2).mean()) + 1e-9) if len(v) > SR // 1000 else -180.0


def corte(x, t, limite, sentido):
    """Punto de corte a partir de t (fin o inicio de la línea, en s) hacia `limite`: donde la señal lleva QUIETO segundos en silencio,
    más un margen de COLCHON. Así la cola de la última sílaba (o el aire antes de la primera) queda dentro. Devuelve (corte, nivel)."""
    paso = 0.002 * sentido; n = int(abs(limite - t) / 0.002)
    for i in range(n + 1):
        p = t + i * paso
        if all(nivel(x, p + sentido * d) < SILENCIO_DB for d in (0.005, 0.015, 0.025)):
            c = p + sentido * 0.015          # el colchón llega hasta donde el silencio sigue (no se corta sobre un respiro que venga después)
            while abs(c - p) < COLCHON and abs(c + paso - t) <= abs(limite - t) and nivel(x, c + paso + sentido * 0.005) < SILENCIO_DB: c += paso
            return float(c), float(nivel(x, c))
    ts = [t + i * paso for i in range(n + 1)]; ns = [nivel(x, q) for q in ts]; i = int(np.argmin(ns))      # no hay silencio: el punto más callado, y se avisa
    return float(ts[i]), float(ns[i])


def estirar(x, velocidad, metodo):
    """Cambia la duración sin cambiar el tono (ffmpeg). velocidad < 1: más lento."""
    filtro = f"atempo={velocidad}" if metodo == "atempo" else f"rubberband=tempo={velocidad}:formant=preserved:pitchq=quality"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", filtro, "-f", "f32le", "-"],
                       input=x.astype(np.float32).tobytes(), capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32).astype(np.float64)


def frases(x, t0, t1):
    """Inicio (s, en la toma) de cada frase de la línea: lo que queda entre pausas internas de PAUSA_FRASE o más."""
    ts = np.arange(t0, t1, 0.005); voz = np.array([nivel(x, t) for t in ts]) > -40.0
    ini, callado, dentro = [], 0, False
    for t, v in zip(ts, voz):
        if v:
            if not dentro and (not ini or callado * 0.005 >= PAUSA_FRASE): ini.append(float(t))
            dentro, callado = True, 0
        else:
            callado += 1
            if callado * 0.005 >= PAUSA_FRASE: dentro = False
    return ini or [t0]


def srt(filas, campo, fps):
    def h(f):
        ms = round(f / fps * 1000); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    return "\n".join(f"{i}\n{h(l['f0'])} --> {h(l['f1'])}\n{l[campo]}\n" for i, l in enumerate(filas, 1))


def rachas(fotogramas):
    """[686, 687, …, 1000, 1200, 1201] → [[686, 1000], [1200, 1201]]. El rastro de estelas va cada 3 fotogramas: un hueco de hasta 3 no corta la racha."""
    r = []
    for f in sorted(fotogramas):
        if r and f - r[-1][1] <= 3: r[-1][1] = f
        else: r.append([f, f])
    return r


def main():
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    proy = (Path(a[0]) if Path(a[0]).is_dir() else AQUI.parent / "proyectos" / a[0]).resolve()
    audio, prompt = proy / "05_audio", proy / "02_prompt"
    sal = Path(a[a.index("--salida") + 1]) if "--salida" in a else audio
    sal_prompt = sal if "--salida" in a else prompt
    metodo = a[a.index("--estirado") + 1] if "--estirado" in a else "atempo"
    sal.mkdir(parents=True, exist_ok=True)
    lee = lambda p: json.loads(p.read_text(encoding="utf-8"))
    par, tt = lee(prompt / "partitura.json"), lee(audio / "tiempos_de_toma.json")
    rec = lee(proy / "receta.json") if (proy / "receta.json").exists() else {}
    es = {int(v["n"]): v.get("es", "") for v in rec.get("voz", [])}
    fps = par.get("fps", 30); N = max(t["fotogramas"][1] for t in par["tramos"])
    fallas, avisos = [], []
    toma = audio / tt["toma"]
    if hashlib.sha256(toma.read_bytes()).hexdigest() != tt.get("sha256"):
        fallas.append(f"la toma {toma.name} no es la que midió tiempos_de_toma.json (sha256 distinto): se vuelve a medir con tiempos_de_toma.py")
    sys.path.insert(0, str(Path(__file__).resolve().parent)); import nivelar_voz as NV
    x = NV.lista(leer(toma), SR); dur = len(x) / SR          # un susurro no obliga a subir el volumen (dueño, 2026-12-16)
    en_toma = {int(l["n"]): l for l in tt["lineas"]}
    voces = lambda t: t["voz"] if isinstance(t.get("voz"), list) else [t["voz"]] if isinstance(t.get("voz"), dict) else []      # un tramo trae una línea, varias o ninguna
    pedidas = sorted(({**v, "_tramo": t["n"]} for t in par["tramos"] for v in voces(t)), key=lambda v: v["f_voz"])
    if [v["linea"] for v in pedidas] != sorted(en_toma):
        fallas.append(f"las líneas de la partitura ({[v['linea'] for v in pedidas]}) no son las de la toma ({sorted(en_toma)}), o no van en su orden")

    pista = np.zeros(int(N / fps * SR)); filas = []; r = int(FUNDIDO * SR)
    for i, v in enumerate(pedidas):
        n = v["linea"]; o = en_toma[n]; t0, t1 = o["t0"], o["t1"]
        vel = 1.0 if "--sin-estirar" in a else float(v.get("velocidad_de_montaje") or 1.0)
        ant = en_toma[pedidas[i - 1]["linea"]]["t1"] if i else 0.0
        sig = en_toma[pedidas[i + 1]["linea"]]["t0"] if i + 1 < len(pedidas) else dur
        c0, n0 = corte(x, t0, max(ant + 0.5 * (t0 - ant), t0 - min(PRE, PRE_SIG * vel), 0.0), -1)      # cada línea busca su silencio solo en su mitad de la pausa
        if c0 <= 0.001: c0, n0 = 0.0, nivel(x, 0.002, 0.004)                      # la toma empieza con la voz: no hay corte, solo el borde del archivo
        lim1 = min(t1 + 0.5 * (sig - t1), t1 + POST, dur)
        if i + 1 < len(pedidas):          # en la pieza, la cola de esta línea no pisa el margen de la siguiente
            lim1 = min(lim1, t1 + vel * max(0.03, (pedidas[i + 1]["f_voz"] - v["f_voz"]) / fps - (t1 - t0) / vel - PRE_SIG))
        c1, n1 = corte(x, t1, lim1, +1)
        seg = x[int(c0 * SR):int(c1 * SR)].copy() * 10 ** (GANANCIA_DB / 20)
        if vel != 1.0: seg = estirar(seg, vel, metodo)
        for lado, margen in ((0, (t0 - c0) / vel), (1, (c1 - t1) / vel)):      # fundido de 8 ms; en el borde de la toma, lo que haya de silencio (mínimo 3 ms)
            k = max(int(0.003 * SR), min(r, int(margen * SR))); rampa = 0.5 - 0.5 * np.cos(np.pi * np.arange(k) / k)
            if lado == 0: seg[:k] *= rampa
            else: seg[-k:] *= rampa[::-1]
        f0 = v["f_voz"]; dura_f = round((t1 - t0) / vel * fps); f1 = f0 + dura_f
        pre_s, post_s = (t0 - c0) / vel, (c1 - t1) / vel
        ini = int(round((f0 / fps - pre_s) * SR))
        if ini < 0: seg, ini = seg[-ini:], 0
        fin = min(len(pista), ini + len(seg)); pista[ini:fin] += seg[:fin - ini]
        if fin - ini < len(seg): fallas.append(f"línea {n}: no cabe en la pieza (se sale por el final)")
        quien = v["quien"]; arch = f"voz_{n:02d}_{quien.lower()}.wav"; guardar(sal / arch, seg)
        if "--sin-estirar" in a and v.get("velocidad_de_montaje"): avisos.append(f"línea {n}: va a su velocidad de toma ({dura_f} f), no a {v['velocidad_de_montaje']} como pide la partitura ({v.get('dura_f')} f): se avisa al director creativo")
        elif abs(dura_f - v.get("dura_f", dura_f)) > 2: fallas.append(f"línea {n}: dura {dura_f} f en la toma (a velocidad {vel}) y la partitura dice {v['dura_f']}")
        for cual, nv in (("inicio", n0), ("final", n1)):
            if nv > SENAL_DB: fallas.append(f"línea {n}: el corte de {cual} cae sobre señal ({nv:.0f} dBFS); no hay silencio en el margen")
            elif nv > SILENCIO_DB: avisos.append(f"línea {n}: el corte de {cual} cae a {nv:.0f} dBFS (entre señal y silencio); el fundido de 8 ms lo cubre, se escucha")
        fr = frases(x, t0, t1)
        fila = {"id": str(n), "quien": quien.capitalize(), "texto": v["texto"], "es": es.get(n, ""), "tramo": v["_tramo"], "estilo": v.get("estilo"),
                "f0": f0, "f1": f1, "dura_f": dura_f, "tramos_f": [f0 + round((t - t0) / vel * fps) for t in fr], "velocidad": vel,
                "archivo": arch, "toma_s": [t0, t1], "corte_toma_s": [round(c0, 3), round(c1, 3)],
                "margen_s": [round(pre_s, 3), round(post_s, 3)], "nivel_en_el_corte_db": [round(n0, 1), round(n1, 1)]}
        if vel != 1.0: fila["estirado"] = metodo
        if not fila["es"]: fallas.append(f"línea {n}: la receta no trae su subtítulo en español (voz[].es)")
        filas.append(fila)
    for p, q in zip(filas, filas[1:]):
        if p["f1"] > q["f0"]: fallas.append(f"la línea {p['id']} (hasta f{p['f1']}) pisa a la {q['id']} (desde f{q['f0']})")
        elif p["f1"] / fps + p["margen_s"][1] > q["f0"] / fps - q["margen_s"][0]: avisos.append(f"los márgenes de silencio de las líneas {p['id']} y {q['id']} se solapan (se suman; es silencio)")
    if np.abs(pista).max() > 0.999: avisos.append("la pista de voz toca el techo digital: se revisa la toma")
    guardar(sal / "voz_montada.wav", pista)

    # medida en seco: lo que el sonido y la composición necesitan, guardado en el proyecto
    seco = None
    if "--seco" in a:
        carpeta = Path(a[a.index("--seco") + 1]); ev = lee(carpeta / "eventos.json"); m = ev["medidas"]
        seco = {"nota": "Copia de la medida en seco del motor (SECO=1). La escribe montar_toma.py --seco; no se edita a mano.",
                "guion": None, "cuadros": ev["cuadros"], "fps": ev.get("fps", 30),
                "sha256_eventos": hashlib.sha256((carpeta / "eventos.json").read_bytes()).hexdigest(),
                "eventos": ev["eventos"], "jugadas": m.get("jugadas", []), "lapiz_suelto": m.get("lapiz_suelto", []), "planos": m.get("planos", []),
                "laminas": {l["nombre"]: [l["visto"][0], l["visto"][-1]] for l in m.get("laminas", []) if l.get("visto")},
                "efectos": {k: rachas(v) for k, v in m.get("efectos", {}).items()}}          # rastro del motor: [desde, hasta] de cada racha en que el efecto se dibuja (el sonido del fuego entra con las llamas)
        if seco["cuadros"] != N: fallas.append(f"la medida en seco tiene {seco['cuadros']} fotogramas y la partitura {N}")
    elif (audio / "medida_en_seco.json").exists():
        seco = lee(audio / "medida_en_seco.json")

    K, post, V = {"N": N, "cierre": N}, {"impacto": [], "invertidos": [], "radiales": [], "claro": []}, None
    if (proy / "codigo" / "video.py").exists():
        if "--seco" in a: (sal / "medida_en_seco.json").write_text(json.dumps(seco, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")          # video.py la lee al cargarse
        s = importlib.util.spec_from_file_location("video", proy / "codigo" / "video.py"); V = importlib.util.module_from_spec(s); s.loader.exec_module(V)
        if hasattr(V, "claves"): K = {**K, **V.claves(seco, par)}
        if hasattr(V, "post"): post = V.post(K)
        for fila in filas:
            if fila["id"] in getattr(V, "SUBTITULO_DESDE", {}): fila["sub_f0"] = V.SUBTITULO_DESDE[fila["id"]]
            if fila["id"] in getattr(V, "SUBTITULO_HASTA", {}): fila["sub_f1"] = V.SUBTITULO_HASTA[fila["id"]]
    if "--seco" in a:
        seco["guion"] = getattr(V, "GUION", None)
        (sal / "medida_en_seco.json").write_text(json.dumps(seco, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    silencios = [{"tramo": t["n"], "fotogramas": t["fotogramas"], "silencio_s": t["sonido"]["silencio_s"], "nota": t["sonido"].get("nota", "")} for t in par["tramos"] if (t.get("sonido") or {}).get("silencio_s")]
    tl = {"version": par.get("version"), "codigo": par.get("codigo"), "fps": fps, "N": N, "duracion_s": round(N / fps, 2),
          "toma": tt["toma"], "toma_sha256": tt.get("sha256"), "voz": "voz_montada.wav", "fundido_ms": FUNDIDO * 1000, "ganancia_db": GANANCIA_DB,
          "voz_s": round(sum(l["dura_f"] for l in filas) / fps, 1), "lineas": filas, "K": K, "post": post, "silencios_escritos": silencios,
          "fallas": fallas, "avisos": avisos}
    (sal / "linea_de_tiempo.json").write_text(json.dumps(tl, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    (sal_prompt / "subtitulos.srt").write_text(srt(filas, "texto", fps), encoding="utf-8")
    (sal_prompt / "subtitulos_es.srt").write_text(srt(filas, "es", fps), encoding="utf-8")

    md = [f"# Línea de tiempo · {par.get('codigo', proy.name)} versión {par.get('version', '')} (voz montada desde una toma)", "",
          f"Escrita por `herramientas/montar_toma.py`. Toma: `{tt['toma']}` ({dur:.2f} s, sha256 `{str(tt.get('sha256'))[:12]}…`), sin regenerar ni acelerar.",
          f"Pieza: {N} fotogramas a {fps} f/s = {N / fps:.1f} s. Voz: {tl['voz_s']} s en {len(filas)} líneas. Fundido de {FUNDIDO * 1000:.0f} ms en cada corte; cada corte cae en silencio medido.",
          "Los `.srt` de `02_prompt/` son archivos de trabajo: no se suben a YouTube (el subtítulo va quemado en la imagen).", "",
          "| Línea | Quién | Tramo | Entra (f) | Sale (f) | Dura (s) | De la toma (s) | Margen antes / después (ms) | Nivel en el corte (dBFS) | Velocidad | Texto |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for l in filas:
        md.append(f"| {l['id']} | {l['quien']} | {l['tramo']} | {l['f0']} | {l['f1']} | {l['dura_f'] / fps:.2f} | {l['toma_s'][0]:.2f}–{l['toma_s'][1]:.2f} | {l['margen_s'][0] * 1000:.0f} / {l['margen_s'][1] * 1000:.0f} | {l['nivel_en_el_corte_db'][0]:.0f} / {l['nivel_en_el_corte_db'][1]:.0f} | {l['velocidad']}" + (f" ({l['estirado']})" if l.get('estirado') else "") + f" | {l['texto']} |")
    md += ["", "## Silencios escritos en la partitura", ""] + [f"- Tramo {s['tramo']} (f{s['fotogramas'][0]}–f{s['fotogramas'][1]}): {s['nota']}" for s in silencios]
    md += ["", "## Fotogramas con nombre (K)", "", ", ".join(f"{k} f{v}" for k, v in K.items()), ""]
    if V is not None and hasattr(V, "decisiones"): md += ["## Decisiones de montaje", ""] + V.decisiones(filas, K, N, fps)
    md += ["## Avisos y fallas del montaje", ""] + ([f"- NO PASA · {f}" for f in fallas] + [f"- AVISO · {f}" for f in avisos] or ["- ninguno"]) + [""]
    (sal / "linea_de_tiempo.md").write_text("\n".join(md), encoding="utf-8")
    for f in avisos: print("AVISO · " + f)
    for f in fallas: print("NO PASA · " + f)
    print(("PASA" if not fallas else "NO PASA") + f" · voz montada: {len(filas)} líneas de {tt['toma']} en {N} fotogramas ({tl['voz_s']} s de voz); {len(avisos)} avisos")
    sys.exit(1 if fallas else 0)


if __name__ == "__main__":
    main()
