"""Control previo a la revisión: ¿el reel es igual a la plantilla que copia?

Uso:
    python herramientas/comparar_con_plantilla.py <config.json>

Lee la ficha del reel (la misma de reel_frases.py) y mide la pieza terminada contra la plantilla:
  1. Duración: la de la plantilla («plantilla_duracion» en la ficha; por defecto 15,2 s), ± 0,2 s.
  2. Texto quieto de punta a punta: en el primer y el último cuadro están el título y los seis puntos
     en las posiciones medidas (si la plantilla muestra todo desde el inicio, el reel también).
  3. Final sin cuadros congelados.
No mide forma de los puntos, peso de la letra ni centrado de cada frase: eso lo compara el equipo
contra la vista previa de la plantilla.
Si algo no coincide, sale con código 1 y la pieza no pasa a revisión del equipo.
"""
import json, os, subprocess, sys
import numpy as np, cv2

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_frases import DISPOSICION  # noqa: E402

TOL_DUR = 0.2


def cuadro(video, t):
    cap = cv2.VideoCapture(video); cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = cap.read(); cap.release()
    return f if ok else None


def blanco(f, x, y, r):
    zona = f[max(0, y - r):y + r, max(0, x - r):x + r]
    return float((zona.min(axis=2) > 225).mean())


def main(ruta):
    cfg = json.load(open(ruta, encoding="utf-8"))
    base = os.path.dirname(os.path.abspath(ruta))
    video = cfg["salida"] if os.path.isabs(cfg["salida"]) else os.path.join(base, cfg["salida"])
    disp = dict(DISPOSICION, **cfg.get("disposicion", {}))
    meta = float(cfg.get("plantilla_duracion", 15.2))
    fallas = []
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video],
                               capture_output=True, text=True).stdout.strip())
    print(f"duración: {dur:.2f} s · plantilla {meta:.2f} s")
    if abs(dur - meta) > TOL_DUR:
        fallas.append(f"dura {dur:.2f} s y la plantilla {meta:.2f} s (tolerancia ± {TOL_DUR} s)")
    for nombre, t in (("primer cuadro", 0.02), ("último cuadro", dur - 0.08)):
        f = cuadro(video, t)
        if f is None:
            fallas.append(f"no se pudo leer el {nombre}"); continue
        puntos = [blanco(f, n[0], n[1], 10) for n in disp["nodos"]]
        tit = blanco(f, 540, disp["titulo_y"], 30)
        faltan = [i + 1 for i, v in enumerate(puntos) if v < 0.5]
        print(f"{nombre}: puntos {['%.2f' % v for v in puntos]} · título {tit:.2f}")
        if faltan:
            fallas.append(f"{nombre}: faltan los puntos {faltan} en su lugar")
        if tit < 0.05:
            fallas.append(f"{nombre}: no está el título en y = {disp['titulo_y']}")
    a, b = cuadro(video, dur - 0.1), cuadro(video, dur - 0.04)  # final congelado
    if a is not None and b is not None and np.abs(a.astype(int) - b.astype(int)).mean() < 0.3:
        fallas.append("los últimos cuadros están congelados (cuadros repetidos al final)")
    if fallas:
        print("NO PASA:\n- " + "\n- ".join(fallas)); sys.exit(1)
    print("PASA: igual a la plantilla en duración, posiciones y texto quieto de punta a punta.")


if __name__ == "__main__":
    main(sys.argv[1])
