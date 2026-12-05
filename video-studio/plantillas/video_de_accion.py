"""PLANTILLA (los valores de ejemplo son los del short 4, TIN-EN-S-004). Se copia a <proyecto>/codigo/video.py y se cambia SOLO lo de este video.

Lo propio de este video para la capa fija del canal (`herramientas/componer_canal.py`) y para el control.

Es el ÚNICO archivo de composición que se escribe por video. Todo lo demás (firma del lápiz bumerán, subtítulos quemados,
tarjeta de datos, cuadros de impacto, control de encuadre, hojas) es común y vive en `herramientas/`.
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
