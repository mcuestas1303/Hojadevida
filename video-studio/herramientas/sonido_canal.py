#!/usr/bin/env python3
"""Sonido de un short de acción de Tin & Tan: banco de efectos, percusión y mezcla. Una sola copia para todos los videos.
Todo por código (numpy), 0 créditos.

Lee 05_audio/linea_de_tiempo.json (voz y fotogramas) y los eventos que marca el guion del motor (`eventos.json`: cada golpe,
choque, explosión e implosión con su fotograma) y escribe 05_audio/efectos.wav, musica.wav, mezcla_final.wav y medidas_audio.json.
Reglas del canal, iguales en todos los videos: el golpe suena en el contacto; nada de efectos en la pausa de cada golpe
(K−6 a K−1); silencio total antes del remate; música solo de percusión a 120 pulsos por minuto; voz a −14 LUFS; −6 dB de
música desde c −24; los cuatro sonidos de la firma del lápiz bumerán en sus fotogramas (0, 10, N−17, N−15).
Lo propio de cada video va en `<proyecto>/codigo/video.py`, en `sonido(K, L)`: qué golpes tienen pausa, cuál es el remate,
ambientes largos, capas de la percusión, ganancia por línea y sonidos que no estén en el banco.
Opciones de `sonido()` que por defecto no cambian nada (nacen con el piloto TIN-EN-L-001 v2, pieza con partitura):
  `voz`: nombre de la pista de voz en 05_audio/ (por defecto `dialogo_110.wav`; con una sola toma, `voz_montada.wav` de `montar_toma.py`);
  `voz_lufs`: nivel al que se lleva la pista de voz antes de mezclar (una toma de otro motor puede salir más baja que las de siempre);
  `vueltas_de_nivel`: cuántas veces se ajusta el nivel final tras el limitador (por defecto 1; con una voz de picos altos, 3 deja −14 LUFS);
  `relativo_a_la_voz`: {sonido: dB}. Un efecto de esa lista que empieza dentro de una línea no usa `tope_bajo_voz`: su pico en la mezcla
           queda a esos dB del nivel (rms) que la voz tiene EN ESE MOMENTO (−3 = tres por debajo), sin pasar de su nivel propio ni bajar más de
           12 dB de él. Vale también para los sonidos de la firma. Así un golpe bajo la voz se siente sin taparla, diga lo que diga la línea;
  `musica_tramos_db`: ((desde, hasta, dB), …) sube o baja la música (percusión y fondo) en un tramo, con rampas de 0,2 s;
  `tramos`: ((n, desde, hasta), …) para medir la separación voz–música de cada tramo (`separacion_por_tramo_lu` en medidas_audio.json);
  `eventos`: función que recibe los eventos del motor y devuelve los de la pieza (la partitura decide qué sonido lleva cada marca);
  `silencio_total_f`: (desde, hasta) del silencio total escrito, en vez de contarlo hacia atrás desde el remate;
  `musica_calla`: una pareja (desde, hasta) o una lista de parejas en que la percusión calla;
  `fondo`: True (o un dict con `nota_hz`, `bajo_percusion_db`) pone bajo la percusión un fondo sostenido: una nota grave tenida con su
           quinta, sin melodía, ≈ 6 dB por debajo de la percusión; se agacha con la voz y calla solo en el silencio total (manual/08, «Mezcla»);
  `fondo_realce`: ((desde, hasta, dB), …) tramos en que el fondo sube y suma su tercera (el acorde después del remate).
Nadie ha oído estos sonidos: los valida un oído humano.

Uso: python herramientas/sonido_canal.py <proyecto> <eventos.json> [--salida <carpeta>]
"""
import importlib.util
import json
import re
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

AQUI = Path(__file__).resolve().parent
PROY = (Path(sys.argv[1]) if Path(sys.argv[1]).is_dir() else AQUI.parent / "proyectos" / sys.argv[1]).resolve()
_s = importlib.util.spec_from_file_location("video", PROY / "codigo" / "video.py")
V = importlib.util.module_from_spec(_s); _s.loader.exec_module(V)      # lo propio de este video
AUDIO = PROY / "05_audio"
SAL = Path(sys.argv[sys.argv.index("--salida") + 1]) if "--salida" in sys.argv else AUDIO
SR, FPS = 48000, 30
TL = json.loads((AUDIO / "linea_de_tiempo.json").read_text(encoding="utf-8"))
N, K = TL["N"], TL["K"]
DUR = N / FPS
LF = {l["id"]: l["f0"] for l in TL["lineas"]}
CFG = V.sonido(K, LF)                 # golpes, remate, ambientes, capas, musica_calla, ganancias, semilla, sonidos
rng = np.random.default_rng(CFG.get("semilla", 4004))
# Silencio total antes del remate, en fotogramas. Lo fija cada video (`silencio_remate_f` en `sonido()`, que sale de la partitura).
# 6 es lo que llevan las piezas hechas hasta hoy; el estudio de música (2026-12-06) propone probar 9 a 15. Hipótesis: nadie lo ha oído.
SIL_REMATE = int(CFG.get("silencio_remate_f", 6))
SEPARACION_LU = (13.0, 19.0)      # norma única voz–música MIENTRAS HAY VOZ (manual/08, «Mezcla»): lo que miden las piezas hechas; hipótesis sin oído
CALLADO = (5.0, 1.5)               # tope de arranque del sonido callado: % del tiempo y segundos seguidos (hipótesis del Motor, 2026-12-07; solo avisa)


def t_(d):
    return np.arange(int(d * SR)) / SR


def ruido(d, f0=None, f1=None):
    x = rng.standard_normal(int(d * SR))
    if f0 is None:
        return x
    X = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR)
    X[(fr < f0) | (fr > f1)] = 0
    y = np.fft.irfft(X, len(x))
    return y / (np.abs(y).max() + 1e-9)


def env(d, ataque=0.002, caida=6.0):
    t = t_(d)
    return np.minimum(1, t / ataque) * np.exp(-caida * t / d)


def barrido(f_a, f_b, d):
    t = t_(d)
    f = f_a * (f_b / f_a) ** (t / d)
    return np.sin(2 * np.pi * np.cumsum(f) / SR)


def tono(f, d, caida=6.0, parciales=((1, 1.0),)):
    t = t_(d)
    return sum(a * np.sin(2 * np.pi * f * k * t) for k, a in parciales) * env(d, 0.001, caida)


def suma(*xs):
    n = max(len(x) for x in xs); y = np.zeros(n)
    for x in xs:
        y[:len(x)] += x
    return y


def retraso(x, s):
    return np.concatenate([np.zeros(int(s * SR)), x])


def golpe(f=150.0, d=0.14):
    return suma(barrido(f, f * 0.33, d) * env(d, 0.001, 5), 0.5 * ruido(0.03, 800, 5000) * env(0.03, 0.0005, 5))


def madera(f=240.0, d=0.28):
    return suma(tono(f, d, 9, ((1, 1), (2.3, 0.5), (3.9, 0.25))), 0.6 * ruido(0.06, 300, 4000) * env(0.06, 0.0005, 5))


def silbido(f_a=900, f_b=2600, d=0.16):
    x = ruido(d, 500, 6000) * np.sin(np.pi * t_(d) / d) ** 2
    return 0.7 * x + 0.3 * barrido(f_a, f_b, d) * np.sin(np.pi * t_(d) / d) ** 2


def cajas():
    return suma(*[retraso(0.6 * madera(rng.uniform(300, 700), 0.09), rng.uniform(0, 0.45)) for _ in range(6)])


def metal(f):
    return tono(f, 0.3, 7, ((1, 1), (2.76, 0.4), (5.4, 0.2)))


def doblez(d):
    """Papel que se dobla: roce con crujidos sueltos y el chasquido del pliegue al final."""
    t = t_(d); cruje = np.zeros(len(t))
    for _ in range(int(d * 45)):
        i = rng.integers(0, len(t)); k = min(len(t) - i, int(rng.uniform(0.004, 0.02) * SR)); cruje[i:i + k] += np.linspace(1, 0, k) * rng.uniform(0.3, 1.0)
    roce = ruido(d, 900, 8000) * (0.35 + 0.65 * np.clip(cruje, 0, 1)) * np.sin(np.pi * t / d) ** 0.6
    k = int(0.03 * SR); pliegue = ruido(0.03, 1500, 9000) * env(0.03, 0.0005, 5)
    a = max(0, int(0.85 * d * SR) - k); roce[a:a + k] += 0.9 * pliegue[:len(roce[a:a + k])]
    return roce


def chispas(d=0.35, n=22):
    y = np.zeros(int(d * SR))
    for _ in range(n):
        i = rng.integers(0, len(y) - 300); y[i:i + 200] += ruido(200 / SR, 3000, 12000)[:200] * np.linspace(1, 0, 200) * rng.uniform(0.3, 1)
    return y


SONIDOS = {  # nombre: (función, pico en dBFS)
    "trazo_de_tinta": (lambda: ruido(16 / FPS, 1500, 7000) * (0.55 + 0.45 * np.sin(2 * np.pi * 23 * t_(16 / FPS))) * np.sin(np.pi * t_(16 / FPS) / (16 / FPS)) ** 0.5, -24),
    "choque_suelo": (lambda: suma(golpe(90, 0.3), 0.4 * ruido(0.15, 100, 1200) * env(0.15)), -15),
    "cajas_caen": (cajas, -20),
    "silbido": (silbido, -22),
    "silbido_corto": (lambda: silbido(1200, 3000, 0.1), -24),
    "silbido_sube": (lambda: silbido(500, 3200, 0.22), -22),
    "silbido_caida": (lambda: silbido(2800, 500, 0.16), -26),
    "golpe": (golpe, -13),
    "golpe_agudo": (lambda: golpe(190, 0.12), -13),
    "golpe_grave": (lambda: golpe(115, 0.18), -13),
    "golpe_doble": (lambda: suma(golpe(150, 0.16), retraso(golpe(110, 0.2), 0.012)), -12),
    "choque_madera": (madera, -15),
    "choque_madera_bajo": (madera, -20),      # v4 (S1): el que acompaña al mazazo, bajo la voz
    "choque_madera_agudo": (lambda: madera(420, 0.18), -17),
    "choque_pilar": (lambda: suma(madera(160, 0.35), golpe(70, 0.3)), -18),   # v2: cae sobre «GTA six»; a −14 el reconocedor oía un «it» de más
    "roce_suelo": (lambda: ruido(0.4, 300, 2500) * np.sin(np.pi * t_(0.4) / 0.4) ** 1.5, -24),
    "postes_caen": (lambda: suma(*[retraso(metal(f), i * 3 / FPS) for i, f in enumerate((1250, 1480, 1120, 1660))]), -19),
    "bloqueo_tinta": (lambda: suma(tono(900, 0.14, 8, ((1, 1), (1.5, 0.6))), ruido(0.02, 1000, 8000) * env(0.02, 0.0005, 4)), -14),
    "vidrio_grieta": (lambda: suma(ruido(0.1, 3000, 12000) * env(0.1, 0.0005, 6), *[retraso(0.4 * tono(f, 0.2, 9), s) for f, s in ((3400, 0.01), (4700, 0.04), (5900, 0.07))]), -17),
    "chispas": (chispas, -22),
    "fuego_enciende": (lambda: ruido(0.45, 80, 900) * (t_(0.45) / 0.45) ** 1.5 * env(0.45, 0.001, 0.8), -22),
    "fuego_crece": (lambda: ruido(0.6, 60, 1100) * np.sin(np.pi * t_(0.6) / 0.6), -20),
    "baston_golpe": (lambda: suma(tono(320, 0.16, 8, ((1, 1), (2.0, 0.5))), ruido(0.02, 800, 6000) * env(0.02, 0.0005, 4)), -13),
    "baston_golpe_grave": (lambda: suma(tono(270, 0.18, 8, ((1, 1), (2.0, 0.5))), ruido(0.02, 800, 6000) * env(0.02, 0.0005, 4)), -13),
    "mazo_golpe": (lambda: suma(barrido(95, 38, 0.26) * env(0.26, 0.001, 7.0), 0.5 * ruido(0.08, 100, 1500) * env(0.08)), -16),   # v4 (S1): más bajo y más corto, cae sobre «seventeen and over»
    "campanilla_caja": (lambda: tono(2093, 0.7, 5, ((1, 1), (1.5, 0.35), (2.0, 0.2))), -18),
    "subida": (lambda: (0.6 * ruido(11 / FPS, 400, 5000) + 0.4 * barrido(180, 900, 11 / FPS)) * (t_(11 / FPS) / (11 / FPS)) ** 2, -18),
    "explosion": (lambda: suma(barrido(70, 28, 1.3) * env(1.3, 0.004, 3.5), 0.8 * ruido(1.0, 40, 3000) * env(1.0, 0.002, 4.5)), -8),
    "cola_explosion": (lambda: suma(0.8 * ruido(1.3, 30, 300) * env(1.3, 0.05, 3), 0.25 * chispas(1.0, 40)), -23),   # v4 (S4): no pisa el arranque de «thirteen years»
    "implosion": (lambda: (0.5 * barrido(2400, 90, 0.56) + 0.5 * ruido(0.56, 200, 6000)) * (t_(0.56) / 0.56) ** 1.8, -13),
    "gotas": (lambda: suma(*[retraso(0.5 * tono(rng.uniform(700, 1500), 0.06, 7), rng.uniform(0, 0.25)) for _ in range(6)]), -24),
    "asterisco_tic": (lambda: suma(tono(2500, 0.03, 6), 0.5 * ruido(0.012, 2000, 9000) * env(0.012, 0.0003, 4)), -20),
    "escurre": (lambda: (0.6 * ruido(0.5, 400, 3000) + 0.4 * barrido(900, 180, 0.5)) * np.sin(np.pi * t_(0.5) / 0.5), -24),
    "atrapa": (lambda: suma(golpe(210, 0.07), ruido(0.015, 1500, 7000) * env(0.015, 0.0003, 4)), -18),
    # firma del lápiz bumerán (FIRMA_LAPIZ_BUMERAN.md, sección 7)
    "firma_whoosh_regreso": (lambda: silbido(2200, 700, 10 / FPS), -18),
    "firma_atrapada": (lambda: suma(golpe(220, 0.08), ruido(0.02, 1500, 7000) * env(0.02, 0.0003, 4)), -12),
    "firma_chasquido": (lambda: ruido(3 / FPS, 1500, 8000) * env(3 / FPS, 0.0005, 5), -20),
    "firma_whoosh_ida": (lambda: silbido(700, 2400, 15 / FPS), -20),
    # añadidos con el short 5 (regla de tinta, patio de la tienda, paquete)
    "regla_golpe": (lambda: suma(tono(520, 0.12, 9, ((1, 1), (2.3, 0.5))), ruido(0.02, 1200, 8000) * env(0.02, 0.0005, 4)), -13),
    "toque_regla": (lambda: suma(tono(1400, 0.08, 8), 0.4 * ruido(0.01, 2000, 9000) * env(0.01, 0.0003, 4)), -22),
    "farol_choque": (lambda: metal(900), -24),
    "persiana_choque": (lambda: suma(*[retraso(metal(f), i * 2 / FPS) for i, f in enumerate((600, 760, 540))], 0.5 * ruido(0.3, 300, 3000) * env(0.3, 0.002, 4)), -22),
    "papel_rasga": (lambda: ruido(0.2, 2000, 9000) * (0.6 + 0.4 * np.sin(2 * np.pi * 40 * t_(0.2))) * (t_(0.2) / 0.2) ** 0.7, -26),
    "caida_objeto": (lambda: suma(0.35 * silbido(1800, 600, 11 / FPS), retraso(golpe(260, 0.08), 11 / FPS), retraso(0.4 * golpe(300, 0.06), 18 / FPS)), -22),
    "paquete_desliza": (lambda: ruido(28 / FPS, 200, 1800) * np.sin(np.pi * t_(28 / FPS) / (28 / FPS)), -30),
    # añadidos con el piloto del universo (jugadas del banco 2 en el espacio: toque, agarre, despegue y remate)
    "empuje": (lambda: suma(golpe(140, 0.10), 0.4 * ruido(0.08, 300, 2000) * env(0.08, 0.002, 4)), -18),
    "despegue": (lambda: silbido(400, 2600, 0.30), -22),
    "remate": (lambda: suma(golpe(95, 0.30), golpe(190, 0.12)), -11),
    "caida": (lambda: silbido(2600, 500, 0.22), -24),
    "grieta_abre": (lambda: ruido(1.2, 40, 220) * np.sin(np.pi * t_(1.2) / 1.2), -34),
    # añadidos con el piloto del universo v2 (cuaderno dibujado: papel, lápiz, moneda, pasos y gesto). Sintetizados; nadie los ha oído
    "onda_corta": (lambda: suma(barrido(70, 34, 0.5) * env(0.5, 0.004, 4.0), 0.5 * ruido(0.4, 60, 1500) * env(0.4, 0.002, 5.0)), -18),      # la explosión, corta y baja: la onda del rival al crecer
    "trazo_de_lapiz": (lambda: ruido(0.1, 1800, 6500) * (0.6 + 0.4 * np.sin(2 * np.pi * 60 * t_(0.1))) * env(0.1, 0.004, 3.5), -28),      # un golpe de grafito sobre papel
    "moneda": (lambda: suma(tono(rng.uniform(3000, 3200), 0.5, 6, ((1, 1), (1.47, 0.6), (2.09, 0.35), (2.9, 0.2))), 0.5 * ruido(0.008, 2500, 9000) * env(0.008, 0.0003, 4)), -22),      # canto de moneda al sacarla
    "moneda_apoya": (lambda: suma(tono(2400, 0.09, 9, ((1, 1), (1.5, 0.5))), 0.6 * ruido(0.03, 400, 3000) * env(0.03, 0.0005, 5)), -24),      # la moneda se apoya en el papel
    "doblez_de_papel": (lambda: doblez(26 / FPS), -20),      # lo que dura el cruce del motor (26 fotogramas)
    "choque_contra_la_hoja": (lambda: suma(golpe(120, 0.2), 0.8 * ruido(0.18, 300, 5000) * env(0.18, 0.001, 6), retraso(0.4 * doblez(0.3), 0.03)), -14),      # golpe sordo y el papel que se arruga
    "paso_en_papel": (lambda: suma(0.7 * barrido(rng.uniform(160, 200), 90, 0.05) * env(0.05, 0.001, 5), ruido(0.04, 500, 3500) * env(0.04, 0.0005, 5)), -30),
    "suspiro": (lambda: (ruido(0.5, 400, 1300) + 0.4 * ruido(0.5, 1500, 3500)) * np.sin(np.pi * (t_(0.5) / 0.5) ** 0.6) ** 1.5, -28),      # aire que sale: alivio (manual/16, C.3, GESTO)
}


import sonidos_de_accion as SA      # sonidos que nacen de las marcas del motor (chapuzón, ambiente bajo el agua…): tabla MARCA → SONIDO
SONIDOS.update({n: (f, SA.NIVEL[n]) for n, f in SA.banco(SR, rng).items()})
SONIDOS.update(CFG.get("sonidos", {}))      # sonidos propios del video: nombre → (función, pico en dBFS)


def db(x):
    return 10 ** (x / 20)


def poner(pista, x, f, pico_db):
    x = x / (np.abs(x).max() + 1e-9) * db(pico_db)
    a = int(f / FPS * SR)
    if a >= len(pista):
        return
    x = x[:len(pista) - a]
    pista[a:a + len(x)] += x


def pausas():
    """Tramos sin efectos (la pausa de cada golpe) y el silencio total antes del remate. (inicio, fin, también música)"""
    ks = [K[k] for k in CFG["golpes"]]
    if CFG.get("silencio_total_f"):      # el silencio escrito en la partitura, con sus dos fotogramas
        return [(k - 6, k - 1, False) for k in ks] + [(CFG["silencio_total_f"][0], CFG["silencio_total_f"][1], True)]
    return [(k - 6, k - 1, False) for k in ks] + [(K[CFG["remate"]] - SIL_REMATE - 1, K[CFG["remate"]] - 1, True)]      # v4 (S6): 6 f de silencio total medidos; desde 2026-12-06 lo fija cada video


def puerta(solo_total=False):
    g = np.ones(int(DUR * SR))
    r = int(0.012 * SR)
    for a, b, total in pausas():
        if solo_total and not total:
            continue
        i, j = int(a / FPS * SR), int(b / FPS * SR)
        g[i:j] = 0
        g[max(0, i - r):i] = np.minimum(g[max(0, i - r):i], np.linspace(1, 0, min(r, i)))
    return g


VOZ_PISTA = None          # la pista de voz ya a su nivel de mezcla; la pone main() antes de armar los efectos
BAJO_VOZ_DB = 20 * np.log10(0.55 + 0.45 * 0.55)          # lo que la mezcla agacha un efecto mientras hay voz (≈ −2,5 dB)
FRENTE_A_VOZ = {}          # (fotograma, sonido) → pico del efecto en la mezcla menos el rms de la voz en ese momento (dB)


def voz_local(f):
    """Nivel rms (dBFS) de la voz alrededor del fotograma f (de 30 ms antes a 150 ms después). Si ahí hay un hueco entre palabras,
    el de la línea entera. None si f no cae dentro de una línea."""
    l = next((l for l in TL["lineas"] if l["f0"] - 2 <= f <= l["f1"]), None)
    if l is None or VOZ_PISTA is None:
        return None
    r = lambda a, b: 20 * np.log10(np.sqrt((VOZ_PISTA[max(0, int(a * SR)):int(b * SR)] ** 2).mean()) + 1e-9)
    v = r(f / FPS - 0.03, f / FPS + 0.15)
    return float(v if v > -45 else r(l["f0"] / FPS, l["f1"] / FPS))


def nivel_bajo_voz(nombre, f, pico):
    """Pico de un efecto que suena en el fotograma f: su nivel propio, o lo que mande la voz si empieza dentro de una línea."""
    v = voz_local(f)
    if v is not None:
        rel = CFG.get("relativo_a_la_voz", {}).get(nombre)
        if rel is not None: pico = min(pico, max(pico - 12.0, v + rel - BAJO_VOZ_DB))
        elif CFG.get("tope_bajo_voz") is not None and not nombre.startswith("firma_"): pico = min(pico, CFG["tope_bajo_voz"])      # ningún efecto tapa la voz: tope si empieza dentro de una línea
        FRENTE_A_VOZ[(f, nombre)] = round(pico + BAJO_VOZ_DB - v, 1)
    return pico


def pista_efectos(eventos):
    p = np.zeros(int(DUR * SR))
    usados = []
    for e in eventos:
        if e["nombre"] not in SONIDOS:
            raise SystemExit(f"Falta el sonido «{e['nombre']}»")
        fn, pico = SONIDOS[e["nombre"]]
        pico = CFG.get("niveles", {}).get(e["nombre"], pico)                       # nivel propio del video para un sonido
        pico = nivel_bajo_voz(e["nombre"], e["cuadro"], pico)
        poner(p, fn((e["hasta"] - e["cuadro"]) / FPS) if e.get("hasta") else fn(), e["cuadro"], pico); usados.append((e["cuadro"], e["nombre"], pico))
    for f, n in CFG.get("firma", ((0, "firma_whoosh_regreso"), (10, "firma_atrapada"), (N - 17, "firma_chasquido"), (N - 15, "firma_whoosh_ida"))):      # un video con la firma en el motor declara sus fotogramas
        fn, pico = SONIDOS[n]; pico = nivel_bajo_voz(n, f, pico); poner(p, fn(), f, pico); usados.append((f, n, pico))
    # ambientes largos del video (crepitar, zumbido…): (desde, hasta, nivel en dBFS)
    for a, b, nivel in CFG.get("ambientes", ()):
        d = (b - a) / FPS
        poner(p, chispas(d, int(d * 28)) + 0.4 * ruido(d, 100, 700), a, nivel)
    # soplos: el aire de quien vuela (estela), continuo y bajo: (desde, hasta, nivel en dBFS); entra y sale en rampa
    for a, b, nivel in CFG.get("soplos", ()):
        d = (b - a) / FPS; t = t_(d); x = ruido(d, 180, 1400) * (0.8 + 0.2 * np.sin(2 * np.pi * 0.7 * t)) * np.minimum(1, np.minimum(t, d - t) / 0.25)
        poner(p, x, a, nivel)
    g = puerta()
    # el contacto (K−1 / K) no se calla: la puerta termina en K−1
    return p * g, sorted(usados)


def pista_musica_tic():
    """Patrón «tic»: un tic que acelera de 90 a 150 pulsos por minuto hasta el remate, corte total, y después un latido lento
    hasta el cierre. CFG["tic"] = dict(desde, hasta, vuelve, ultimo): fotogramas."""
    p = np.zeros(int(DUR * SR))
    c = CFG["tic"]
    tic = lambda: suma(tono(1800, 0.03, 6, ((1, 1), (2.1, 0.3))), 0.4 * ruido(0.01, 2500, 9000) * env(0.01, 0.0003, 4))
    latido = lambda: suma(barrido(95, 45, 0.14) * env(0.14, 0.001, 5), retraso(0.6 * barrido(85, 42, 0.12) * env(0.12, 0.001, 5), 0.2))
    f = float(c["desde"])
    while f < c["hasta"]:
        u = (f - c["desde"]) / (c["hasta"] - c["desde"])
        poner(p, tic(), f, -30 + 4 * u)
        f += FPS * 60 / (90 + 60 * u)
    f = float(c["vuelve"])
    while f < c["ultimo"] - 20:
        poner(p, latido(), f, -27); f += FPS * 60 / 56
    poner(p, tic(), c["ultimo"], -28)
    g = puerta()
    return p * g


def pista_musica():
    """Solo percusión, 120 pulsos por minuto (un pulso cada 15 f). Sube una capa tras cada golpe; calla en las pausas."""
    p = np.zeros(int(DUR * SR))
    bombo = lambda: barrido(110, 42, 0.16) * env(0.16, 0.001, 5)
    palo = lambda: tono(420, 0.05, 6, ((1, 1), (2.4, 0.4)))
    plato = lambda: ruido(0.04, 6000, 13000) * env(0.04, 0.0005, 5)
    caja = lambda: suma(ruido(0.09, 900, 6000) * env(0.09, 0.0005, 5), 0.5 * tono(190, 0.08, 7))
    capas = CFG["capas"]; calla = CFG["musica_calla"]
    callas = [calla] if calla and not isinstance(calla[0], (tuple, list)) else list(calla)      # una pareja (desde, hasta) o varias
    def nivel(f):
        n = 0
        for a, v in capas:
            if f >= a:
                n = v
        return n
    for f in range(30, N - 30, 15):
        n = nivel(f); pulso = (f - 30) // 15
        if any(a <= f < b for a, b in callas) or n == 0:
            continue
        if n == 0.5:
            if pulso % 2 == 0:
                poner(p, palo(), f, -30)
            continue
        poner(p, bombo(), f, -22 if pulso % 2 == 0 else -27)
        if n >= 2:
            poner(p, plato(), f + 7.5, -32)
        if n >= 3 and pulso % 2 == 1:
            poner(p, caja(), f, -26)
        if n >= 4:
            poner(p, palo(), f + 3.75, -31); poner(p, palo(), f + 11.25, -31)
        if n >= 5 and pulso % 4 == 3:
            poner(p, caja(), f + 7.5, -29)
        if n >= 6:
            poner(p, plato(), f + 3.75, -34); poner(p, plato(), f + 11.25, -34)
    g = puerta()
    a = int((N - 24) / FPS * SR)
    g[a:] *= db(-6)
    return p * g


def pista_fondo():
    """Fondo sostenido (manual/08, «Mezcla»): una nota grave tenida con su quinta, sin melodía. No lleva pulso ni pausas de golpe:
    solo calla en el silencio total (lo hace la mezcla). Sale sin nivel fijado: main() lo pone por debajo de la percusión."""
    c = CFG["fondo"] if isinstance(CFG["fondo"], dict) else {}
    f0 = float(c.get("nota_hz", 110.0)); n = int(DUR * SR); t = np.arange(n) / SR
    # raíz, quinta, octava y la quinta de arriba (para que se oiga en un altavoz chico); cada una con un batido leve y un vaivén lento
    x = sum(a * (np.sin(2 * np.pi * f0 * m * t + i) + 0.25 * np.sin(2 * np.pi * (f0 * m + 0.31 + 0.07 * i) * t)) * (1 + 0.12 * np.sin(2 * np.pi * (0.11 + 0.04 * i) * t + 2 * i))
            for i, (m, a) in enumerate(((1, 1.0), (1.5, 0.6), (2, 0.35), (3, 0.15))))
    g = np.ones(n)
    for a, b, sube in CFG.get("fondo_realce", ()):      # el acorde: sube y suma su tercera mayor, con rampas de 0,15 s
        i, j, r = int(a / FPS * SR), min(n, int(b / FPS * SR)), int(0.15 * SR)
        e = np.zeros(n); e[i:j] = 1; e[i:i + r] = np.linspace(0, 1, len(e[i:i + r])); e[max(i, j - 4 * r):j] = np.minimum(e[max(i, j - 4 * r):j], np.linspace(1, 0, j - max(i, j - 4 * r)))
        x = x + e * 0.5 * np.sin(2 * np.pi * f0 * 2.52 * t); g = g * (1 + (db(sube) - 1) * e)
    r = int(0.3 * SR); g[:r] *= np.linspace(0, 1, r); g[-r:] *= np.linspace(1, 0, r)      # entra y sale en rampa: ni un clic al abrir ni al cortar
    return x * g


def TL_f(lid):
    return next(l["f0"] for l in TL["lineas"] if l["id"] == lid)


def leer(ruta):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(ruta), "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32).astype(np.float64)


def guardar(ruta, x):
    y = np.clip(np.round(x * 32767.0), -32768, 32767).astype("<i2")
    with wave.open(str(ruta), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes())


def medir(ruta):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(ruta), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True)
    res = r.stderr[r.stderr.rfind("Summary:"):]
    lufs = float(re.search(r"I:\s+(-?[\d.]+)", res).group(1)); pico = float(re.search(r"Peak:\s+(-?[\d.]+)", res).group(1))
    return lufs, pico


def main():
    ev = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))["eventos"]
    if callable(CFG.get("eventos")): ev = CFG["eventos"](ev)      # el video decide qué sonido lleva cada marca del motor y añade los suyos
    _m = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8")).get("medidas", {}).get("marcas", [])      # toda marca visual con consecuencia trae su sonido
    ev = ev + [e for e in SA.eventos_de_marcas(_m) if not any(x["nombre"] == e["nombre"] and abs(x["cuadro"] - e["cuadro"]) <= 2 for x in ev)]
    if SA.faltan(_m, ev): raise SystemExit(f"NO PASA: marcas sin sonido: {[x['nombre'] for x in SA.faltan(_m, ev)]}")
    SAL.mkdir(parents=True, exist_ok=True)
    n = int(DUR * SR)
    voz = leer(AUDIO / CFG.get("voz", "dialogo_110.wav")); voz = np.pad(voz, (0, max(0, n - len(voz))))[:n]
    if CFG.get("voz_lufs") is not None:      # la pista de voz, a un nivel fijo antes de mezclar (en coma flotante: no recorta)
        guardar(SAL / "_v0.wav", voz * 0.25); voz = voz * db(CFG["voz_lufs"] - (medir(SAL / "_v0.wav")[0] + 12.04)); (SAL / "_v0.wav").unlink()
    global VOZ_PISTA; VOZ_PISTA = voz
    efectos, usados = pista_efectos(ev)
    musica = (pista_musica_tic() if CFG.get("musica") == "tic" else pista_musica()) * db(12.0)       # ≈ −30 LUFS: por debajo de la voz y de los golpes
    fondo_lufs = None
    if CFG.get("fondo"):      # fondo sostenido bajo la percusión: su nivel se fija midiendo la percusión (por defecto 6 dB por debajo)
        guardar(SAL / "_p.wav", musica); lp = medir(SAL / "_p.wav")[0]; fondo = pista_fondo(); fondo *= 0.05 / (np.abs(fondo).max() + 1e-9)
        guardar(SAL / "_f.wav", fondo); lf = medir(SAL / "_f.wav")[0]; (SAL / "_p.wav").unlink(); (SAL / "_f.wav").unlink()
        fondo_lufs = lp - float((CFG["fondo"] if isinstance(CFG["fondo"], dict) else {}).get("bajo_percusion_db", 6.0))
        musica = musica + fondo * db(fondo_lufs - lf)
    for a, b, sube in CFG.get("musica_tramos_db", ()):      # la música de un tramo, más arriba o más abajo (rampas de 0,2 s)
        i, j, r = int(a / FPS * SR), min(n, int(b / FPS * SR)), int(0.2 * SR); e = np.zeros(n); e[i:j] = 1
        e[i:i + r] = np.linspace(0, 1, len(e[i:i + r])); e[max(i, j - r):j] = np.linspace(1, 0, j - max(i, j - r)); musica = musica * (1 + (db(sube) - 1) * e)
    # la música y los efectos largos se agachan bajo la voz (envolvente de la voz, 60 ms)
    e = np.abs(voz); k = int(0.06 * SR); e = np.convolve(e, np.ones(k) / k, mode="same")
    agacha = 1 - 0.45 * np.clip(e / 0.05, 0, 1)
    total = puerta(solo_total=True)
    # ganancia por línea (dB), con rampas de 30 ms: para igualar una voz que salió más baja que la otra
    r = int(0.03 * SR); gan = np.ones(n)
    for lid, sube in CFG.get("ganancias", {}).items():
        lc = next(l for l in TL["lineas"] if l["id"] == lid); c0, c1 = int(lc["f0"] / FPS * SR), int(lc["f1"] / FPS * SR)
        gan[c0:c1] = db(sube); gan[max(0, c0 - r):c0] = np.linspace(1, db(sube), min(r, c0)); gan[c1:c1 + r] = np.linspace(db(sube), 1, len(gan[c1:c1 + r]))
    voz = voz * gan
    # v4 (S1): los efectos se agachan más bajo la voz (antes 0.75 + 0.25·agacha)
    mezcla = voz + efectos * (0.55 + 0.45 * agacha) + musica * agacha
    mezcla *= total
    guardar(SAL / "efectos.wav", efectos); guardar(SAL / "musica.wav", musica)
    techo = db(CFG.get("techo", -1.6))      # el AAC sube el pico real ≈ 1,2 dB: un video nuevo declara techo=-3.0
    for _ in range(int(CFG.get("vueltas_de_nivel", 1))):
        guardar(SAL / "_m.wav", mezcla * min(1.0, 0.99 / (np.abs(mezcla).max() + 1e-9)))
        l, p = medir(SAL / "_m.wav"); l -= 20 * np.log10(min(1.0, 0.99 / (np.abs(mezcla).max() + 1e-9)))
        mezcla *= db(-14.0 - l)
        if np.abs(mezcla).max() > techo:             # limitador suave solo en los picos (la explosión)
            s = np.abs(mezcla) > techo * 0.8
            mezcla[s] = np.sign(mezcla[s]) * (techo * 0.8 + (techo * 0.2) * np.tanh((np.abs(mezcla[s]) - techo * 0.8) / (techo * 0.2)))
    guardar(SAL / "mezcla_final.wav", mezcla)
    (SAL / "_m.wav").unlink()
    l2, p2 = medir(SAL / "mezcla_final.wav")
    guardar(SAL / "_v.wav", voz); lv, pv = medir(SAL / "_v.wav"); (SAL / "_v.wav").unlink()
    lm, _ = medir(SAL / "musica.wav"); le, pe = medir(SAL / "efectos.wav")
    sil_f = list(CFG["silencio_total_f"]) if CFG.get("silencio_total_f") else [K[CFG["remate"]] - SIL_REMATE, K[CFG["remate"]] - 1]
    i0, i1 = int(sil_f[0] / FPS * SR), int(sil_f[1] / FPS * SR)
    # separación voz–música medida donde hay voz (la música ya agachada) y nivel de la música donde no la hay
    hay = np.zeros(n, bool)
    for lc in TL["lineas"]: hay[int(lc["f0"] / FPS * SR):int(lc["f1"] / FPS * SR)] = True
    def tramo(x, nombre):
        guardar(SAL / nombre, x); v = medir(SAL / nombre)[0]; (SAL / nombre).unlink(); return v
    sep = mus_sola = None
    if hay.sum() > 3 * SR and (~hay).sum() > 3 * SR:
        sep = round(tramo(voz[hay], "_sv.wav") - tramo((musica * agacha)[hay], "_sm.wav"), 1); mus_sola = tramo(musica[~hay], "_ss.wav")
    por_tramo = {}
    for nt, a, b in CFG.get("tramos", ()):      # la misma medida, tramo por tramo (donde hay 2 s de voz o más)
        m_ = hay.copy(); m_[:int(a / FPS * SR)] = False; m_[int(b / FPS * SR):] = False
        if m_.sum() > 2 * SR: por_tramo[str(nt)] = round(tramo(voz[m_], "_sv.wav") - tramo((musica * agacha)[m_], "_sm.wav"), 1)
    # sonido callado: ventanas de 20 ms de la mezcla por debajo de −60 dBFS, fuera del silencio escrito antes del remate.
    # Origen: el piloto TIN-EN-L-001 callaba el 25 % (música de pulso y vacío); las referencias medidas por el Motor, 1–9 %.
    v = SR // 50; kk = len(mezcla) // v; cal = np.sqrt((mezcla[:kk * v].reshape(kk, v) ** 2).mean(axis=1)) < db(-60.0)
    cal[i0 // v:i1 // v + 1] = False
    cam = np.diff(np.r_[0, cal.astype(int), 0]); largo = (np.where(cam == -1)[0] - np.where(cam == 1)[0])
    callado_pct, callado_max = round(100 * float(cal.mean()), 1), round(float(largo.max()) / 50 if len(largo) else 0.0, 2)
    medidas = {"mezcla_LUFS": l2, "mezcla_pico_dBTP": p2, "voz_LUFS": lv, "musica_LUFS": lm, "efectos_LUFS": le, "efectos_pico_dBFS": pe,
               "silencio_total_f": sil_f, **({"fondo_LUFS": round(fondo_lufs, 1)} if fondo_lufs is not None else {}),
               "separacion_voz_musica_lu": sep, "separacion_norma_lu": list(SEPARACION_LU), "musica_sin_voz_LUFS": mus_sola, **({"separacion_por_tramo_lu": por_tramo} if por_tramo else {}), "sonido_callado_pct": callado_pct, "sonido_callado_mas_largo_s": callado_max, "sonido_callado_tope": list(CALLADO), "pico_en_el_silencio": float(np.abs(mezcla[i0:i1]).max()),
               "eventos": [{"f": f, "sonido": s, "pico_dBFS": round(float(d), 1), **({"frente_a_voz_db": FRENTE_A_VOZ[(f, s)]} if (f, s) in FRENTE_A_VOZ else {})} for f, s, d in usados]}
    (SAL / "medidas_audio.json").write_text(json.dumps(medidas, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print({k: v for k, v in medidas.items() if k != "eventos"}, len(usados), "eventos")
    if sep is not None and not SEPARACION_LU[0] <= sep <= SEPARACION_LU[1]:
        print(f"AVISO   separación voz–música de {sep} LU mientras hay voz; la norma es {SEPARACION_LU[0]}–{SEPARACION_LU[1]} (manual/08). Se corrige o se justifica en la firma de sonido.")
    if callado_pct > CALLADO[0] or callado_max > CALLADO[1]:
        print(f"AVISO   sonido callado el {callado_pct} % del tiempo (el más largo, {callado_max} s) fuera del silencio escrito; el tope de arranque es {CALLADO[0]} % y {CALLADO[1]} s (hipótesis, motor 9b.3). Se corrige o se justifica en la firma de sonido.")


if __name__ == "__main__":
    main()
