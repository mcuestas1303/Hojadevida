"""Lo propio del piloto TIN-EN-L-001 «Size Comparison of the Universe», VERSIÓN 2, para las herramientas comunes. Único archivo de código del video.

Aquí no hay fotogramas escritos a mano. Todo sale de cuatro archivos y, si difieren, manda la partitura:
  02_prompt/partitura.json        tramos, voz (texto, `f_voz`, `velocidad_de_montaje`), sonido por tramo (música, fondo, efectos, silencios)
  receta.json                     subtítulos en español (`voz[].es`), portada y `datos` (la única cifra en pantalla y los rótulos de nombre)
  05_audio/tiempos_de_toma.json   dónde está cada línea en la toma de voz (la toma no se regenera ni se acelera)
  05_audio/medida_en_seco.json    golpes, láminas y lápiz de la medida en seco del guion `tin_en_l_001_v2` (la copia `montar_toma.py --seco`)
Orden de trabajo (método 2, sección 0: la voz va antes del render):
  python herramientas/montar_toma.py <proyecto> --seco <carpeta de la medida en seco>      voz montada y línea de tiempo
  python herramientas/sonido_canal.py <proyecto> <proyecto>/05_audio/medida_en_seco.json     efectos, música con fondo y mezcla
  python herramientas/control_previo.py <proyecto> <carpeta de la medida en seco>
  python herramientas/componer_canal.py <proyecto> <fotogramas del render> --video           (solo con el render largo hecho)
La versión 1 de este archivo está en `codigo/v1/video.py`.
"""
import json
from pathlib import Path

PROY = Path(__file__).resolve().parent.parent
_lee = lambda p: json.loads(p.read_text(encoding="utf-8")) if p.exists() else None
RECETA, PARTITURA = _lee(PROY / "receta.json"), _lee(PROY / "02_prompt" / "partitura.json")
TOMA, SECO = _lee(PROY / "05_audio" / "tiempos_de_toma.json"), _lee(PROY / "05_audio" / "medida_en_seco.json")

NOMBRE = "tin_en_l_001_size_comparison_of_the_universe"
VERSION = "v2"
FORMATO = "16x9"
FIRMA_EN_MOTOR = True
GUION = "tin_en_l_001_v2"
TITULO_CORTO = "piloto del universo (TIN-EN-L-001), versión 2"
FECHA_SELLO = "Dec 8, 2026"           # el piloto no lleva sello de fecha en pantalla; queda por si un recorte lo pide
FPS = PARTITURA.get("fps", 30)

TRAMO = {t["n"]: t for t in PARTITURA["tramos"]}
_voces = lambda t: t["voz"] if isinstance(t.get("voz"), list) else [t["voz"]] if isinstance(t.get("voz"), dict) else []      # un tramo trae una línea, varias o ninguna
VOZ = {v["linea"]: {**v, "tramo": t["n"]} for t in PARTITURA["tramos"] for v in _voces(t)}
N = max(t["fotogramas"][1] for t in PARTITURA["tramos"])
t0, t1 = (lambda n: TRAMO[n]["fotogramas"][0]), (lambda n: TRAMO[n]["fotogramas"][1])
tramo_de = lambda f: next((n for n, t in TRAMO.items() if t["fotogramas"][0] <= f < t["fotogramas"][1]), None)


def _fin(n):
    """Fotograma en que termina la línea n en la pieza: su duración real en la toma, a la velocidad de montaje."""
    o = next(l for l in TOMA["lineas"] if l["n"] == n)
    return VOZ[n]["f_voz"] + round((o["t1"] - o["t0"]) / float(VOZ[n].get("velocidad_de_montaje") or 1.0) * FPS)


v0, v1 = (lambda n: VOZ[n]["f_voz"]), _fin

# Lo que la receta copia de la partitura tiene que ser letra por letra lo mismo, y la toma tiene que decir ese texto
assert RECETA["ficha"]["version"] == PARTITURA["version"] == 2, "receta.json y partitura.json no son de la versión 2"
for _v in RECETA["voz"]:
    assert _v["en"] == VOZ[_v["n"]]["texto"], f"línea {_v['n']}: el texto de la receta no es el de la partitura (manda la partitura; se avisa al Generador)"
for _l in TOMA["lineas"]:
    assert _l["texto"] == VOZ[_l["n"]]["texto"], f"línea {_l['n']}: la toma se grabó con otro texto"

# Paleta B «Noche de tinta» en la capa fija (la misma de la versión 1): dato papel sobre tarjeta opaca, placa cian con letra azul noche
PAPEL, NOCHE, SOMBRA, CIAN = (243, 233, 210), (20, 27, 51), (11, 15, 31), (79, 227, 255)
ESTILO = dict(texto=PAPEL, panel=SOMBRA, borde=PAPEL, sombra=SOMBRA, acento=CIAN, texto_placa=NOCHE, claro=PAPEL,
              sub_texto=PAPEL, sub_panel=SOMBRA, sub_borde=SOMBRA, subr_bajo=True, portada_tarjeta=True)
IMPACTOS_PX = ()
_lapiz = (SECO or {}).get("lapiz_suelto") or [{"f0": 6, "f1": 16}]          # sin medida en seco: la apertura de FIRMA_LAPIZ_BUMERAN.md 4.4
PORTADA_F, PORTADA_Y = (_lapiz[0]["f0"] + 1, _lapiz[0]["f0"] + 48), 80      # el texto de portada entra un fotograma después del lápiz y dura lo que en la versión 1
MINIATURA_F = 30


def portada(R):
    a, b = RECETA["portada"]
    return (R(84, (a, "subr")), R(84, b))


# ====================================================================== Fotogramas con nombre (los pide montar_toma.py)
def claves(seco, partitura):
    """K: cada golpe medido en seco, con nombre `t<tramo>_<jugada>`; el remate; el cruce; el plano final. Sin medida, solo N."""
    K = {"N": N, "cierre": N, "plano_final": t0(max(TRAMO))}
    if not seco:
        return K
    for j in seco["jugadas"]:
        if "k" in j:
            nombre = f"t{tramo_de(j['k'])}_{j['jugada']}"
            while nombre in K: nombre += "_b"
            K[nombre] = j["k"]
        if j.get("accion") == "cruce": K["cruce"], K["cruce_fin"] = j["f0"], j["f1"]
    pago = next(n for n, t in TRAMO.items() if t.get("paso") == "pago")
    remates = [j for j in seco["jugadas"] if "k" in j and tramo_de(j["k"]) == pago]
    assert len(remates) == 1, f"el tramo de pago ({pago}) debe tener un solo golpe y tiene {len(remates)}"
    K["remate"] = remates[0]["k"]
    return K


def post(K):
    return {"impacto": [], "invertidos": [], "radiales": [], "claro": []}       # el piloto no lleva cuadros de impacto ni destellos


# ====================================================================== Capa de datos (herramientas/componer_canal.py)
TARJETA_Y = 64
ROTULO, CIFRA = 40, 96          # tamaños: los rótulos de nombre son pequeños (receta, datos.rotulos_de_nombre); la cifra del remate, grande


def datos(K, L, R, FECHA_SELLO):
    """Receta, `datos`: UNA cifra en pantalla (la del remate, cuando Tin la dice) y cuatro rótulos de nombre, sin cifra, año ni fuente."""
    d, rot = RECETA["datos"], RECETA["datos"]["rotulos_de_nombre"]
    linea = lambda ancla: L[ancla.split(":")[1]]
    out = []
    for nombre in ("heliopausa", "oort"):                              # anclados a su línea de voz: entran y salen con ella
        l = linea(rot[nombre]["ancla"])
        trazo = "punt" if "puntos" in rot[nombre].get("estilo", "") else "subr"      # receta: la Nube de Oort va «a puntos, como hipótesis»
        out.append((l["f0"], l["f1"], TARJETA_Y, (R(ROTULO, (rot[nombre]["renglones"][0], trazo)),), nombre))
    a, b = TRAMO[rot["via_lactea"]["tramo"]]["fotogramas"]              # «illustration»: mientras la imagen integrada está a la vista en su tramo
    if SECO and "via_lactea_real" in SECO["laminas"]:
        a, b = max(a, SECO["laminas"]["via_lactea_real"][0]), SECO["laminas"]["via_lactea_real"][1] + 1      # dura mientras la lámina exista, aunque pase al tramo siguiente (continuidad v3: se quitaba en f1660 con la imagen aún a la vista)
    out.append((a, b, TARJETA_Y, (R(36, rot["via_lactea"]["renglones"][0]),), "via_lactea"))
    l = linea(d["cifra_protagonista"]["ancla"])                         # el nombre entra con la línea; la cifra, cuando empieza su frase
    f_cifra = l["tramos_f"][1] if len(l.get("tramos_f", ())) > 1 else (l["f0"] + l["f1"]) // 2
    nom = R(ROTULO, (rot["observable"]["renglones"][0], "subr"))
    out.append((l["f0"], f_cifra, TARJETA_Y, (nom,), "tarjeta 1"))
    out.append((f_cifra, l["f1"], TARJETA_Y, (nom, R(CIFRA, (d["cifra_protagonista"]["renglones"][0], "placa"))), "tarjeta 2"))      # sale antes de la reacción
    return out


def decisiones(filas, K, N, FPS=30):
    L = {f["id"]: f for f in filas}
    return [
        "1. **La voz es una sola toma y no se acelera.** Cada línea se corta de la toma con margen de silencio y se pone en su `f_voz` de la partitura.",
        f"2. **La línea 18 va a 0,85** (partitura, `velocidad_de_montaje`): f{L['18']['f0']}–f{L['18']['f1']}, {L['18']['dura_f'] / FPS:.2f} s. Sigue por debajo de 2,0 s: es una excepción ya decidida y `control_de_voz.py` la marca.",
        f"3. **Silencio total f{t0(11)}–f{K.get('remate', '?')}** antes del remate (partitura, tramo 11): callan voz, efectos, percusión y fondo.",
        f"4. **Tramo 13 (f{t0(13)}–f{N}) sin voz**: silencio de voz escrito; el fondo y la percusión siguen.",
        "5. Los subtítulos en español van quemados (los pone `componer_canal.py`); los `.srt` de `02_prompt/` no se suben.", ""]


# ====================================================================== Sonido (herramientas/sonido_canal.py)
# Identificador de la partitura (manual/16, C.3) → sonido del banco de `sonido_canal.py`. Sin fila: el nombre es el final del identificador.
BANCO = {"SFX-GOLPE-jab": "golpe", "SFX-GOLPE-gancho": "golpe_grave", "SFX-REMATE-explosion": "onda_corta", "SFX-PASOS_Y_ROCE-pasos": "paso_en_papel",
         "SFX-FIRMA-whoosh_regreso": "firma_whoosh_regreso", "SFX-FIRMA-atrapada": "firma_atrapada", "SFX-FIRMA-chasquido": "firma_chasquido", "SFX-FIRMA-whoosh_ida": "firma_whoosh_ida"}
LARGO_F = {"silbido": 5, "silbido_corto": 3, "silbido_sube": 7, "subida": 11, "suspiro": 15}      # lo que dura cada sonido del banco, en fotogramas: el que anticipa termina donde empieza lo anticipado
FUEGO = ("sol", "estrella")                 # láminas con llamas: el fuego crece cuando se ven sus llamas (asoman antes que el disco)
RUPTURA = (7, 8)                            # tramo 5: la percusión se corta entre estas dos líneas; el fondo sigue (partitura, nota del tramo)
PAUSA_DEL_GOLPE = 6                         # SFX-SIL-1: nada de efectos de K−6 a K−1 (sonido_canal.py, `pausas()`)


def _ids(n):
    """Efectos que la partitura pide en el tramo n, sin las notas entre paréntesis."""
    return [e.split(" (")[0] for e in TRAMO[n]["sonido"].get("efectos", [])]


def _banco(ident):
    return BANCO.get(ident, ident.split("-", 2)[2])


def _llamas_desde(entra):
    """Fotograma en que suena el fuego de un astro que entra en cuadro en `entra`: donde empiezan a verse sus llamas, que asoman antes que el disco.
    Es el inicio de la racha de llamas que el motor dejó en su rastro, o el inicio del plano si la racha viene de antes. Sin rastro: la entrada del disco."""
    racha = next((r for r in SECO.get("efectos", {}).get("llama", []) if r[0] <= entra <= r[1]), None)
    if racha is None: return entra
    plano = max((p["f0"] for p in SECO.get("planos", []) if p["f0"] <= entra), default=0)
    return max(racha[0], plano)


def eventos(del_motor):
    """Los efectos de la pieza: lo que pide la partitura tramo por tramo, en los fotogramas de la medida en seco.
    Del motor se conservan sus marcas (un sonido por golpe, pegado a su fotograma); la partitura decide qué sonido lleva cada una."""
    S = SECO; golpes = sorted((j for j in S["jugadas"] if "k" in j), key=lambda j: j["k"])
    K_remate = claves(S, PARTITURA)["remate"]
    ev, hecho = [], {n: set() for n in TRAMO}

    def pon(f, ident, n=None):
        n = n or tramo_de(f); ev.append({"nombre": _banco(ident), "cuadro": int(f), "pide": ident}); hecho[n].add(ident)

    marcas = sorted(del_motor, key=lambda e: e["cuadro"])
    for n in TRAMO:
        ids = _ids(n); mios = [j for j in golpes if tramo_de(j["k"]) == n]
        # 1. golpes: en el orden de la partitura; el golpe que la partitura no nombra conserva el sonido que le puso el motor
        de_golpe = [i for i in ids if i.startswith("SFX-GOLPE-") or i == "SFX-REMATE-remate"]
        for i, j in enumerate(mios):
            suya = next((e for e in marcas if e["cuadro"] in (j["k"] - 1, j["k"]) and e["nombre"] not in ("despegue",)), None)
            if j["k"] == K_remate:
                pon(j["k"], "SFX-REMATE-remate", n)                      # el remate suena en el contacto, al terminar el silencio escrito
            elif i < len(de_golpe):
                pon(suya["cuadro"] if suya else j["k"] - 1, de_golpe[i], n)
            elif suya:
                ev.append({"nombre": suya["nombre"], "cuadro": suya["cuadro"], "pide": "marca del motor (A7: un efecto por golpe)"})
        # 2. silbidos de anticipación: uno por cada uno de los últimos golpes del tramo; terminan donde empieza la pausa del golpe
        silb = [i for i in ids if i.startswith("SFX-ANTICIPA-silbido")]
        for ident, j in zip(silb, mios[len(mios) - len(silb):]):
            pon(j["k"] - PAUSA_DEL_GOLPE - LARGO_F[_banco(ident)], ident, n)
    for e in marcas:                                                     # 3. las demás marcas del motor
        n = tramo_de(e["cuadro"])
        if e["nombre"] == "despegue":
            pon(e["cuadro"], "SFX-CAIDA-caida" if "SFX-CAIDA-caida" in _ids(n) else "SFX-ANTICIPA-despegue", n)      # donde la partitura pide caída, lo que el motor suelta cae
        elif e["nombre"] == "onda": pon(e["cuadro"], "SFX-REMATE-explosion", n)
        elif e["nombre"] == "choque": pon(e["cuadro"], "SFX-MATERIAL-choque_contra_la_hoja", n)
        elif e["nombre"] == "implosion": pon(e["cuadro"], "SFX-REMATE-implosion", n)
    for n in TRAMO:                                                      # 4. lo que no es golpe: anclado a lo que se ve
        ids = _ids(n); a, b = TRAMO[n]["fotogramas"]
        if "SFX-AMBIENTE-fuego_crece" in ids:
            for lam in FUEGO:
                if a <= S["laminas"].get(lam, [-1])[0] < b: pon(_llamas_desde(S["laminas"][lam][0]), "SFX-AMBIENTE-fuego_crece", n)
        if "SFX-MATERIAL-trazo_de_lapiz" in ids:                         # un punto por golpe de lápiz: la misma cuenta del guion (cada 7 fotogramas dentro de la primera línea del tramo)
            l = min(k for k, v in VOZ.items() if v["tramo"] == n)
            for f in range(v0(l) + 12, v1(l) - 2, 7): pon(f + 4, "SFX-MATERIAL-trazo_de_lapiz", n)
        if "SFX-MATERIAL-moneda" in ids: pon(S["laminas"]["moneda"][0], "SFX-MATERIAL-moneda", n)
        if "SFX-SUBIDA-subida" in ids: pon(claves(S, PARTITURA)["cruce"] - LARGO_F["subida"], "SFX-SUBIDA-subida", n)
        if "SFX-MATERIAL-doblez_de_papel" in ids: pon(claves(S, PARTITURA)["cruce"], "SFX-MATERIAL-doblez_de_papel", n)
        if "SFX-PASOS_Y_ROCE-pasos" in ids:                              # la figura cambia de clave cada 7 fotogramas: un paso por cambio, mientras dura el tramo
            f_a = min(S["laminas"][x][0] for x in ("caminante_1", "caminante_2"))
            for f in range(f_a, b):
                if f == f_a or f % 7 == 0: pon(f, "SFX-PASOS_Y_ROCE-pasos", n)
        if "SFX-GESTO-suspiro" in ids:                                   # no cabe entero en ningún hueco de voz del tramo: termina donde empieza su primera línea
            l = min(k for k, v in VOZ.items() if v["tramo"] == n)
            pon(v0(l) - LARGO_F["suspiro"], "SFX-GESTO-suspiro", n)
    # la moneda apoyada en la hoja (tramo de pago): el guion la apoya 24 fotogramas después del remate (AP0 + 6). Toque corto, antes de la voz
    ev.append({"nombre": "moneda_apoya", "cuadro": K_remate + 24, "pide": "la moneda se apoya (guion, tramo 11); no está en la lista de la partitura"})
    # comprobación: todo lo que la partitura pide en un tramo suena en ese tramo (firma, ambientes y silencios se declaran aparte)
    faltan = [f"tramo {n}: {i}" for n in TRAMO for i in _ids(n)
              if i not in hecho[n] and not i.startswith(("SFX-FIRMA-", "SFX-SIL-")) and i != "SFX-AMBIENTE-chispas"]
    if faltan:
        raise SystemExit("SONIDO: la partitura pide efectos que no quedaron puestos: " + "; ".join(faltan))
    return sorted(ev, key=lambda e: e["cuadro"])


def sonido(K, L):
    assert SECO, "falta 05_audio/medida_en_seco.json: se corre montar_toma.py con --seco"
    lapiz = SECO["lapiz_suelto"]; relevos = [x for x in lapiz if x.get("salto") and not x.get("sale")]; lanza = next(x for x in lapiz if x.get("sale"))
    # percusión: la intensidad de la música de cada tramo (MUS-Exx-n) da las capas (n − 1). Tras el remate, «silencio y acorde» (manual/16, C.1):
    # la percusión espera a la voz y vuelve con una sola capa; el acorde lo sostiene el fondo. En el plano final baja a medio pulso cuando sale el lápiz.
    capas = [(t0(n), int(TRAMO[n]["sonido"]["musica"].rsplit("-", 1)[1]) - 1) for n in TRAMO]
    pago = next(n for n, t in TRAMO.items() if t.get("paso") == "pago")
    capas = sorted([c for c in capas if c[0] != t0(pago)] + [(t0(pago), 1), (lanza["f0"], 0.5)])
    crece = [j for j in SECO["jugadas"] if j.get("accion") == "crece"]
    humo = [(j["f0"], t1(n) - 4, -40) for n in TRAMO if "SFX-AMBIENTE-chispas" in _ids(n) for j in crece if t0(n) <= j["f0"] < t1(n)]      # «muy bajo, para el humo»
    con_pausa = [n for n in TRAMO if "SFX-SIL-1" in TRAMO[n]["sonido"].get("nota", "")]
    nombre_de = {v: k for k, v in K.items()}
    golpes_con_pausa = [nombre_de[max(j["k"] for j in SECO["jugadas"] if "k" in j and tramo_de(j["k"]) == n)] for n in con_pausa]
    primera_del_pago = min(k for k, v in VOZ.items() if v["tramo"] == pago)
    return dict(
        semilla=7002,
        voz="voz_montada.wav", voz_lufs=-16.0,                           # la toma de Gemini sale más baja; −16 es el nivel de voz de la versión 1 (manual/08: voz de −16 a −12)
        vueltas_de_nivel=3,
        eventos=eventos,
        golpes=tuple(golpes_con_pausa), remate="remate",
        silencio_total_f=(t0(pago), K["remate"]),                        # el silencio escrito: del inicio del tramo de pago al contacto del remate
        firma=((lapiz[0]["f0"], "firma_whoosh_regreso"), (lapiz[0]["f1"], "firma_atrapada"), *[(x["f0"], "firma_chasquido") for x in relevos], (lanza["f0"], "firma_whoosh_ida")),
        capas=capas,
        musica_calla=[(v1(RUPTURA[0]), v0(RUPTURA[1])), (t0(pago), v0(primera_del_pago))],
        fondo=True,                                                      # manual/08, «Mezcla»: excepción de esta pieza; cama sostenida bajo la percusión
        fondo_realce=((K["remate"], t1(pago), 3.0),),                    # el acorde del remate: el fondo sube 3 dB y suma su tercera hasta el fin del tramo (MUS-E05-5)
        ambientes=tuple(humo),
        # Ajuste del 2026-12-08 (orden del Motor tras la revisión de sonido v3; cifras antes/después en 07_revision). Hipótesis: nadie lo ha oído.
        # Bajo la voz, cada efecto se fija respecto del nivel que la voz tiene en ese momento: los golpes, 3 dB por debajo (antes quedaban de 4 a 11 por
        # debajo, o por encima en dos casos); lo que anticipa, 5; la atrapada de la firma, 4; las texturas (lápiz, papel, pasos, fuego), más abajo.
        relativo_a_la_voz={**{g: -3.0 for g in ("golpe", "golpe_grave", "golpe_agudo", "golpe_doble", "empuje")},
                           **{w: -5.0 for w in ("silbido", "silbido_corto", "silbido_sube", "despegue", "caida")},
                           "firma_atrapada": -4.0, "firma_chasquido": -4.0, "trazo_de_lapiz": -6.0, "subida": -3.0, "moneda": -6.0, "doblez_de_papel": -8.0, "paso_en_papel": -9.0, "fuego_crece": -8.0},
        niveles={"suspiro": -22, "paso_en_papel": -26, "trazo_de_lapiz": -22, "fuego_crece": -16},                  # sin voz encima: el suspiro quedaba 4 dB bajo la música; los pasos tras la voz, a ras de ella
        musica_tramos_db=((t0(8), t1(8), -2.0), (t0(10), t1(10), -1.0)),  # separación voz–música: el tramo 8 medía 12,5–13,2 LU y el 10, 13,3 (norma 13–19)
        tramos=tuple((n, t0(n), t1(n)) for n in TRAMO),                 # para medir la separación voz–música tramo por tramo
        tope_bajo_voz=-20, techo=-4.0,                                   # la voz ocupa el 83 % de la pieza: con el tope de −30 de la versión 1 casi ningún golpe se oiría (A7). Hipótesis; se comprueba con el reconocedor sobre la mezcla
    )
