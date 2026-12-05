"""PLANTILLA (los valores de ejemplo son los del short 4, TIN-EN-S-004). Se copia a <proyecto>/codigo/video.py y se cambia SOLO lo de este video.

Lo propio de este video para la capa fija del canal (`herramientas/componer_canal.py`) y para el control.

Es el ÚNICO archivo de composición que se escribe por video. Todo lo demás (firma del lápiz bumerán, subtítulos quemados,
tarjeta de datos, cuadros de impacto, control de encuadre, hojas) es común y vive en `herramientas/`.

Opcionales (ejemplo completo con paleta de noche, barras de medida y voz colocada en una animática fija: el `video.py` del short 5,
`proyectos/2026-11-26_tin_y_tan_gta_6_on_pc/codigo/video.py`): `ESTILO`, `PICO_PX`, `SUBTITULO_DESDE`; en `sonido()`: `musica="tic"` con `tic`,
`tope_bajo_voz`, `niveles`.
"""
NOMBRE = "tin_y_tan_short04"          # nombre del archivo de salida
VERSION = "v5_sello"
FECHA_SELLO = "Nov 27, 2026"          # fecha de la relectura del remate; se actualiza el día de publicar

# Portada (fotograma 0 del motor): dónde quedan el objeto del tema y las caras, en píxeles (x0, y0, x1, y1)
PORTADA_GEO = dict(objeto=(320, 782, 760, 1039), cara_tan=(121, 1201, 303, 1364), cara_tin=(741, 1163, 944, 1364))

# Medidas del motor (eventos.json) donde cae cada cuadro de impacto, en orden
IMPACTOS_PX = ("impacto_estante_px", "impacto_mostrador_px", "impacto_tele_px")


def portada(R):
    return (R(150, ("GTA 7", "subr"), "?"), R(92, "Facts, Checked"))


# Capa de datos: (entra, sale, y del tope, renglones, nombre). Un dato a la vez. «tarjeta N» = tarjeta que crece un renglón.
# K = fotogramas clave y L = líneas de voz de 05_audio/linea_de_tiempo.json.
def datos(K, L, R, FECHA_SELLO):
    d = []
    r1 = R(64, ("GTA", "subr"), " = ", ("Grand Theft Auto", "subr"))
    r2 = R(60, "a game series · ", ("since 1997", "placa"))
    r3 = R(60, "made today by ", ("Rockstar Games", "subr"))
    f2 = L["T2"]["f0"] + int(0.62 * L["T2"]["dura_f"])            # cuando se dice el año
    fuera = K["K3"] - 8
    f3 = L["T3"]["f0"] + 2                                        # la tarjeta crece un renglón con cada dato; los anteriores no se mueven
    d += [(L["T1"]["f0"] + 2, f2, 404, (r1,), "tarjeta 1"), (f2, f3, 404, (r1, r2), "tarjeta 2"), (f3, fuera, 404, (r1, r2, r3), "tarjeta 3")]
    d.append((K["K3"] + 24, L["T5"]["f0"] - 2, 410, (R(132, ("GTA 6", "subr")), R(62, "out since ", ("Nov 19, 2026", "placa"))), "GTA 6"))
    d.append((L["T5"]["f0"] + 2, L["C"]["f0"] - 2, 430, (R(74, "the ", ("sixth", "placa"), " numbered game"),), "sexto"))
    d.append((L["T6"]["f0"] + 2, L["T6"]["f1"], 430, (R(88, "rated M · ", ("17 and over", "placa")),), "rated M"))
    d.append((L["T8"]["f0"] + 2, K["carrera"] - 2, 440, (R(60, "from GTA 5 to GTA 6"),), "de 5 a 6"))
    d.append((K["radiales"] + 31, L["B"]["f1"] - 6, 400, (R(106, ("13 years, 63 days", "placa")), R(54, "GTA 5: Sep 17, 2013"), R(54, "GTA 6: Nov 19, 2026")), "la cuenta"))
    d.append((L["T10"]["f0"] + 2, K["cierre"] - 2, 397, (R(84, ("GTA 7", "subr"), ":"), R(104, ("not announced", "placa")), R(50, (f"as of {FECHA_SELLO}", "sello"))), "respuesta"))
    return d


# Control de encuadre (herramientas/control_encuadre.py)
CONTROL = dict(titulo="short 4, versión 5", contactos=9,
               detalle=("P11", "P12b", "P4 ", "P9 ", "P13", "P18"))           # detalle, impacto y héroe: el encuadre corta a propósito


# ====================================================================== Línea de tiempo (herramientas/linea_de_tiempo.py)
TITULO_CORTO = "short 4"
GUION = "tin_en_s_004"                # el motor lee guiones/<GUION>.tiempos.json
TEMPO, RESPIRO = 1.10, 2              # velocidad de la voz; respiro entre líneas, en fotogramas
DURACION_F = (900, 990)               # el video dura entre 30 y 33 s
TAN, TIN = "voz_tan_zelda.wav", "voz_tin_kevin.wav"

# id, quién, texto del guion (inglés), subtítulo (español), archivo, tramos [(desde, hasta, pausa antes en s)], fundido final
LINEAS = [
    ("A", "Tan", "Will there be a GTA 7?", "¿Habrá un GTA 7?", TAN, [(0.449, 2.061, None)], None),
    ("T1", "Tin", "GTA is short for Grand Theft Auto:", "GTA es Grand Theft Auto:", TIN, [(1.106, 4.121, None)], None),
    ("T2", "Tin", "a game series that started in 1997,", "una serie de juegos que empezó en 1997", TIN, [(4.668, 7.387, None)], None),
    ("T3", "Tin", "made today by Rockstar Games.", "y que hoy hace Rockstar Games.", TIN, [(7.998, 8.830, None), (9.157, 10.520, 0.09)], None),
    ("T4", "Tin", "GTA 6 came out on November 19, 2026.", "GTA 6 salió el 19 de noviembre de 2026.", TIN,
     [(11.448, 12.644, None), (13.086, 14.646, 0.08), (15.010, 16.095, 0.08)], None),
    ("T5", "Tin", "It's the sixth numbered game.", "Es el sexto juego numerado.", TIN, [(16.573, 17.443, None), (17.807, 18.637, 0.07)], None),
    ("C", "Tan", "Subscribe. We check the facts.", "Suscríbete. Aquí comprobamos los datos.", TAN, [(5.416, 6.285, None), (7.031, 8.300, 0.16)], 0.10),
    ("T6", "Tin", "Rated M: seventeen and over.", "Clasificación M: mayores de 17.", TIN, [(19.176, 19.920, None), (20.249, 21.513, 0.15)], None),
    ("T8", "Tin", "From GTA 5 to GTA 6:", "De GTA 5 a GTA 6:", TIN, [(25.107, 26.275, None), (26.558, 27.586, 0.09)], None),
    ("T9", "Tin", "thirteen years and sixty-three days.", "trece años y sesenta y tres días.", TIN, [(28.105, 29.324, None), (29.673, 31.822, 0.12)], None),
    ("B", "Tan", "So, GTA 7?", "¿Y GTA 7?", TAN, [(2.815, 3.286, None), (3.574, 4.612, 0.16)], None),
    ("T10", "Tin", "Rockstar hasn't announced one. As of today.", "Rockstar no ha anunciado ninguno. Hasta hoy.", TIN,
     [(32.266, 34.050, None), (34.514, 35.393, 0.22)], 0.04),
]
QUITADA = ("T7", "Tin", "Each numbered game tells a new story.", (22.460, 24.657))



def plan(d, corte, G=RESPIRO):
    """d: {id: fotogramas (techo)}; corte: {id: [fotograma relativo de cada tramo]}. Devuelve (inicio de cada línea, K)."""
    L, K = {}, {}
    L["A"] = 14
    K["rival_entra"], K["rival_crece"], K["pisoton"] = 30, 46, 60
    K["K1"] = 82; L["T1"] = 84
    e = lambda i: L[i] + d[i]
    K["K2"] = max(144, e("T1") + G - 2); L["T2"] = K["K2"] + 2
    L["T3"] = e("T2") + G
    K["rival_ataca"] = L["T3"] + 14          # el brazo pasa de largo; Tin se agacha 2 f antes
    K["cartel"] = L["T3"] + 8                # el rival parte el cartel con el brazo al cargar
    K["salto_mostrador"] = L["T3"] + 32
    K["K3"] = max(e("T3") + G - 2, K["salto_mostrador"] + 26); L["T4"] = K["K3"] + 2
    L["T5"] = e("T4") + G; K["dibuja_baston"] = L["T5"]
    L["C"] = e("T5") + G
    K["dibuja_espada"] = L["C"] + corte["C"][1] + 2   # después de «Subscribe.»: el plano vuelve al general
    K["KB"] = max(e("C") + G - 2, K["dibuja_espada"] + 30); L["T6"] = K["KB"] + 2
    K["K4"] = L["T6"] + corte["T6"][1] - 2   # el bastón cae justo antes de «seventeen and over»
    assert K["K4"] - 12 >= K["KB"] + 6, "no cabe la anticipación del bastón tras el bloqueo"
    K["tele_punta"] = K["KB"] + 14
    K["K5"] = max(e("T6") + G - 2, K["K4"] + 38); L["T8"] = K["K5"] + 2
    K["mazo"] = K["K5"] - 26                                   # Tin añade el bloque (8 f) y lo lanza (5 f), sobre el final de la línea
    K["carrera"] = max(e("T8") - 8, K["K5"] + 46)
    K["KR"] = K["carrera"] + 23
    assert K["KR"] - 6 >= e("T8"), "la pausa del remate pisa la voz"
    K["tele_choque"] = K["KR"] + 21; K["invertidos"] = K["KR"] + 23; K["radiales"] = K["KR"] + 25; K["claro"] = K["KR"] + 30
    K["bola"] = K["KR"] + 34; K["enfria"] = K["KR"] + 45
    L["T9"] = K["KR"] + 44
    L["B"] = e("T9") + G
    K["K6"] = max(e("B") + G - 2, L["B"] + 14); L["T10"] = K["K6"] + 2
    K["implosion"] = K["K6"] + 2; K["implosion_fin"] = K["K6"] + 19
    K["armas_gotas"] = K["K6"] + 22; K["asterisco"] = K["K6"] + 32; K["escurre"] = K["K6"] + 40; K["escurre_fin"] = K["K6"] + 55
    K["lapiz_a_tan"] = K["K6"] + 57
    N = max(K["K6"] + 64 + 30, e("T10") + 17)
    K["N"] = N; K["cierre"] = N - 30
    return L, K


PORTADA = dict(cx=0.0, z=0.0, D=8.66, h=2.03)       # suelo de z = 0 en y = 1651 px y el televisor en y ≈ 780–1040 (medidas de portada)


def post(K):
    """Fotogramas de los efectos de composición (cuadros de impacto, invertidos, radiales, claro)."""
    return {"impacto": [K["K1"] + 18, K["K1"] + 19, K["K3"] + 22, K["K3"] + 23, K["tele_punta"], K["tele_punta"] + 1],
            "invertidos": [K["invertidos"], K["invertidos"] + 1], "radiales": list(range(K["radiales"], K["radiales"] + 5)),
            "claro": list(range(K["claro"], K["claro"] + 4))}


def decisiones(filas, K, N, FPS=30):
    """Decisiones del equipo de este video, para linea_de_tiempo.md."""
    sus = next(f for f in filas if f["id"] == "C")
    return [
           "1. **Se quita «Each numbered game tells a new story.»** Con todas las frases el video medía ≈ 34 a 35 s (la voz de",
           "   Tin salió ≈ 2,8 s más larga que la estimada). Es la primera del orden de recorte de la dirección (sección 2) y la",
           "   de fuente más débil. **El golpe del bastón (4) se conserva**: cae en «seventeen and over», como respuesta al",
           "   bloqueo, y deja los siete golpes y la mecha del televisor.",
           f"2. **La suscripción va en f{sus['f0']}–f{sus['f1']} ({sus['f0'] / FPS:.1f} s; {100 * sus['f0'] / N:.0f} % del video), no al cierre.**",
           "   `PARAMETROS.md` («Pedir la suscripción», a prueba desde el 2026-11-26; el dueño lo confirmó hoy): una vez, con voz,",
           "   antes del final, en la primera mitad y pegada al dato fuerte. Va justo después de «GTA 6 came out on November 19,",
           "   2026. It's the sixth numbered game.» (el dato del título), en el único hueco donde Tin no habla y no hay contacto:",
           "   mientras el rival dibuja su espada. No lleva texto en pantalla (solo su subtítulo). El cierre queda con la firma.",
           "3. **«So, GTA 7?» la dice Tan** (D2 de la dirección) y el remate «Rockstar hasn't announced one. As of today.» termina",
           f"   en f{filas[-1]['f1']} (c −{N - filas[-1]['f1']}; la firma pide c −17 o antes).",
           "4. **Respiro entre líneas de 2 f** y la pausa de voz del remate recortada (el dato entra durante el enfriamiento de la",
           "   explosión, no en el pico): es lo que deja el video dentro de 30 a 33 s sin tocar ninguna otra frase.",
           "5. No se movieron: los desfases de cada golpe (anticipación K −12 a −7, pausa K −6 a −1, contacto K y K +1, voz en",
           "   K +2) ni las reglas 2.1.", ""]


# ====================================================================== Sonido (herramientas/sonido_canal.py)
def sonido(K, L):
    """K = fotogramas clave; L = fotograma de inicio de cada línea de voz. El banco de efectos y las reglas son comunes."""
    return dict(
        semilla=4004,
        golpes=("K1", "K2", "K3", "KB", "K4", "K5", "K6"),      # cada uno lleva su pausa sin efectos (K−6 a K−1)
        remate="KR",                                             # silencio total, también de música, justo antes
        ambientes=((K["tele_punta"] + 12, K["tele_choque"], -34), (K["enfria"], K["implosion"], -36)),    # crepitar del fuego
        capas=[(30, 1), (K["K1"], 2), (K["K2"], 3), (K["K3"], 4), (K["K4"], 5), (K["K5"], 6), (L["T9"], 1), (K["K6"] + 20, 0.5)],   # la percusión sube una capa tras cada golpe
        musica_calla=(K["KR"] - 8, L["T9"]),                     # del remate a la línea que da el dato
        ganancias={"C": 3.0},                                    # la línea de Tan salió ≈ 4 dB por debajo de las de Tin
    )

