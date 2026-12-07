#!/usr/bin/env python3
"""Casos de prueba de la revisión de la partitura en validar_prompt.py (0 créditos, segundos).

Uso: python herramientas/probar_validar_prompt.py

Arma partituras de prueba en una carpeta temporal y comprueba que `revisar_partitura` diga lo que debe: una partitura
bien llena pasa sin errores y cada falta conocida se sigue viendo. Quien toque `revisar_partitura` corre esto antes de
subir; si un caso deja de fallar, el control se aflojó. Los textos son inventados: no llevan datos de ningún video.
"""
import copy, json, pathlib, sys, tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from validar_prompt import revisar_partitura  # noqa: E402

MD = """# Partitura
## 0. Datos del video
| Campo | Valor |
|---|---|
| Código y título de trabajo | PRU-EN-S-001 |
| Formato y duración | Short 9:16 |

## 2. La partitura
| # | Tramo | Qué se comunica |
|---|---|---|
| 1 | 0-120 | una |
| 2 | 120-300 | dos |
| 3 | 300-420 | tres |

## 3. Reglas
"""


def tramo(n, a, b, voz, **mas):
    t = {"n": n, "fotogramas": [a, b], "comunica": "algo", "paso": "gancho", "emocion": "E03", "intensidad": 3,
         "ritmo": "acelera", "voz": voz, "sonido": {"silencio_s": 0}, "dato": {"cifra": None, "equivalencia": None},
         "medida": {"produccion": "M4", "publico": "retencion_tramo"}}
    t.update(mas)
    return t


def linea(quien, texto, estilo):
    return {"quien": quien, "texto": texto, "estilo": estilo}


BUENA = {
    "codigo": "PRU-EN-S-001", "pregunta_abierta": "How far can a paper plane really fly?",
    "topes": {"silencio_voz_s": 1.5},
    "tramos": [
        tramo(1, 0, 120, linea("tan", "How far can a plain paper plane really fly today?", "curious, leaning in")),
        tramo(2, 120, 300, [linea("tin", "You could cross a whole football field with it.", "bright, a little smug"),
                            linea("tan", "And you would still have plenty of room to spare.", "warm, amused")],
              dato={"cifra": "69.14 m", "equivalencia": "a whole football field"}),
        tramo(3, 300, 420, None, sonido={"silencio_s": 2.0}),
    ],
}


def cambia(f):
    p = copy.deepcopy(BUENA)
    f(p)
    return p


def _sin_estilo(p): del p["tramos"][0]["voz"]["estilo"]
def _estilo_es(p): p["tramos"][0]["voz"]["estilo"] = "curiosa, con emoción"
def _estilo_largo(p): p["tramos"][0]["voz"]["estilo"] = "curious and leaning in a lot"
def _estilo_una(p): p["tramos"][0]["voz"]["estilo"] = "curious"
def _estilo_repetido(p): p["tramos"][1]["voz"][1]["estilo"] = "Bright, a little smug"
def _linea_corta(p): p["tramos"][0]["voz"]["texto"] = "How far?"
def _linea_cinco(p): p["tramos"][0]["voz"]["texto"] = "How far can it fly?"
def _linea_siete(p): p["tramos"][0]["voz"]["texto"] = "How far can a paper plane fly?"
def _sin_voz(p): p["tramos"][2]["sonido"] = {"silencio_s": 0}
def _cifra_sola(p): p["tramos"][1]["dato"]["equivalencia"] = None
def _cifra_dicha(p):
    p["tramos"][0]["voz"]["texto"] = "The record flight is 69 meters long, believe it."
def _cantidad(p):
    p["tramos"][0]["voz"]["texto"] = "People have folded a million of these already."
def _sin_quien(p): p["tramos"][0]["voz"]["quien"] = ""


# nombre, partitura, textos que deben salir en errores, textos que deben salir en avisos
CASOS = [
    ("partitura bien llena", BUENA, [], []),
    ("falta voz.estilo", cambia(_sin_estilo), ["falta «voz.estilo»"], []),
    ("estilo en español", cambia(_estilo_es), ["«voz.estilo» va en inglés"], []),
    ("estilo de cinco palabras o más", cambia(_estilo_largo), ["dos a cuatro palabras"], []),
    ("estilo de una palabra", cambia(_estilo_una), ["dos a cuatro palabras"], []),
    ("estilo igual al de la línea anterior", cambia(_estilo_repetido), ["igual al de la línea anterior"], []),
    ("línea de dos palabras", cambia(_linea_corta), ["cada línea dura 2 s o"], []),
    ("línea de cinco palabras", cambia(_linea_cinco), ["cada línea dura 2 s o"], []),
    ("línea de siete palabras (solo aviso)", cambia(_linea_siete), [], ["la línea debe durar 2 s"]),
    ("tramo sin voz ni silencio escrito", cambia(_sin_voz), ["sin línea de voz y sin silencio escrito"], []),
    ("cifra sin equivalencia", cambia(_cifra_sola), ["«dato.cifra» sin «dato.equivalencia»"], []),
    ("la voz dice una cifra sin equivalencia", cambia(_cifra_dicha), ["la voz dice una cifra"], []),
    ("la voz nombra una cantidad (solo aviso)", cambia(_cantidad), [], ["la voz nombra una cantidad"]),
    ("línea sin quién", cambia(_sin_quien), ["falta «voz.quien»"], []),
]


def main():
    ok = True
    for nombre, partitura, esp_err, esp_av in CASOS:
        with tempfile.TemporaryDirectory() as tmp:
            c = pathlib.Path(tmp)
            (c / "partitura_emocional.md").write_text(MD, encoding="utf8")
            (c / "partitura.json").write_text(json.dumps(partitura, ensure_ascii=False), encoding="utf8")
            errores, avisos = [], []
            revisar_partitura(c, errores, avisos)
        bien = all(any(t in e for e in errores) for t in esp_err) and all(any(t in a for a in avisos) for t in esp_av)
        if not esp_err:
            bien = bien and not errores
        ok = ok and bien
        print(("BIEN · " if bien else "MAL  · ") + nombre)
        if not bien:
            print("   errores:", errores)
            print("   avisos:", avisos)
    print(f"PRUEBA DEL VALIDADOR: {'PASA' if ok else 'NO PASA'} ({len(CASOS)} casos)")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
