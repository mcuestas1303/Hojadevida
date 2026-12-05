"""Lo propio de este video (TIN-EN-S-005) para las herramientas comunes. Único archivo de código que se escribe por video."""
NOMBRE = "tin_y_tan_short05"
VERSION = "v2"
FECHA_SELLO = "Dec 5, 2026"           # PROVISIONAL (día del montaje): el día de publicar se relee el hecho y se pone esa fecha

# Paleta B «Noche de tinta» en la capa fija (dirección 3b: dato papel sobre tarjeta opaca, placa cian con letra azul noche)
PAPEL, NOCHE, SOMBRA, CIAN = (243, 233, 210), (20, 27, 51), (11, 15, 31), (79, 227, 255)
ESTILO = dict(texto=PAPEL, panel=SOMBRA, borde=PAPEL, sombra=SOMBRA, acento=CIAN, texto_placa=NOCHE, claro=PAPEL,
              sub_texto=PAPEL, sub_panel=SOMBRA, sub_borde=SOMBRA, radiales=PAPEL, n_radiales=8, claro_modo="mascara",
              subr_bajo=True, firma_tinta="#F3E9D2", portada_tarjeta=True, largo_radiales=640,
              negativo=(SOMBRA, PAPEL), mezcla_invertidos=0.9, radio_invertidos=165)   # solo la caja: no cambia los colores de Tin, Tan ni el rival

# Portada (fotograma 0 del motor): el monitor apagado sobre las torres; las caras son las de la firma (iguales en todos los videos)
PORTADA_GEO = dict(objeto=(418, 884, 662, 1052), cara_tan=(121, 1201, 303, 1364), cara_tin=(741, 1163, 944, 1364))
IMPACTOS_PX = ()                      # sin cuadros de impacto: el único corte es el pico (dirección, m)
PICO_PX = "paquete_px"                # dónde queda el paquete en el cuadro (medida del motor) para invertidos, radiales y claro


def portada(R):
    return (R(150, ("GTA 6", "subr"), " PC?"), R(92, "Facts, Checked"))


# Capa de datos: (entra, sale, y del tope, renglones, nombre). Un dato a la vez. Texto exacto del prompt, sección 12.
def datos(K, L, R, FECHA_SELLO):
    eo = lambda u: 1 - (1 - max(0.0, min(1.0, u))) ** 3            # la barra se dibuja en 24 f, sin sobrepaso
    sello = R(46, (f"as of {FECHA_SELLO}", "sello"))
    def medida(titulo, cifra, fechas, largo, f0):
        return lambda f: (R(44, titulo), R(76, (cifra, "placa"), ("", f"barra:{largo * eo((f - f0) / 24):.3f}:{largo}")), R(40, fechas))
    m1 = medida("GTA 5 → PC", "574 days", "Sep 17, 2013 → Apr 14, 2015", 1.0, 374)
    m2 = medida("Red Dead Redemption 2 → PC", "≈ 1 year", "Oct 26, 2018 → Nov 5, 2019", 375 / 574, 529)
    return [
        (K["K1"] + 4, 207, 404, (R(50, ("GTA 6", "subr"), " on PC:"), R(104, ("not announced", "placa")), sello), "no anunciado"),
        (K["K3"] + 4, 299, 404, (R(50, "out on:"), R(74, ("PlayStation 5", "subr")), R(74, ("Xbox Series X|S", "subr"))), "consolas"),
        (374, 497, 404, m1, "medida 1"),                             # sale antes del golpe 5: en f500–f519 tapaba la cabeza del rival
        (529, 572, 404, lambda f: m1(f) + m2(f), "medidas"),
        (654, 699, 404, (R(50, "'GTA 6 for PC' files:"), R(92, "not from ", ("Rockstar", "subr"))), "archivos"),
        (733, 801, 404, (R(92, ("some carry malware", "placa")), R(42, ("Malwarebytes", "subr"), ", Aug 24, 2026"), R(42, ("Huntress", "subr"), ", Sep 9, 2026")), "malware"),
        (K["K6"] + 4, 893, 404, (R(50, ("GTA 6", "subr"), " on PC:"), R(100, ("no official date", "placa")), sello), "sin fecha"),
    ]

# Control de encuadre (herramientas/control_encuadre.py)
CONTROL = dict(titulo="short 5, versión 1", contactos=7,                 # seis golpes y el bloqueo
               detalle=("P05", "P10", "P12", "P14", "P20", "P21"))            # detalle, impacto y héroe: el encuadre corta a propósito


# ====================================================================== Línea de tiempo (herramientas/linea_de_tiempo.py)
TITULO_CORTO = "short 5"
GUION = "tin_en_s_005"                # el motor lee guiones/<GUION>.tiempos.json
TEMPO, RESPIRO = 1.10, 2              # velocidad de la voz; respiro entre líneas, en fotogramas
DURACION_F = (870, 960)               # 29 a 32 s (dirección, 2.1)
TAN, TIN, TIN_1 = "voz_tan_zelda.wav", "voz_tin_kevin.wav", "voz_tin_kevin_linea1.wav"

# id, quién, texto del guion (inglés), subtítulo (español), archivo, tramos [(desde, hasta, pausa antes en s)], fundido final
LINEAS = [
    ("1", "Tan", "Is GTA 6 coming to PC?", "¿GTA 6 va a salir en PC?", TAN, [(0.462, 2.549, None)], None),
    ("2", "Tin", "Not announced.", "No está anunciado.", TIN_1, [(0.46, 1.02, None)], 0.04),
    ("3", "Tin", "Rockstar hasn't announced a PC version.", "Rockstar no ha anunciado ninguna versión de PC.", TIN, [(0.488, 2.754, None)], None),
    ("5", "Tan", "How long last time?", "¿Cuánto tardó la vez pasada?", TAN, [(3.537, 4.980, None)], None),
    ("6", "Tin", "GTA 5 took about a year and a half to reach PC.", "GTA 5 tardó cerca de un año y medio en llegar a PC.", TIN, [(15.975, 18.936, None)], None),
    ("7", "Tan", "Subscribe for facts, checked.", "Suscríbete: aquí los datos van comprobados.", TAN, [(5.711, 7.089, None), (7.341, 7.910, 0.10)], None),
    ("8", "Tin", "Red Dead Redemption 2: about a year.", "Red Dead Redemption 2: cerca de un año.", TIN, [(19.449, 21.472, None)], None),
    ("9", "Tin", "Files that say 'GTA 6 for PC' are not from Rockstar.", "Los archivos que dicen ser “GTA 6 para PC” no son de Rockstar.", TIN,
     [(21.844, 22.739, None), (23.057, 24.837, 0.05), (25.387, 25.919, 0.05), (26.132, 26.896, 0.04)], None),
    ("10", "Tin", "Some carry malware.", "Algunos traen programas maliciosos.", TIN, [(27.872, 29.331, None)], None),
    ("11", "Tan", "Don't download them.", "No los descargues.", TAN, [(8.922, 9.231, None), (9.456, 10.44, 0.05)], 0.08),
    ("12", "Tin", "No official PC date. As of today.", "No hay fecha oficial para PC. A hoy.", TIN, [(30.239, 31.693, None), (32.343, 33.148, 0.22)], 0.04),
]
QUITADA = ("4", "Tin", "It's on PlayStation 5 and Xbox Series X and S.", (5.882, 9.954))
SUBTITULO_DESDE = {"9": 600, "10": 728}   # 10: sin subtítulo en la explosión (f695–f727)
CORTES_SUAVES = (330,)                # el corte del primer plano al plano general saltaba 40,1 de luz (límite 40): un fotograma de mezcla
SUBTITULO_HASTA = {"9": 695}          # la línea 9 empieza durante la caída del telescopio (P-006): su subtítulo espera a que termine


def plan(d, corte, G=RESPIRO):
    """La animática ya está medida y pasada por el control (v5): los fotogramas clave NO se mueven; la voz entra en sus huecos."""
    K = dict(rival_entra=30, K1=88, K2=130, K3=212, K4=336, regla_a_tan=438, K5=484, KB=652, KR=700, K6=812,
             implosion=814, implosion_fin=831, cierre=900, N=930)
    L = {"1": 14, "2": K["K1"] + 2, "3": K["K2"] + 2, "6": K["K4"] + 2, "8": K["K5"] + 2, "12": K["K6"] + 2}
    e = lambda i: L[i] + d[i]
    L["5"] = min(302, K["K4"] - 6 - d["5"])            # la pregunta de Tan termina antes de la pausa del golpe 4
    L["7"] = K["K5"] - 3 - d["7"]                      # la suscripción termina 3 f antes del golpe 5
    L["9"] = K["KR"] - 6 - d["9"]                      # el dato termina antes del silencio del toque al paquete
    L["11"] = K["K6"] - 5 - d["11"]
    L["10"] = min(728, L["11"] - G - d["10"])
    for a, b in (("1", "2"), ("2", "3"), ("3", "5"), ("5", "6"), ("6", "7"), ("7", "8"), ("8", "9"), ("9", "10"), ("10", "11"), ("11", "12")):
        assert e(a) + G <= L[b] + (0 if a != "5" else 99), f"la línea {a} (termina f{e(a)}) no cabe antes de la {b} (f{L[b]})"
    assert e("1") <= K["K1"] - 6 and e("2") <= K["K2"] - 6 and e("3") <= K["K3"] - 6, "una línea pisa la pausa de un golpe"
    assert e("6") <= K["regla_a_tan"] and L["10"] >= K["KR"] + 20, "la línea 6 o la 10 se salen de su hueco"
    return L, K


PORTADA = dict(cx=0.0, z=0.0, D=8.66, h=2.03)


def post(K):
    """Fotogramas de los efectos de composición. Un solo corte de impacto en todo el video: el pico (dirección, i y m)."""
    return {"impacto": [], "invertidos": [702, 703], "radiales": list(range(704, 709)), "claro": list(range(709, 713))}


def decisiones(filas, K, N, FPS=30):
    f = {x["id"]: x for x in filas}
    return [
        "1. **La animación no se movió.** La animática v5 ya pasó el control; la voz real se colocó en los huecos de esa",
        "   animación (método 2, sección 0: imagen primero). Los 14 fotogramas clave son los de la línea estimada.",
        "2. **Sale de la voz la línea 4 («It's on PlayStation 5 and Xbox Series X and S.»).** Es el primer recorte que manda la",
        "   dirección (2.1) cuando la voz real pide más tiempo: salió de 3,3 s al 110 % contra 2,7 s de hueco, y la pregunta de",
        "   Tan habría caído encima del golpe 4. El dato queda en pantalla («out on: PlayStation 5 · Xbox Series X|S») y en la",
        "   descripción. No se regeneró nada.",
        f"3. **«How long last time?» entra en f{f['5']['f0']}** (estimada: f302) para terminar antes de la pausa del golpe 4 (f330).",
        f"4. **La suscripción va en f{f['7']['f0']}–f{f['7']['f1']}** ({f['7']['f0'] / FPS:.1f} s; {100 * f['7']['f0'] / N:.0f} % del video): termina antes de la",
        "   pausa del golpe 5. Salió más larga que la estimada (56 f contra 33) y por eso empieza antes de que Tan atrape la regla.",
        f"5. **La línea 9 entra en f{f['9']['f0']}** (estimada: f600): mide {f['9']['dura_f']} f y tiene que terminar antes del silencio del toque",
        "   (f692–f699). Empieza durante la caída del telescopio; su subtítulo espera a f600 para no taparlo.",
        f"6. **Líneas 10 y 11:** f{f['10']['f0']} y f{f['11']['f0']}; la 11 termina en f{f['11']['f1']}, antes de la pausa del golpe 6.",
        "7. No se movieron: los desfases de cada golpe ni las reglas 2.1. Tempo 110 %, el de los shorts anteriores.", ""]


# ====================================================================== Sonido (herramientas/sonido_canal.py)
def sonido(K, L):
    """Prompt, sección 13: otro patrón de música que el short 4 (tic que acelera, corte en el toque, latido lento)."""
    return dict(
        semilla=5005,
        golpes=("K1", "K2", "K3", "K4", "K5", "K6"),              # cada uno con su pausa sin efectos (K−6 a K−1); el bloqueo es suave y no lleva
        remate="KR",                                              # silencio total antes del toque al paquete
        ambientes=((346, K["KR"] - 10, -40), (733, K["implosion_fin"], -40)),      # crepitar del fuego pequeño
        capas=[], musica_calla=(K["KR"] - 8, 724),
        musica="tic", tic=dict(desde=30, hasta=K["KR"] - 8, vuelve=724, ultimo=869),
        tope_bajo_voz=-30,                                        # ningún efecto tapa un nombre o una cifra dicha
        niveles={"implosion": -28, "cola_explosion": -28},        # la implosión cae sobre «No official PC date»
        techo=-3.0,                                               # el mp4 medía −0,3 dBTP con −1,6 (revisión de sonido v1, B1)
        ganancias={"7": 6.0, "11": -2.0},                         # medido: la 7 de Tan salió ≈ 3,5 dB por debajo; la 11, ≈ 2 dB por encima
    )
