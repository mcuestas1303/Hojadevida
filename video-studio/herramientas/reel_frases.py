"""Plantilla «reel de frases en red»: paisaje + título + frases unidas por una línea que se dibuja.

Uso:
    python herramientas/reel_frases.py <config.json>

El config (ver plantillas/reel_frases_ejemplo.json) trae:
    clip, musica, salida            rutas
    titulo                          texto arriba
    frases                          lista de 6 frases, en el orden en que se recorren
    bpm                             tempo de la música (las frases entran cada 4 tiempos)
    duracion                        segundos (por defecto 16)
    acento                          color de los puntos, "#RRGGBB" (por defecto dorado de amanecer)
    musica_desde                    segundo de la pista donde arranca (si empieza casi en silencio)
    tramo                           [inicio, fin] en segundos del clip que se usa (p. ej. para dejar
                                    fuera gente); se estira a la duración en cámara lenta

Recorrido fijo (zigzag): 1 → 2 (arriba), 2 → 3 (baja a la derecha), 3 → 4 (cruza al medio),
4 → 5 (baja a la izquierda), 5 → 6 (abajo). La estructura sigue a las plantillas en tendencia;
tipografía, color y movimiento son del estudio. Gratis: solo cv2, PIL y ffmpeg.
"""
import json, subprocess, sys, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
AQUI = os.path.dirname(os.path.abspath(__file__))
FUENTE = os.path.join(AQUI, "fuentes", "InterDisplay-Medium.otf")

# Puntos (x, y) y dónde va el texto respecto del punto: "arriba" o "abajo".
# Columnas en 330 y 750: la derecha queda fuera de los botones laterales de Instagram (x > ≈ 960).
NODOS = [((330, 700), "arriba"), ((750, 700), "arriba"), ((750, 1040), "abajo"),
         ((330, 1040), "arriba"), ((330, 1420), "abajo"), ((750, 1420), "abajo")]
R_PUNTO = 20  # la línea empieza y termina en el borde del punto, sin cruzarlo
OSCURO = 0.25  # cuánto se oscurece el fondo detrás del texto, para contraste ≥ 3:1 sobre cielo claro


def suave(t):
    t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)


def partir(txt, maxc=14):
    """Una línea si cabe; si no, dos líneas lo más parejas posible (nunca una palabra corta sola)."""
    pal = txt.split()
    if len(txt) <= maxc or len(pal) == 1:
        return [txt]
    mejor = min(range(1, len(pal)), key=lambda i: max(len(" ".join(pal[:i])), len(" ".join(pal[i:]))))
    return [" ".join(pal[:mejor]), " ".join(pal[mejor:])]


def capa(t, cfg, f_tit, f_fra, acento):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    beat = 60.0 / cfg["bpm"]; t0 = 3 * beat; paso = 4 * beat
    # título
    a = suave((t - beat) / 0.5)
    if a > 0:
        y = 380 + 20 * (1 - a)
        d.text((W / 2, y), cfg["titulo"].upper(), font=f_tit, fill=(255, 255, 255, int(255 * a)), anchor="mm")
    # líneas y nodos
    for i, ((x, y), lado) in enumerate(NODOS):
        ti = t0 + i * paso
        if i > 0:  # línea desde el nodo anterior, se dibuja en los 0,6 s previos
            (px, py), _ = NODOS[i - 1]
            k = suave((t - (ti - 0.6)) / 0.6)
            if k > 0:
                L = max(abs(x - px), abs(y - py)); ux, uy = (x - px) / L, (y - py) / L
                ax, ay = px + ux * R_PUNTO, py + uy * R_PUNTO
                bx, by = x - ux * R_PUNTO, y - uy * R_PUNTO
                d.line([(ax, ay), (ax + (bx - ax) * k, ay + (by - ay) * k)], fill=(255, 255, 255, 230), width=4)
        a = suave((t - ti) / 0.4)
        if a <= 0:
            continue
        r = 13 * (0.6 + 0.4 * a)
        d.ellipse([x - r - 5, y - r - 5, x + r + 5, y + r + 5], outline=(255, 255, 255, int(255 * a)), width=4)
        d.ellipse([x - r + 3, y - r + 3, x + r - 3, y + r - 3], fill=acento + (int(255 * a),))
        lin = partir(cfg["frases"][i]); lh = 58
        alto = lh * len(lin)
        y0 = (y - 34 - alto) if lado == "arriba" else (y + 34)
        dy = 12 * (1 - a) * (1 if lado == "arriba" else -1)
        for j, l in enumerate(lin):
            d.text((x, y0 + j * lh + lh / 2 + dy), l, font=f_fra, fill=(255, 255, 255, int(255 * a)), anchor="mm")
    # sombra suave para que se lea sobre el cielo claro
    alpha = img.split()[3]
    sombra = Image.new("RGBA", (W, H), (10, 8, 6, 0)); sombra.putalpha(alpha.filter(ImageFilter.GaussianBlur(8)).point(lambda v: min(255, int(v * 1.1))))
    # halo ancho detrás del título: queda en el cielo, la zona más clara (control de contraste ≥ 3:1)
    a_t = suave((t - beat) / 0.5)
    if a_t > 0:
        halo = Image.new("L", (W, H), 0); dh = ImageDraw.Draw(halo)
        y = 380 + 20 * (1 - a_t)
        dh.text((W / 2, y), cfg["titulo"].upper(), font=f_tit, fill=int(150 * a_t), anchor="mm", stroke_width=14, stroke_fill=int(150 * a_t))
        capa_h = Image.new("RGBA", (W, H), (10, 8, 6, 0)); capa_h.putalpha(halo.filter(ImageFilter.GaussianBlur(22)))
        sombra = Image.alpha_composite(capa_h, sombra)
    return Image.alpha_composite(sombra, img)


def volumen(musica, dur, desde=0.0):
    """Ganancia fija para llegar a ≈ −14 LUFS (una pasada de loudnorm deja ≈ −12,8)."""
    o = subprocess.run(["ffmpeg", "-hide_banner", "-ss", str(desde), "-t", str(dur), "-i", musica, "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    import re
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", o)
    return f"volume={-14 - float(m[-1]):.2f}dB," if m else ""


def main(ruta):
    cfg = json.load(open(ruta, encoding="utf-8"))
    base = os.path.dirname(os.path.abspath(ruta))
    p = lambda k: cfg[k] if os.path.isabs(cfg[k]) else os.path.join(base, cfg[k])
    dur = float(cfg.get("duracion", 16)); n = int(dur * FPS)
    ac = cfg.get("acento", "#F2A541").lstrip("#"); acento = tuple(int(ac[i:i + 2], 16) for i in (0, 2, 4))
    f_tit = ImageFont.truetype(FUENTE, 78); f_fra = ImageFont.truetype(FUENTE, 50)
    cap = cv2.VideoCapture(p("clip")); fps_c = cap.get(cv2.CAP_PROP_FPS) or 30
    tmp = p("salida") + ".tmp.mp4"
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "slow", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    t_ini, t_fin = cfg.get("tramo", [0, dur])  # tramo útil del clip; se estira o encoge a la duración
    # velo oscuro detrás de la zona de texto (y ≈ 280–1650), con bordes suaves
    yy = np.arange(H, dtype=np.float32)
    velo = np.clip(np.minimum((yy - 60) / 320, (1760 - yy) / 260), 0, 1) ** 1.5  # borde largo, sin franja
    velo = (1 - OSCURO * velo)[:, None, None]
    # cámara lenta con compensación de movimiento (minterpolate): sin cuadros mezclados ni rocas dobles
    estirado = p("salida") + ".clip.mp4"
    k_lento = dur / (t_fin - t_ini)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t_ini), "-t", str(t_fin - t_ini), "-i", p("clip"), "-an",
                    "-vf", f"setpts={k_lento:.5f}*PTS,minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1",
                    "-c:v", "libx264", "-crf", "14", "-preset", "fast", estirado], check=True)
    cap.release(); cap = cv2.VideoCapture(estirado); src = None
    for k in range(n):
        t = k / FPS
        ok, nuevo = cap.read()
        if ok:
            src = nuevo
        h0, w0 = src.shape[:2]; s = max(W / w0, H / h0) * (1.0 + 0.06 * t / dur)  # acercamiento lento
        fr = cv2.resize(src, (int(w0 * s + 1), int(h0 * s + 1)), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
        y = (fr.shape[0] - H) // 2; x = (fr.shape[1] - W) // 2; fr = fr[y:y + H, x:x + W] * velo
        ov = np.asarray(capa(t, cfg, f_tit, f_fra, acento)).astype(np.float32)
        a = ov[..., 3:4] / 255.0
        out = fr.astype(np.float32) * (1 - a) + ov[..., 2::-1] * a
        fade = min(1.0, (dur - t) / 0.8)  # salida a negro con la música
        ff.stdin.write((out * max(fade, 0)).astype(np.uint8).tobytes())
    ff.stdin.close(); ff.wait()
    desde = float(cfg.get("musica_desde", 0))  # arrancar la pista donde ya se oye (mejor en un múltiplo del tiempo)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-ss", str(desde), "-i", p("musica"), "-t", str(dur),
                    "-af", f"afade=t=in:d=0.3,afade=t=out:st={dur - 0.8}:d=0.8,{volumen(p('musica'), dur, desde)}alimiter=limit=0.84:level=false", "-ar", "48000",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", p("salida")], check=True)
    cap.release(); os.remove(tmp); os.remove(estirado); print("listo:", p("salida"))


if __name__ == "__main__":
    main(sys.argv[1])
