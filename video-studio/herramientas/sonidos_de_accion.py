#!/usr/bin/env python3
"""Sonidos que nacen de la acción: toda marca visual con consecuencia física trae su sonido. Una sola copia para todos los videos.

Causa (dueño, 2026-12-14: «cuando entran al agua no hay ruido; ¿cómo vas a corregir eso en este y otros videos?»): el motor
dibujaba la salpicadura y dejaba su marca en `medidas.marcas`, pero ningún sonido salía de esa marca; el sonido dependía de que
alguien se acordara de escribirlo. Aquí queda la tabla MARCA → SONIDO: quien dibuja la acción ya pidió el sonido.

  - `MARCAS`: qué sonido lleva cada marca del motor (por nombre o por prefijo) y cuáles son obligadas.
  - `eventos_de_marcas(marcas, desfase)`: la lista de sonidos con su fotograma, lista para mezclar.
  - `faltan(marcas, eventos)`: marcas obligadas sin sonido a ±2 fotogramas. Si devuelve algo, la pieza NO pasa.
  - `banco(SR, rng)`: los sonidos, sintetizados con numpy (0 créditos). Nadie los ha oído: los valida un oído humano.
`sonido_canal.py` suma este banco y estos eventos a los suyos. Para una prueba por tramos (sin video.py):

  python herramientas/sonidos_de_accion.py --tramo <eventos.json> <desfase_f> [--tramo …] --n <fotogramas> \
         [--voz <wav de la pieza, ya colocada>] --salida <mezcla.wav>
"""
import json, sys, wave
from pathlib import Path
import numpy as np

FPS = 30
# marca (nombre exacto o prefijo con *) → (sonido o función de la marca, obligada)
MARCAS = {
    "salpicadura": (lambda m: "chapuzon_chico" if m.get("k", 1) < 0.6 else "chapuzon" if m.get("k", 1) < 1.3 else "chapuzon_grande", True),
    "bajo_el_agua": ("ambiente_bajo_el_agua", True),      # dura lo que dura la marca
    "hilo_de_burbujas": ("burbujas", False),
    "posarse_*": ("posarse", True),      # los pies tocan el barro: blando y grave
    "recoge_lapiz": ("recoge_lapiz", True),      # sale del barro y queda en la mano
    "saca_hoja": ("papel", True),
    "dibuja_*": ("trazo_lapiz", True),      # dura lo que dura el dibujo
    "doblez": ("doblez", True),
    "lanza_lapiz": ("lanza", True),      # la firma: el brazo y el silbido del lápiz
    "sube_nadando": ("burbujas", True),
    "lapiz_sube": ("lanza", True),      # sale del agua y se va: el mismo silbido de la firma
    "luz_apaga": ("luz_apaga", True),
    "codazo": ("codo", True),      # el golpe que hace caer el lápiz
    "tropiezo": ("paso", True),      # a oscuras Tin choca con Tan: un golpe blando y corto (océano g2)
    "luz_enciende": ("luz_enciende", True),      # el farol dibujado se prende: un toque de papel y un brillo que sube
    "aletea_*": ("aleteo", True),      # un animal de aletas se mueve cerca: empujón de agua blando (pulpo dumbo, océano g2)
    "roba_farol": ("aleteo", True),      # el pulpo abraza el farol y se lo lleva
    "quita_farol": ("recoge_lapiz", True),      # Tin le quita el farol: el mismo agarre que recoger el lápiz
    "roce_*": ("roce", True),      # un pez pasa cerca: agua que se desliza, sin golpe
    "dispersa_*": ("dispersan", True),      # bichos chicos que salen corriendo: tic-tic agudos y blandos
}
NIVEL = {"codo": -16, "paso": -26, "ola": -30, "firma_regreso": -18, "firma_atrapada": -13, "firma_ida": -16, "chapuzon_chico": -24, "chapuzon": -14, "chapuzon_grande": -11, "ambiente_bajo_el_agua": -30, "burbujas": -30, "luz_enciende": -20, "posarse": -20, "recoge_lapiz": -20, "papel": -24, "trazo_lapiz": -26, "doblez": -18, "lanza": -14, "luz_apaga": -24, "aleteo": -24, "roce": -28, "dispersan": -26}
CON_DURACION = ("ola", "ambiente_bajo_el_agua", "burbujas", "trazo_lapiz", "doblez", "roce")


def _regla(nombre):
    if nombre in MARCAS: return MARCAS[nombre]
    return next((v for k, v in MARCAS.items() if k.endswith("*") and nombre.startswith(k[:-1])), None)


def eventos_de_marcas(marcas, desfase=0):
    ev = []
    for m in marcas or ():
        r = _regla(m["nombre"])
        if not r: continue
        s = r[0](m) if callable(r[0]) else r[0]
        ev.append({"nombre": s, "cuadro": m["f0"] + desfase, "hasta": (m["f1"] + desfase) if m.get("f1") is not None else None, "de_marca": m["nombre"]})
    return ev


def faltan(marcas, eventos, desfase=0):
    """Marcas obligadas que no tienen un sonido a ±2 fotogramas."""
    cu = [e["cuadro"] for e in eventos]
    return [m for m in marcas or () if (_regla(m["nombre"]) or (0, False))[1] and not any(abs(c - (m["f0"] + desfase)) <= 2 for c in cu)]


def banco(SR=48000, rng=None):
    rng = rng or np.random.default_rng(4004)
    t_ = lambda d: np.arange(int(d * SR)) / SR

    def ruido(d, f0, f1):
        x = rng.standard_normal(int(d * SR)); X = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR)
        X[(fr < f0) | (fr > f1)] = 0; y = np.fft.irfft(X, len(x)); return y / (np.abs(y).max() + 1e-9)

    def poner(y, x, s, g=1.0):
        i = int(s * SR); x = x[:max(0, len(y) - i)]; y[i:i + len(x)] += g * x

    def burbuja(f=None, d=None):      # una burbuja: tono que sube y se apaga (resonancia de Minnaert: más chica, más aguda)
        f = f or rng.uniform(380, 1100); d = d or rng.uniform(0.035, 0.08); t = t_(d)
        return np.sin(2 * np.pi * np.cumsum(f * (1 + 0.7 * t / d)) / SR) * np.exp(-5 * t / d) * np.minimum(1, t / 0.003)

    def chapuzon(k=1.0):
        d = 0.9 + 0.7 * k; y = np.zeros(int(d * SR)); t = t_(d)
        # 1) la palmada del cuerpo contra el agua: grave y seca
        dg = 0.12 + 0.06 * k; tg = t_(dg)
        poner(y, np.sin(2 * np.pi * np.cumsum(170 * (60 / 170) ** (tg / dg)) / SR) * np.exp(-6 * tg / dg), 0, 0.5 + 0.35 * k)
        # 2) el agua que salta: ruido ancho que abre de golpe y cae; lo agudo se va antes que lo grave
        poner(y, ruido(d, 250, 2500) * np.minimum(1, t / 0.006) * np.exp(-3.2 * t / (0.35 + 0.3 * k)), 0, 0.9)
        poner(y, ruido(d, 2500, 11000) * np.minimum(1, t / 0.004) * np.exp(-5.5 * t / (0.22 + 0.18 * k)), 0, 0.7)
        # 3) el aire que arrastró: burbujas que suben, muchas al principio y pocas al final
        for _ in range(int(10 + 22 * k)):
            poner(y, burbuja(), rng.uniform(0.05, 0.25) + rng.random() ** 2 * (d - 0.4), rng.uniform(0.12, 0.35))
        # 4) las gotas de la corona que vuelven a caer
        for _ in range(int(4 + 9 * k)):
            poner(y, burbuja(rng.uniform(1300, 2600), 0.03), rng.uniform(0.35, 0.35 + 0.5 * k), rng.uniform(0.06, 0.16))
        return y

    def burbujas(d=1.2):
        y = np.zeros(int(d * SR))
        for _ in range(int(7 * d)): poner(y, burbuja(), rng.uniform(0, d - 0.1), rng.uniform(0.3, 1))
        return y

    def ambiente(d):      # bajo el agua todo suena tapado: rumor grave que respira, con alguna burbuja lejana
        t = t_(d); y = ruido(d, 35, 320) * (0.75 + 0.25 * np.sin(2 * np.pi * 0.23 * t)) + 0.35 * ruido(d, 320, 900) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.11 * t + 1))
        for _ in range(int(1.2 * d)): poner(y, burbuja(rng.uniform(300, 700)), rng.uniform(0, d - 0.1), rng.uniform(0.15, 0.4))
        r = min(0.4, d / 4); return y * np.minimum(1, np.minimum(t, d - t) / r)

    def luz():
        d = 0.7; t = t_(d); y = np.zeros(int(d * SR))
        poner(y, ruido(0.05, 1500, 8000) * np.exp(-40 * t_(0.05)), 0, 0.5)      # el papel que se despega
        poner(y, sum(a * np.sin(2 * np.pi * f * t) for f, a in ((880, 1), (1320, 0.5), (1760, 0.3))) * np.minimum(1, t / 0.08) * np.exp(-4 * t / d), 0.04, 0.6)
        return y

    def posarse():
        d = 0.8; t = t_(d); y = ruido(d, 60, 500) * np.minimum(1, t / 0.05) * np.exp(-4 * t / d)
        poner(y, np.sin(2 * np.pi * np.cumsum(90 * (45 / 90) ** (t_(0.25) / 0.25)) / SR) * np.exp(-5 * t_(0.25) / 0.25), 0, 0.8); return y

    def recoge():
        y = np.zeros(int(0.35 * SR)); poner(y, ruido(0.16, 150, 900) * np.sin(np.pi * t_(0.16) / 0.16), 0, 0.7); poner(y, np.sin(2 * np.pi * 210 * t_(0.08)) * np.exp(-50 * t_(0.08)), 0.15, 0.9); return y

    def papel(d=0.3):      # papel que se mueve: soplo agudo con crujidos
        t = t_(d); y = 0.5 * ruido(d, 1500, 8000) * np.sin(np.pi * t / d)
        for _ in range(int(26 * d)): poner(y, ruido(0.02, 2000, 9000) * np.exp(-220 * t_(0.02)), rng.uniform(0, max(0.01, d - 0.03)), rng.uniform(0.3, 1))
        return y

    def trazo(d):      # grafito: raspado que va y viene, unas 5 rayas por segundo (el motor mueve la mano cada 6 fotogramas)
        t = t_(d); return ruido(d, 1800, 6500) * np.abs(np.sin(np.pi * 5 * t)) ** 0.7 * (0.8 + 0.2 * np.sin(2 * np.pi * 0.9 * t)) * np.minimum(1, np.minimum(t, d - t) / 0.05)

    def lanza(d=0.6):      # golpe de aire que sube y se aleja
        t = t_(d); e = np.minimum(1, t / 0.05) * np.exp(-5 * t); return ruido(d, 500, 3500) * e + 0.35 * np.sin(2 * np.pi * (380 * t + 650 * t ** 2)) * e

    def apaga():
        t = t_(0.2); return np.sin(2 * np.pi * (520 * t - 900 * t ** 2)) * np.exp(-22 * t) + 0.3 * ruido(0.2, 1500, 6000) * np.exp(-60 * t)

    def golpe(f, d):
        t = t_(d); return np.sin(2 * np.pi * np.cumsum(f * (0.45 ** (t / d))) / SR) * np.exp(-6 * t / d) + 0.35 * ruido(d, 800, 5000) * np.exp(-30 * t / d)

    def silbo(a, b, d):      # la firma del lápiz: aire y tono que se deslizan, el mismo carácter de sonido_canal.py
        t = t_(d); return (0.6 * ruido(d, 500, 4500) + 0.4 * np.sin(2 * np.pi * np.cumsum(a * (b / a) ** (t / d)) / SR)) * np.sin(np.pi * t / d) ** 1.2

    def ida():      # chasquido de la mano y el lápiz que se va
        y = np.zeros(int(0.62 * SR)); poner(y, ruido(0.1, 1500, 8000) * np.exp(-50 * t_(0.1)), 0, 0.7); poner(y, silbo(700, 2400, 0.5), 0.06, 1); return y

    def aleteo(d=0.9):      # dos o tres empujones de agua grave, blandos, como aletas que abren y cierran
        y = np.zeros(int(d * SR))
        for k in range(3): poner(y, ruido(0.28, 80, 600) * np.sin(np.pi * t_(0.28) / 0.28) ** 2, k * d / 3.2, 1 - 0.25 * k)
        return y

    def roce(d=1.0):      # agua que se desliza junto a algo que nada
        t = t_(d); return ruido(d, 200, 1400) * np.sin(np.pi * t / d) ** 1.5

    def dispersan(d=0.6):      # bichitos que se van: golpecitos agudos y cortos que se espacian
        y = np.zeros(int(d * SR))
        for i in range(9): poner(y, ruido(0.015, 2500, 7000) * np.exp(-260 * t_(0.015)), d * (i / 9) ** 1.6, 0.9 - 0.06 * i)
        return y

    def ola(d):      # el agua contra el muelle, de día: va y viene, sin nada grave
        t = t_(d); y = ruido(d, 250, 2200) * (0.45 + 0.55 * np.sin(2 * np.pi * 0.28 * t) ** 2); r = min(0.6, d / 4); return y * np.minimum(1, np.minimum(t, d - t) / r)

    return {"codo": lambda d=None: golpe(230, 0.1), "paso": lambda d=None: golpe(150, 0.07), "ola": lambda d=None: ola(d or 3.0), "firma_regreso": lambda d=None: silbo(2200, 700, 0.3), "firma_atrapada": lambda d=None: golpe(260, 0.09), "firma_ida": lambda d=None: ida(),
            "lanza": lambda d=None: lanza(), "luz_apaga": lambda d=None: apaga(), "recoge_lapiz": lambda d=None: recoge(), "papel": lambda d=None: papel(), "trazo_lapiz": lambda d=None: trazo(d or 1.2), "doblez": lambda d=None: papel(d or 0.87), "posarse": lambda d=None: posarse(), "luz_enciende": lambda d=None: luz(), "aleteo": lambda d=None: aleteo(), "roce": lambda d=None: roce(d or 1.0), "dispersan": lambda d=None: dispersan(), "chapuzon_chico": lambda d=None: chapuzon(0.3), "chapuzon": lambda d=None: chapuzon(1.0), "chapuzon_grande": lambda d=None: chapuzon(1.8),
            "burbujas": lambda d=None: burbujas(d or 1.2), "ambiente_bajo_el_agua": lambda d=None: ambiente(d or 3.0)}


def pista(eventos, n_fotogramas, SR=48000):
    B = banco(SR); p = np.zeros(int(n_fotogramas / FPS * SR))
    for e in eventos:
        d = (e["hasta"] - e["cuadro"]) / FPS if e.get("hasta") else None
        x = B[e["nombre"]](d) if e["nombre"] in CON_DURACION else B[e["nombre"]]()
        x = x / (np.abs(x).max() + 1e-9) * 10 ** (NIVEL[e["nombre"]] / 20)
        i = int(e["cuadro"] / FPS * SR); x = x[:max(0, len(p) - i)]; p[i:i + len(x)] += x
    return p


def _leer(ruta, SR=48000):
    with wave.open(str(ruta)) as w:
        assert w.getframerate() == SR and w.getsampwidth() == 2, f"{ruta}: se espera 48 kHz y 16 bits"
        x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float) / 32768
        return x.reshape(-1, w.getnchannels()).mean(axis=1)


def main():
    a = sys.argv[1:]; tramos = [(a[i + 1], int(a[i + 2])) for i, x in enumerate(a) if x == "--tramo"]
    n = int(a[a.index("--n") + 1]); sal = Path(a[a.index("--salida") + 1]); SR = 48000
    ev, marcas_todas = [], []
    for ruta, des in tramos:
        m = json.loads(Path(ruta).read_text(encoding="utf-8")).get("medidas", {}).get("marcas", [])
        e = eventos_de_marcas(m, des); ev += e; marcas_todas += [(x, des) for x in m]
        f = faltan(m, e, des)
        if f: raise SystemExit(f"NO PASA: marcas sin sonido en {ruta}: {[x['nombre'] for x in f]}")
    p = pista(ev, n, SR)
    if "--voz" in a:
        v = _leer(a[a.index("--voz") + 1], SR); v = np.pad(v, (0, max(0, len(p) - len(v))))[:len(p)]
        k = int(0.06 * SR); e = np.convolve(np.abs(v), np.ones(k) / k, mode="same")      # los efectos se agachan bajo la voz
        p = v + p * (1 - 0.5 * np.clip(e / 0.05, 0, 1))
    p = np.clip(p, -0.98, 0.98)
    with wave.open(str(sal), "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((p * 32767).astype(np.int16).tobytes())
    print(json.dumps({"sonidos": [(e["cuadro"], e["nombre"]) for e in sorted(ev, key=lambda x: x["cuadro"])], "marcas": len(marcas_todas), "salida": str(sal)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
