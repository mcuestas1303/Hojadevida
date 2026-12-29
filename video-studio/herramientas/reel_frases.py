"""Plantilla «reel de frases en red»: paisaje + título + frases unidas por una línea que se dibuja.

Uso:
    python herramientas/reel_frases.py <config.json>

El config (ver plantillas/reel_frases_ejemplo.json) trae:
    clip, musica, salida            rutas
    titulo                          texto arriba
    frases                          lista de 6 frases, en el orden en que se recorren
    duracion                        segundos (por defecto 15,2, lo que dura la plantilla)
    firma                           cuenta que va abajo, p. ej. "@cuenta" (opcional)
    disposicion                     (opcional) posiciones de otra plantilla; por defecto «No es suerte»
    musica_desde                    segundo de la pista donde arranca (si empieza casi en silencio)
    tramo                           [inicio, fin] en segundos del clip que se usa (p. ej. para dejar
                                    fuera gente); se estira a la duración en cámara lenta

Copia la plantilla tal como se ve: texto, líneas y puntos quietos todo el video, en las posiciones
medidas; solo corre el clip de fondo. Recorrido en zigzag: 1 → 2 (arriba), 2 → 3 (baja a la derecha),
3 → 4 (cruza al medio), 4 → 5 (baja a la izquierda), 5 → 6 (abajo). La letra es la del estudio
(Inter Display). Gratis: solo cv2, PIL y ffmpeg. El control `comparar_con_plantilla.py` mide el
resultado contra la disposición.
"""
import json, subprocess, sys, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
AQUI = os.path.dirname(os.path.abspath(__file__))
FUENTE = os.path.join(AQUI, "fuentes", "InterDisplay-Medium.otf")

# Disposición medida cuadro a cuadro en la vista previa de la plantilla «No es suerte»
# (CapCut 7681836662057405712, 720×1280 llevado a 1080×1920; 2026-12-29). Todo el texto está
# en pantalla del primer al último cuadro; solo se mueve el clip de fondo. Un config puede
# traer su propia "disposicion" con estas mismas claves si copia otra plantilla.
DISPOSICION = {
    "titulo_y": 369, "titulo_ancho": 366,
    # [x, y, lado del texto, x del centro del texto si no va centrado bajo el punto]
    "nodos": [[357, 644, "arriba"], [822, 644, "arriba"], [822, 1010, "abajo"],
              [357, 1010, "arriba", 336], [357, 1397, "abajo"], [822, 1397, "abajo", 790]],
    "frase_ancho": 204, "frase_ancho_texto": "decisiones",  # ancho medido de esa palabra
    "interlinea": 46, "separacion": 49,  # del centro del punto al centro de la línea de texto más cercana
    "firma_y": 1706, "firma_ancho": 310,
    # punto: aro blanco de ≈ 47 px (grosor 6), hueco transparente y disco blanco de ≈ 28 px
    "aro": 47, "aro_grosor": 6, "disco": 28,
}
R_PUNTO = 23  # la línea empieza y termina en el borde del aro
OSCURO = 0.25  # velo suave detrás del texto, para contraste ≥ 3:1 sobre cielo claro


def partir(txt, maxc=14):
    """Una línea si cabe; si no, dos líneas lo más parejas posible (nunca una palabra corta sola)."""
    pal = txt.split()
    if len(txt) <= maxc or len(pal) == 1:
        return [txt]
    mejor = min(range(1, len(pal)), key=lambda i: max(len(" ".join(pal[:i])), len(" ".join(pal[i:]))))
    return [" ".join(pal[:mejor]), " ".join(pal[mejor:])]


def a_medida(texto, ancho, maximo=120):
    """Tamaño de letra con el que `texto` mide `ancho` px."""
    for t in range(maximo, 10, -1):
        f = ImageFont.truetype(FUENTE, t)
        if f.getlength(texto) <= ancho:
            return f
    return ImageFont.truetype(FUENTE, 11)


def capa(cfg, disp):
    """Capa fija de texto, líneas y puntos (igual en todos los cuadros, como la plantilla)."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    titulo = cfg["titulo"].upper()
    f_tit = a_medida(titulo, disp["titulo_ancho"])
    f_fra = a_medida(disp["frase_ancho_texto"], disp["frase_ancho"])
    nodos = disp["nodos"]
    # negrita: la plantilla la usa; con Inter Display Medium se engrosa con un trazo del mismo blanco
    d.text((W / 2, disp["titulo_y"]), titulo, font=f_tit, fill=(255, 255, 255, 255), anchor="mm", stroke_width=2, stroke_fill=(255, 255, 255, 255))
    for i in range(1, len(nodos)):  # recorrido en zigzag, de borde a borde de cada punto
        (px, py), (x, y) = nodos[i - 1][:2], nodos[i][:2]
        L = max(abs(x - px), abs(y - py)); ux, uy = (x - px) / L, (y - py) / L
        d.line([(px + ux * R_PUNTO, py + uy * R_PUNTO), (x - ux * R_PUNTO, y - uy * R_PUNTO)], fill=(255, 255, 255, 235), width=3)
    lh, sep = disp["interlinea"], disp["separacion"]
    ra, rd, g = disp["aro"] / 2, disp["disco"] / 2, disp["aro_grosor"]
    for nodo, frase in zip(nodos, cfg["frases"]):
        x, y, lado = nodo[:3]; xt = nodo[3] if len(nodo) > 3 else x
        d.ellipse([x - ra, y - ra, x + ra, y + ra], outline=(255, 255, 255, 255), width=g)  # aro
        d.ellipse([x - rd, y - rd, x + rd, y + rd], fill=(255, 255, 255, 255))             # disco
        lin = partir(frase)
        for j, l in enumerate(lin):
            yc = (y - sep - (len(lin) - 1 - j) * lh) if lado == "arriba" else (y + sep + j * lh)
            d.text((xt, yc), l, font=f_fra, fill=(255, 255, 255, 255), anchor="mm")
    f_fi = a_medida(cfg["firma"], disp["firma_ancho"]) if cfg.get("firma") else None
    if f_fi:
        d.text((W / 2, disp["firma_y"]), cfg["firma"], font=f_fi, fill=(255, 255, 255, 235), anchor="mm")
    # sombra pegada a las letras y halo ancho detrás del título (el título cae sobre el cielo, la zona más clara)
    alpha = img.split()[3]
    sombra = Image.new("RGBA", (W, H), (10, 8, 6, 0)); sombra.putalpha(alpha.filter(ImageFilter.GaussianBlur(8)).point(lambda v: min(255, int(v * 1.1))))
    halo = Image.new("L", (W, H), 0)
    dh = ImageDraw.Draw(halo)
    dh.text((W / 2, disp["titulo_y"]), titulo, font=f_tit, fill=150, anchor="mm", stroke_width=14, stroke_fill=150)
    if f_fi:  # la firma cae sobre suelo claro: mismo halo (contraste ≥ 3:1)
        dh.text((W / 2, disp["firma_y"]), cfg["firma"], font=f_fi, fill=170, anchor="mm", stroke_width=12, stroke_fill=170)
    capa_h = Image.new("RGBA", (W, H), (10, 8, 6, 0)); capa_h.putalpha(halo.filter(ImageFilter.GaussianBlur(22)))
    return Image.alpha_composite(Image.alpha_composite(capa_h, sombra), img)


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
    dur = float(cfg.get("duracion", 15.2)); n = int(dur * FPS)
    disp = dict(DISPOSICION, **cfg.get("disposicion", {}))
    ov = np.asarray(capa(cfg, disp)).astype(np.float32); a = ov[..., 3:4] / 255.0; tinta = ov[..., 2::-1] * a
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
    k_lento = dur / (t_fin - t_ini) * 1.02  # 2 % de margen: minterpolate no deja cuadros repetidos al final
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t_ini), "-t", str(t_fin - t_ini), "-i", p("clip"), "-an",
                    "-vf", f"setpts={k_lento:.5f}*PTS,minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1",
                    "-c:v", "libx264", "-crf", "14", "-preset", "fast", estirado], check=True)
    cap.release(); cap = cv2.VideoCapture(estirado); src = None
    for k in range(n):
        t = k / FPS
        ok, nuevo = cap.read()
        if ok:
            src = nuevo
        h0, w0 = src.shape[:2]; s = max(W / w0, H / h0)  # sin acercamiento: la plantilla no lo tiene
        fr = cv2.resize(src, (int(w0 * s + 1), int(h0 * s + 1)), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
        y = (fr.shape[0] - H) // 2; x = (fr.shape[1] - W) // 2; fr = fr[y:y + H, x:x + W] * velo
        out = fr.astype(np.float32) * (1 - a) + tinta
        ff.stdin.write(out.astype(np.uint8).tobytes())
    ff.stdin.close(); ff.wait()
    desde = float(cfg.get("musica_desde", 0))  # arrancar la pista donde ya se oye (mejor en un múltiplo del tiempo)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-ss", str(desde), "-i", p("musica"), "-t", str(dur),
                    "-af", f"afade=t=in:d=0.3,afade=t=out:st={dur - 0.8}:d=0.8,{volumen(p('musica'), dur, desde)}alimiter=limit=0.84:level=false", "-ar", "48000",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", p("salida")], check=True)
    cap.release(); os.remove(tmp); os.remove(estirado); print("listo:", p("salida"))


if __name__ == "__main__":
    main(sys.argv[1])
