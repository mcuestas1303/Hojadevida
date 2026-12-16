"""Une tramos ya pintados y subtitulados (los que arma `armar_tramo.py`) en una sola pieza, sin repintar. Gratis.

La voz se coloca una vez sobre la pieza entera y los sonidos salen de las marcas de todos los tramos juntas: el
ambiente de un tramo que sigue en el siguiente suena de corrido, sin arrancar de nuevo en cada unión.

Uso: python herramientas/unir_tramos.py <lista.json> <salida.mp4>
lista.json: {"proyecto": "…", "tramos": [{"video": "….mp4", "desde": 0, "n": 680, "eventos": [["….json", 0], …]}, …]}
  desde, n: fotogramas que se usan de ese video · eventos: medidas del motor y su fotograma de arranque DENTRO DE LA PIEZA
  salta (opcional, por tramo): 1 cambia su primer fotograma por el segundo (el motor pinta el primero en la pose de arranque) sin mover nada más
  sonidos (opcional): [{"nombre": "paso", "cuadro": 326, "hasta": null}, …] lo que se ve y el motor no marcó
  cambia (opcional): {"2677": "firma_ida"} otro sonido para la marca de ese fotograma · baja (opcional): [[f0, f1, dB], …] en efectos
  niveles (opcional): {"paso": 8, …} dB que se suman al nivel propio de ese sonido, para que se oiga bajo la voz
  musica (opcional): secciones de `musica_por_tramos.py`; con música la mezcla sale a −14 LUFS
Comprueba: total de fotogramas, que cada unión sea el fotograma que toca y que cada línea de la voz entre completa.
"""
import json, subprocess, sys, wave
from pathlib import Path
import numpy as np

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import musica_por_tramos as MT
import nivelar_voz as NV
import sonidos_de_accion as SA

FPS, SR = 30, 48000


def cuadro(v, k):      # un fotograma exacto, chico y en gris, para comparar
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0, k - 0.5) / FPS:.5f}", "-i", str(v), "-frames:v", "1", "-vf", "scale=480:270,format=gray", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.uint8).astype(float)


def main():
    c = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); sal = Path(sys.argv[2]); T = c["tramos"]; N = sum(t["n"] for t in T)
    aud = Path(c["proyecto"]) / "05_audio"; lee = lambda f: json.loads((aud / f).read_text(encoding="utf-8"))["lineas"]
    marcas = []
    for t in T:
        for ruta, f0 in t["eventos"]:
            for m in json.loads(Path(ruta).read_text(encoding="utf-8"))["medidas"]["marcas"]:
                m = {**m, "f0": m["f0"] + f0, "f1": m["f1"] + f0}; p = next((q for q in marcas if q["nombre"] == m["nombre"] and q["nombre"].startswith("bajo_") and m["f0"] - q["f1"] <= 2), None)
                if p: p["f1"] = max(p["f1"], m["f1"])
                else: marcas.append(m)
    ev = SA.eventos_de_marcas(marcas)
    if SA.faltan(marcas, ev): raise SystemExit(f"NO PASA: marcas sin sonido: {SA.faltan(marcas, ev)}")
    for e in ev: e["nombre"] = c.get("cambia", {}).get(str(e["cuadro"]), e["nombre"])
    ev = sorted(ev + [{"hasta": None, **s} for s in c.get("sonidos", ())], key=lambda e: e["cuadro"])
    with wave.open(str(aud / "toma_voz.wav")) as w: sr0, ch = w.getframerate(), w.getnchannels(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
    x = x.reshape(-1, ch).mean(axis=1)
    if sr0 != SR: x = np.interp(np.arange(int(len(x) * SR / sr0)) * sr0 / SR, np.arange(len(x)), x)
    x = NV.lista(x, SR)          # un susurro no obliga a subir el volumen (dueño, 2026-12-16)
    toma = {l["n"]: l for l in lee("tiempos_de_toma.json")}; voz = np.zeros(int(N / FPS * SR)); fin = 0; fallas = []
    for l in lee("tiempos_para_acciones.json"):
        t0, t1 = toma[l["n"]]["t0"], toma[l["n"]]["t1"]; i = int(l["f0"] / FPS * SR)
        # aire a los lados (hasta 0,15 s antes y 0,25 s después, nunca más de la mitad de la pausa): el recorte justo se comía la «Wh» y la cola de la última palabra
        an = max([q["t1"] for q in toma.values() if q["t1"] <= t0] + [0]); de = min([q["t0"] for q in toma.values() if q["t0"] >= t1] + [len(x) / SR])
        a0, a1 = min(0.15, (t0 - an) / 2, i / SR), min(0.25, (de - t1) / 2); s = x[int((t0 - a0) * SR):int((t1 + a1) * SR)].copy(); i -= int(a0 * SR); k = int(0.02 * SR)
        s[:k] *= np.linspace(0, 1, k); s[-k:] *= np.linspace(1, 0, k)
        if i + int(a0 * SR) < fin or i + len(s) > len(voz): fallas.append(f"la línea {l['n']} se pisa con la anterior o se sale")
        voz[i:i + len(s)] += s[:len(voz) - i]; fin = i + len(s) - int(a1 * SR)
    for k, dB in c.get("niveles", {}).items(): SA.NIVEL[k] += dB
    fx = SA.pista(ev, N, SR); r = int(0.2 * SR)
    for a, b, dB in c.get("baja", ()):
        m = np.zeros(len(fx)); m[int(a / FPS * SR):int(b / FPS * SR)] = 1; fx = fx * 10 ** (dB * MT.suaviza(m, r) / 20)
    k = int(0.06 * SR); e = MT.suaviza(np.abs(voz), k)
    mez = np.clip(voz + fx * (1 - 0.5 * np.clip(e / 0.05, 0, 1)), -0.98, 0.98); wv = sal.with_suffix(".wav"); medidas = None
    if c.get("musica"):
        mez, medidas = MT.mezclar(voz, fx, MT.pista(c["musica"], N), wv)
        if abs(medidas["lufs"] + 14) > 0.5 or medidas["pico_dbtp"] > -1: fallas.append(f"la mezcla no da: {medidas}")
        if not 13 <= medidas["voz_sobre_musica_lu"] <= 19: fallas.append("la música queda demasiado cerca o lejos de la voz")
    with wave.open(str(wv), "w") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mez * 32767).astype(np.int16).tobytes())
    ent = sum((["-i", t["video"]] for t in T), []); fil = "".join(f"[{i}:v]trim=start_frame={t['desde'] + t.get('salta', 0)}:end_frame={t['desde'] + t['n']},setpts=PTS-STARTPTS,tpad=start={t.get('salta', 0)}:start_mode=clone[v{i}];" for i, t in enumerate(T))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ent, "-i", str(wv), "-filter_complex", fil + "".join(f"[v{i}]" for i in range(len(T))) + f"concat=n={len(T)}:v=1[v]", "-map", "[v]", "-map", f"{len(T)}:a",
                    "-r", str(FPS), "-c:v", "libx264", "-crf", "15", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(sal)], check=True); wv.unlink()
    n = int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", str(sal)], capture_output=True, text=True).stdout.strip().strip(","))
    if n != N: fallas.append(f"salieron {n} fotogramas y tocaban {N}")
    f, un = 0, []
    for t in T:
        for g, h in ((f, t["desde"] + t.get("salta", 0)), (f + t["n"] - 1, t["desde"] + t["n"] - 1)):
            d = float(np.abs(cuadro(sal, g) - cuadro(t["video"], h)).mean()); un.append((g, round(d, 2)))
            if d > 1.5: fallas.append(f"el fotograma {g} no es el que toca (diferencia {d:.1f})")
        f += t["n"]
    print(json.dumps({"fotogramas": n, "segundos": round(n / FPS, 2), "pico": round(float(np.abs(mez).max()), 2), "mezcla": medidas, "bordes": un, "sonidos": [(q["cuadro"], q["nombre"]) for q in ev], "fallas": fallas}, ensure_ascii=False)); sys.exit(bool(fallas))


if __name__ == "__main__":
    main()
