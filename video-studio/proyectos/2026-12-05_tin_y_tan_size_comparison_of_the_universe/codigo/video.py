"""Lo propio del piloto TIN-EN-L-001 «Size Comparison of the Universe» para las herramientas comunes. Único archivo de código del video.

Largo en 16:9 con la firma del lápiz hecha en el motor (FIRMA_LAPIZ_BUMERAN.md 4.4): `componer_canal.py` solo pone el texto de portada,
las tarjetas de datos y los subtítulos en español. Textos de voz, subtítulos y tarjetas: letra por letra de `receta.json` (Generador).
Los fotogramas de cada línea y de cada golpe son los del guion del motor (`motor_de_accion/guiones/tin_en_l_001.js`), medidos en seco.
"""
NOMBRE = "tin_en_l_001_size_comparison_of_the_universe"
VERSION = "v1"
FORMATO = "16x9"
FIRMA_EN_MOTOR = True
FECHA_SELLO = "Dec 5, 2026"           # el piloto no lleva sello de fecha en pantalla; queda por si un recorte lo pide
PORTADA_F, PORTADA_Y = (7, 54), 80    # el texto de portada entra con el lápiz (f7) y sale antes de la parada 1
MINIATURA_F = 30

# Paleta B «Noche de tinta» en la capa fija (la misma del short 5): dato papel sobre tarjeta opaca, placa cian con letra azul noche
PAPEL, NOCHE, SOMBRA, CIAN = (243, 233, 210), (20, 27, 51), (11, 15, 31), (79, 227, 255)
ESTILO = dict(texto=PAPEL, panel=SOMBRA, borde=PAPEL, sombra=SOMBRA, acento=CIAN, texto_placa=NOCHE, claro=PAPEL,
              sub_texto=PAPEL, sub_panel=SOMBRA, sub_borde=SOMBRA, subr_bajo=True, portada_tarjeta=True)
IMPACTOS_PX = ()


def portada(R):
    return (R(84, ("Size Comparison", "subr")), R(84, "of the Universe"))


# Golpes y momentos del guion del motor (fotograma de contacto), leídos de eventos.json de la medida en seco
GOLPES = dict(toque1=128, gancho1=224, empuja=522, coloca2=622, gancho3=692, agarre=878, gancho5=1160, jab1=1476, jab2=1486, gancho7=1548, toque8=1842,
              gancho9=1940, remate=2200)
CIERRE = dict(relevo=2300, rampa=2310, plano=2485, N=2517)

# Tarjetas de datos: (nombre, entra, sale, renglones). El primero es el nombre (subrayado); «placa» = la cifra que además se dice.
T, C, M = 58, 44, 36
TARJETAS = [
    ("tierra", 102, 192, lambda R: (R(T, ("Earth", "subr")), R(C, "12,756 km wide"))),
    ("jupiter", 596, 656, lambda R: (R(T, ("Jupiter", "subr")), R(C, "11 times wider than Earth"))),
    ("sol", 694, 749, lambda R: (R(T, ("The Sun", "subr")), R(C, ("≈ 109 times wider than Earth", "placa")))),
    ("estrella", 832, 902, lambda R: (R(T, ("WOH G64", "subr")), R(C, "roughly 2,000 times the size of our Sun"), R(M, "ESO, Nov 21, 2024"))),
    ("heliopausa", 1076, 1150, lambda R: (R(T, ("Heliopause", "subr")), R(C, ("≈ 19 billion km from the Sun", "placa")), R(M, "where Voyager 1 crossed"))),
    ("oort", 1204, 1370, lambda R: (R(T, ("Oort Cloud", "subr")), R(C, "predicted · never observed"))),
    ("via_lactea", 1580, 1676, lambda R: (R(T, ("Milky Way", "subr")), R(C, ("more than 100,000 light-years across", "placa")), R(M, "illustration"))),
    ("grupo_local", 1744, 1840, lambda R: (R(T, ("Local Group", "subr")), R(C, "nearly 10 million light-years"))),
    ("laniakea", 1892, 1970, lambda R: (R(T, ("Laniakea", "subr")), R(C, "500 million light-years in diameter"), R(M, "as mapped in 2014"))),
    ("observable", 2116, 2192, lambda R: (R(T, ("Observable universe", "subr")), R(C, "more than 90 billion light-years across"), R(M, "NASA says about 92"))),
]
TARJETA_Y = 64


def datos(K, L, R, FECHA_SELLO):
    return [(f0, f1, TARJETA_Y, ren(R), nombre) for nombre, f0, f1, ren in TARJETAS]


# ====================================================================== Línea de tiempo (herramientas/linea_de_tiempo.py)
TITULO_CORTO = "piloto del universo (TIN-EN-L-001)"
GUION = "tin_en_l_001"
TEMPO, RESPIRO = 1.0, 2               # Kokoro ya sale a su velocidad (Tin 1,0; Tan 0,9): no se acelera
DURACION_F = (2400, 2640)             # 80 a 88 s
TAN, TIN = "voz_tan.wav", "voz_tin.wav"      # las 22 líneas unidas por voz (une_voces: 0,5 s de silencio entre líneas); tramos en s

# id, quién, texto (inglés), subtítulo (español), archivo, tramos [(desde, hasta, pausa)], fundido final
LINEAS = [
    ("1", "Tan", "How big is everything?", "¿Qué tan grande es todo?", TAN, [(0.5, 1.754, None)], None),
    ("2", "Tin", "Start with Earth.", "Empecemos por la Tierra.", TIN, [(0.5, 1.271, None)], None),
    ("3", "Tan", "Is Jupiter bigger?", "¿Júpiter es más grande?", TAN, [(2.254, 3.46, None)], None),
    ("4", "Tin", "Jupiter is much wider than Earth.", "Júpiter es mucho más ancho que la Tierra.", TIN, [(1.771, 3.288, None)], None),
    ("5", "Tan", "And the Sun?", "¿Y el Sol?", TAN, [(3.96, 4.749, None)], None),
    ("6", "Tin", "The Sun is about 109 times wider than Earth.", "El Sol es unas 109 veces más ancho que la Tierra.", TIN, [(3.788, 6.669, None)], None),
    ("7", "Tan", "Is any star bigger?", "¿Hay estrellas más grandes?", TAN, [(5.249, 6.445, None)], None),
    ("8", "Tin", "One giant star is far wider than the Sun.", "Una estrella gigante es mucho más ancha que el Sol.", TIN, [(7.169, 9.291, None)], None),
    ("9", "Tan", "How far is the heliopause?", "¿Qué tan lejos está la heliopausa?", TAN, [(6.945, 8.483, None)], None),
    ("10", "Tin", "Voyager 1 crossed it about 19 billion kilometers from the Sun.", "La Voyager 1 la cruzó a unos 19 000 millones de kilómetros del Sol.", TIN, [(9.791, 13.71, None)], None),
    ("11", "Tin", "The Oort Cloud. Predicted, far beyond.", "La Nube de Oort. Predicha, mucho más allá.", TIN, [(14.21, 16.293, None)], None),
    ("12", "Tan", "Nobody has seen it.", "Nadie la ha visto.", TAN, [(8.983, 10.146, None)], None),
    ("13", "Tan", "How wide is our galaxy?", "¿Qué tan ancha es nuestra galaxia?", TAN, [(10.646, 12.022, None)], None),
    ("14", "Tin", "Count the hits.", "Cuenta los golpes.", TIN, [(16.793, 17.487, None)], None),
    ("15", "Tin", "The Milky Way is more than 100,000 light-years across.", "La Vía Láctea mide más de 100 000 años luz de ancho.", TIN, [(17.987, 21.631, None)], None),
    ("16", "Tan", "Is our galaxy alone?", "¿Nuestra galaxia está sola?", TAN, [(12.522, 13.785, None)], None),
    ("17", "Tin", "No. Andromeda is a neighbor in the Local Group.", "No. Andrómeda es vecina en el Grupo Local.", TIN, [(22.131, 24.492, None)], None),
    ("18", "Tin", "Both sit in Laniakea, a supercluster mapped in 2014.", "Las dos están en Laniakea, un supercúmulo trazado en 2014.", TIN, [(24.992, 28.75, None)], None),
    ("19", "Tan", "Subscribe for facts, checked.", "Suscríbete: aquí los datos van comprobados.", TAN, [(14.285, 15.865, None)], None),
    ("20", "Tan", "What's the farthest light?", "¿Cuál es la luz más lejana?", TAN, [(16.365, 17.671, None)], None),
    ("21", "Tin", "The oldest light in the universe.", "La luz más antigua del universo.", TIN, [(29.25, 30.643, None)], None),
    ("22", "Tin", "That's as far as we can see from Earth.", "Hasta ahí alcanzamos a ver desde la Tierra.", TIN, [(31.143, 32.74, None)], None),
]
# fotograma en que empieza cada línea (objetivos de la receta, ajustados a la acción del guion)
INICIO = {"1": 8, "2": 100, "3": 520, "4": 572, "5": 628, "6": 660, "7": 760, "8": 835, "9": 960, "10": 1030, "11": 1200, "12": 1290, "13": 1390, "14": 1452, "15": 1565, "16": 1680, "17": 1740, "18": 1850, "19": 1986, "20": 2046, "21": 2150, "22": 2258}


def plan(d, corte, G=RESPIRO):
    L = dict(INICIO)
    K = dict(GOLPES); K.update(N=CIERRE["N"], cierre=CIERRE["N"], rampa=CIERRE["rampa"], relevo=CIERRE["relevo"], plano=CIERRE["plano"])
    assert L["22"] + d["22"] <= CIERRE["rampa"], "la línea 22 pisa la rampa final (después va silencio de voz)"
    return L, K


PORTADA = dict(cx=0.2, z=-1.0, D=9.2, h=61.4)


def post(K):
    return {"impacto": [], "invertidos": [], "radiales": [], "claro": []}       # el piloto no lleva cuadros de impacto ni destellos


def decisiones(filas, K, N, FPS=30):
    sus = next(f for f in filas if f["id"] == "19")
    return [
        "1. **La voz no se acelera** (Kokoro local: Tin `am_fenrir` a 1,0 y Tan `af_sarah` a 0,9; receta, «voces»). Suma ≈ 39,4 s en 83,9 s.",
        "2. **Cada línea cae en su parada** con los fotogramas objetivo de la receta, corridos solo donde la acción medida lo pidió.",
        f"3. **La llamada (línea 19) va en f{sus['f0']}–f{sus['f1']}**, en vuelo y antes de la parada 10; nunca sobre el plano final.",
        f"4. **Silencio de voz desde f{filas[-1]['f1']} hasta el corte (f{N})**: pedido del guion; la rampa empieza en f{K['rampa']}.",
        "5. Las tres cifras dichas (líneas 6, 10 y 15) llevan su tarjeta con la cifra en placa; las demás cifras van solo en tarjeta.", ""]


# ====================================================================== Sonido (herramientas/sonido_canal.py)
def sonido(K, L):
    g = [k for k in GOLPES if k != "remate"]
    return dict(
        semilla=7001,
        golpes=tuple(g), remate="remate",
        firma=((6, "firma_whoosh_regreso"), (16, "firma_atrapada"), (K["relevo"] + 16, "firma_chasquido"), (K["relevo"] + 18, "firma_whoosh_ida")),
        soplos=((290, 510, -34), (K["relevo"] + 46, K["plano"] - 31, -35)) if "plano" in K else ((290, 510, -34),),      # el aire de la estela en los dos vuelos largos; se apaga con la rampa
        capas=[(60, 1), (286, 2), (522, 1), (750, 2), (1380, 3), (1980, 1), (2040, 2), (K["rampa"], 0.5), (K["rampa"] + 130, 0)],
        musica_calla=(K["remate"] - 8, L["22"]),
        tope_bajo_voz=-30, techo=-3.0,
    )
