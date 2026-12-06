#!/usr/bin/env python3
"""Puntúa candidatos de tema con el método del Motor (MOTOR_DE_CONTENIDO.md, sección 7b).

Entra una tabla CSV con las puertas y los cinco criterios ya leídos por el Motor; sale la tabla puntuada en
Markdown (Short y video largo, «hoy» y «techo», veredicto y caducidad). El programa no mide nada y no inventa:
solo hace la cuenta, aplica las reglas escritas y avisa de lo que falta.

Uso:
  python video-studio/herramientas/puntuar_tema.py candidatos.csv [--hoy AAAA-MM-DD] [--salida tabla.md]
  python video-studio/herramientas/puntuar_tema.py --plantilla > candidatos.csv

Columnas del CSV (separador coma, UTF-8):
  codigo, subnicho, nicho, fecha_lectura (AAAA-MM-DD), tipo (tendencia | estable),
  P1, P2, P3  -> pasa | pendiente | por revalidar (solo P1) | no pasa
  D, M, H, P, E -> 0 a 3, o «sin dato» (vale 0 y así se escribe)
  H_techo -> 0 a 3; solo si H es «sin comprobar» (lo que alcanzaría con los hechos comprobados)
  direccion -> sube | estable | cae | (vacío = sin leer)
  cayo_a_menos_de_la_mitad -> si | no  (si: D baja un punto, regla 3 del salto de nicho)
  nota -> texto libre (dato que respalda, desempate)

Los pesos, las escalas y los cortes de 70 y 50 son hipótesis del equipo (7b); cambian aquí y en el motor a la vez.
"""
import argparse
import csv
import datetime
import io
import sys

PESOS = {
    "Short": {"D": 40, "E": 20, "M": 15, "H": 15, "P": 10},
    "Largo": {"D": 30, "E": 15, "M": 30, "H": 15, "P": 10},
}
CRITERIOS = ("D", "M", "H", "P", "E")
CADUCA_DIAS = {"tendencia": 7, "estable": 30}
COLUMNAS = ["codigo", "subnicho", "nicho", "fecha_lectura", "tipo", "P1", "P2", "P3", "D", "M", "H", "H_techo",
            "P", "E", "direccion", "cayo_a_menos_de_la_mitad", "nota"]
PUERTA_OK = {"P1": ("pasa", "por revalidar"), "P2": ("pasa",), "P3": ("pasa", "pendiente")}


def puntos(texto, campo, errores, fila):
    """Devuelve (valor, etiqueta). «sin dato» y «sin comprobar» valen 0 y conservan su palabra."""
    t = (texto or "").strip().lower()
    if t in ("sin dato", "sin comprobar"):
        return 0, t
    if t == "":
        errores.append(f"fila {fila}: {campo} vacío (se escribe «sin dato» si no lo hay)")
        return 0, "sin dato"
    try:
        n = int(t)
    except ValueError:
        errores.append(f"fila {fila}: {campo} = «{texto}» no es 0–3 ni «sin dato»")
        return 0, "sin dato"
    if not 0 <= n <= 3:
        errores.append(f"fila {fila}: {campo} = {n} fuera de 0–3")
        return 0, "sin dato"
    return n, str(n)


def cuenta(pesos, v):
    # suma de (peso x puntos / 3); la suma de pesos es 100, así que va de 0 a 100
    return round(sum(pesos[c] * v[c] for c in CRITERIOS) / 3)


def veredicto(n):
    return "se propone" if n >= 70 else ("reserva" if n >= 50 else "no se entrega")


def puntuar(filas, hoy):
    errores, salida = [], []
    for i, f in enumerate(filas, start=2):
        v, etq = {}, {}
        for c in CRITERIOS:
            v[c], etq[c] = puntos(f.get(c), c, errores, i)
        # regla de dirección: cayó a menos de la mitad de su pico -> D baja un punto
        cayo = (f.get("cayo_a_menos_de_la_mitad") or "").strip().lower() in ("si", "sí")
        if cayo and v["D"] > 0:
            v["D"] -= 1
            etq["D"] = f"{v['D']} (bajó 1: cayó a menos de la mitad)"
        # regla de H: sin comprobar vale 0 hoy y se da el techo
        techo = dict(v)
        if etq["H"] == "sin comprobar":
            ht, _ = puntos(f.get("H_techo"), "H_techo", errores, i)
            techo["H"] = ht
            etq["H"] = f"sin comprobar (techo {ht})"
        # puertas
        cerradas, avisos = [], []
        for p in ("P1", "P2", "P3"):
            estado = (f.get(p) or "").strip().lower()
            if estado not in ("pasa", "pendiente", "por revalidar", "no pasa"):
                errores.append(f"fila {i}: {p} = «{f.get(p)}» no es pasa / pendiente / por revalidar / no pasa")
                estado = "no pasa"
            if estado not in PUERTA_OK[p]:
                cerradas.append(f"{p} {estado}")
            elif estado != "pasa":
                avisos.append(f"{p} {estado}")
        # caducidad
        tipo = (f.get("tipo") or "").strip().lower()
        if tipo not in CADUCA_DIAS:
            errores.append(f"fila {i}: tipo = «{f.get('tipo')}» no es tendencia / estable")
            tipo = "tendencia"
        try:
            leida = datetime.date.fromisoformat((f.get("fecha_lectura") or "").strip())
            edad = (hoy - leida).days
            caduca = edad > CADUCA_DIAS[tipo]
            cad = f"{leida.isoformat()} · {'CADUCADA: se vuelve a medir' if caduca else 'vigente'} ({edad} d, {tipo})"
        except ValueError:
            errores.append(f"fila {i}: fecha_lectura = «{f.get('fecha_lectura')}» no es AAAA-MM-DD")
            caduca, cad = True, "sin fecha: no vale como lectura"
        r = {"f": f, "etq": etq, "cad": cad, "caduca": caduca, "cerradas": cerradas, "avisos": avisos}
        for fmt, pesos in PESOS.items():
            r[fmt] = (cuenta(pesos, v), cuenta(pesos, techo))
        salida.append(r)
    return salida, errores


def texto_veredicto(r, fmt):
    hoy_n, techo_n = r[fmt]
    if r["cerradas"]:
        return "no se entrega: " + ", ".join(r["cerradas"])
    t = veredicto(hoy_n)
    if techo_n != hoy_n and veredicto(techo_n) != t:
        t = f"{t} hoy; {veredicto(techo_n)} si se comprueban los hechos"
    if r["caduca"]:
        t += "; antes, volver a medir"
    if r["avisos"]:
        t += " (" + ", ".join(r["avisos"]) + ")"
    return t


def tabla(resultado, hoy):
    out = io.StringIO()
    out.write(f"Puntuación 7b calculada el {hoy.isoformat()} con `herramientas/puntuar_tema.py`. "
              "Pesos y cortes: hipótesis del equipo.\n\n")
    out.write("| Código | Subnicho (pregunta) | Nicho | Puertas | D | M | H | P | E | Dirección | Short hoy | Short "
              "techo | Largo hoy | Largo techo | Veredicto en Short | Veredicto en largo | Lectura | Nota |\n")
    out.write("|" + "---|" * 18 + "\n")
    orden = sorted(resultado, key=lambda r: (bool(r["cerradas"]), -r["Short"][1], -r["Largo"][1]))
    for r in orden:
        f, e = r["f"], r["etq"]
        puertas = "pasan" if not r["cerradas"] and not r["avisos"] else ", ".join(r["cerradas"] + r["avisos"])
        celdas = [f.get("codigo", ""), f.get("subnicho", ""), f.get("nicho", ""), puertas, e["D"], e["M"], e["H"],
                  e["P"], e["E"], (f.get("direccion") or "").strip() or "sin leer",
                  r["Short"][0], r["Short"][1], r["Largo"][0], r["Largo"][1],
                  texto_veredicto(r, "Short"), texto_veredicto(r, "Largo"), r["cad"], f.get("nota", "")]
        out.write("| " + " | ".join(str(c).replace("|", "/") for c in celdas) + " |\n")
    return out.getvalue()


def main():
    ap = argparse.ArgumentParser(description="Puntuación de temas del Motor (sección 7b)")
    ap.add_argument("csv", nargs="?")
    ap.add_argument("--hoy", help="fecha contra la que caduca la lectura (por defecto, hoy)")
    ap.add_argument("--salida", help="archivo .md donde escribir la tabla (por defecto, pantalla)")
    ap.add_argument("--plantilla", action="store_true", help="imprime el encabezado del CSV y un ejemplo")
    a = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    if a.plantilla:
        w = csv.writer(sys.stdout, lineterminator="\n")
        w.writerow(COLUMNAS)
        w.writerow(["EJ-01", "is example coming to pc", "ejemplo", "2026-01-01", "tendencia", "pasa", "pasa",
                    "pendiente", "2", "2", "sin comprobar", "3", "2", "1", "sube", "no", "dato que respalda"])
        return 0
    if not a.csv:
        ap.error("falta el CSV de candidatos (o --plantilla)")
    hoy = datetime.date.fromisoformat(a.hoy) if a.hoy else datetime.date.today()
    with open(a.csv, encoding="utf-8-sig", newline="") as fh:
        filas = list(csv.DictReader(fh))
    faltan = [c for c in COLUMNAS if filas and c not in filas[0]]
    if faltan or not filas:
        print("NO PASA: CSV vacío o sin las columnas: " + ", ".join(faltan), file=sys.stderr)
        return 2
    resultado, errores = puntuar(filas, hoy)
    if errores:
        print("NO PASA: la tabla no se calcula con datos mal escritos:", file=sys.stderr)
        for e in errores:
            print("  - " + e, file=sys.stderr)
        return 2
    md = tabla(resultado, hoy)
    if a.salida:
        with open(a.salida, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(md)
        print(f"Tabla escrita en {a.salida} ({len(resultado)} candidatos)")
    else:
        print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
