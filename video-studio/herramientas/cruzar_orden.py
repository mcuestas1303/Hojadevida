#!/usr/bin/env python3
"""Cruza la orden de un video con el reparto de jugadas, con la receta y con forma.json. Dice PASA o NO PASA.

Nació del piloto TIN-EN-L-001 (2026-12-06): la receta dio un agarre a Tin contra la orden y contra
personajes/JUGADAS.md, y nadie lo vio hasta la revisión de continuidad, con el video ya renderizado.
Regla del dueño: se corrige el método de quien provoca el fallo, no solo el video.

Tres cruces:
  1. ORDEN <-> REPARTO   (lo corre el Motor antes de emitir la orden)
     cada jugada la hace quien puede hacerla; un solo remate; el lápiz nunca golpea; el rival estorba lo suficiente.
  2. ORDEN <-> RECETA    (lo corre el Generador antes de entregar y Producción al recibir)
     en cada momento de la orden pegan los mismos que en los golpes de la receta (receta.json -> accion.golpes),
     y el rival sale de cada momento con el tamaño que fija la orden («rival_al_salir», si la orden lo trae).
  3. ORDEN <-> FORMA     (lo corre Producción antes del render)
     cada puerta de forma de la orden tiene su cuenta con «puerta»: true en forma.json, con el mismo color.

Uso:
  python video-studio/herramientas/cruzar_orden.py ORDEN.cruce.json
         [--reparto comercial/reparto_de_jugadas.json] [--receta receta.json] [--forma forma.json]
Sale con 0 si PASA, 1 si NO PASA, 2 si falta un archivo o está mal escrito.
"""
import argparse
import json
import pathlib
import re
import sys

BASE = pathlib.Path(__file__).resolve().parent.parent
QUIENES = ("tin", "tan", "rival")


def cargar(ruta):
    return json.loads(pathlib.Path(ruta).read_text(encoding="utf-8"))


def cruce_reparto(orden, reparto, fallos, avisos):
    jugadas, reglas = reparto["jugadas"], reparto.get("reglas", {})
    remates, estorba = 0, set()
    for m in orden["momentos"]:
        for j in m["jugadas"]:
            donde = f"momento {m['momento']} (paradas {m['paradas']}): {j['jugada']} de {j['pega']}"
            if j["jugada"] not in jugadas:
                fallos.append(f"{donde}: la jugada no está en el reparto; se nombra por su arquetipo o se pide al Creador")
                continue
            if j["pega"] not in QUIENES:
                fallos.append(f"{donde}: «{j['pega']}» no es tin, tan ni rival")
                continue
            permiso = jugadas[j["jugada"]].get(j["pega"], "sin_regla")
            if permiso == "no":
                fallos.append(f"{donde}: el reparto dice que {j['pega']} NO hace esta jugada")
            elif permiso == "condicional" and not j.get("nota_condicion"):
                avisos.append(f"{donde}: vale solo con condición ({jugadas[j['jugada']].get('condicion', '')}); "
                              "falta «nota_condicion» en la orden")
            elif permiso == "sin_regla":
                avisos.append(f"{donde}: el reparto no dice nada; lo confirma el Creador")
            con = (j.get("con") or "").lower()
            if reglas.get("el_lapiz_nunca_golpea") and j.get("recibe") in QUIENES and re.search(r"l[aá]piz", con) \
                    and "libre" not in con:
                fallos.append(f"{donde}: golpea «con {j['con']}»; el lápiz nunca golpea")
            if j["jugada"] == "remate":
                remates += 1
            if j["pega"] == "rival":
                estorba.update(m["paradas"])
    tope = reglas.get("remates_maximo")
    if tope is not None and remates > tope:
        fallos.append(f"hay {remates} remates; el máximo es {tope}")
    n = reglas.get("rival_estorba_al_menos_una_de_cada_n_paradas")
    if n and len(estorba) * n < orden["paradas"]:
        fallos.append(f"el rival estorba en {len(estorba)} de {orden['paradas']} paradas; hace falta una de cada {n}")


def quienes_en(texto):
    t = texto.lower()
    return {q for q in QUIENES if re.search(r"\b%s\b" % q, t)}


def cruce_receta(orden, receta, fallos, avisos):
    golpes = receta.get("accion", {}).get("golpes")
    if not golpes:
        fallos.append("la receta no trae accion.golpes: no hay con qué cruzar")
        return
    sin_campo = [g for g in golpes if not g.get("pega")]
    if sin_campo:
        fallos.append(f"{len(sin_campo)} de {len(golpes)} golpes de la receta no traen el campo «pega» (quién pega): "
                      "sin él no se puede cruzar; lo que sigue se leyó del texto y va como aviso")
    for m in orden["momentos"]:
        pide = {j["pega"] for j in m["jugadas"] if j.get("recibe") in QUIENES}
        suyos = [g for g in golpes if g.get("parada") in m["paradas"]]
        da, del_texto = set(), False
        for g in suyos:
            if g.get("pega"):
                da.update(p.lower() for p in ([g["pega"]] if isinstance(g["pega"], str) else g["pega"]))
            else:
                del_texto = True
                entre = re.findall(r"\(([^)]*)\)", g.get("jugada", ""))
                da.update(quienes_en(" ".join(entre)) if entre else quienes_en(g.get("jugada", "")))
        if pide != da:
            falta = ", ".join(sorted(pide - da)) or "nadie"
            sobra = ", ".join(sorted(da - pide)) or "nadie"
            linea = (f"momento {m['momento']} (paradas {m['paradas']}): la orden pide que peguen "
                     f"{sorted(pide) or 'nadie'} y la receta pone a {sorted(da) or 'nadie'} "
                     f"(falta: {falta}; sobra: {sobra})")
            (avisos if del_texto else fallos).append(linea + (" [leído del texto]" if del_texto else ""))
    # tamaño del rival al salir de cada momento (crecido | de_su_tamano | pequeno), si la orden lo fija
    for m in orden["momentos"]:
        pide = m.get("rival_al_salir")
        suyos = [g for g in golpes if g.get("parada") in m["paradas"]]
        if not pide or not suyos:
            continue
        da = suyos[-1].get("rival_al_salir")
        donde = f"momento {m['momento']} (paradas {m['paradas']}): la orden deja al rival «{pide}»"
        if da is None:
            avisos.append(donde + " y el último golpe de la receta no trae «rival_al_salir»: sin comprobar")
        elif da != pide:
            fallos.append(donde + f" y la receta lo deja «{da}»")
    paradas = {p for m in orden["momentos"] for p in m["paradas"]}
    for g in golpes:
        if g.get("parada") not in paradas:
            fallos.append(f"receta: golpe en la parada {g.get('parada')}, que la orden no tiene")


def cruce_forma(orden, forma, fallos, avisos):
    cuentas = forma.get("cuentas", [])
    for p in orden.get("forma", {}).get("puertas", []):
        if p["que"] != "color_plano":
            avisos.append(f"puerta «{p['que']}» ({p['donde']}): no se mide en forma.json; la mide otro control")
            continue
        iguales = [c for c in cuentas if c.get("que") == "color_plano" and c.get("puerta") is True]
        if isinstance(p["fotogramas"], list):
            iguales = [c for c in iguales if c.get("fotogramas", [None])[0] == p["fotogramas"][0]]
        else:  # cierre: la última cuenta de color plano
            iguales = sorted(iguales, key=lambda c: c.get("fotogramas", [0])[0])[-1:] if len(iguales) > 1 else []
        if not iguales:
            fallos.append(f"forma.json no tiene cuenta con puerta para el tono plano de {p['donde']}")
            continue
        c = iguales[0]
        if c.get("esperado", "").upper() != p["esperado"].upper():
            fallos.append(f"tono plano de {p['donde']}: la orden dice {p['esperado']} y forma.json mide "
                          f"{c.get('esperado')}")
        if c.get("puntos") != p["puntos_fuera"]:
            fallos.append(f"tono plano de {p['donde']}: la orden pide {p['puntos_fuera']} puntos fuera y forma.json "
                          f"admite {c.get('puntos')}")


def main():
    ap = argparse.ArgumentParser(description="Cruce de la orden con reparto, receta y forma")
    ap.add_argument("orden")
    ap.add_argument("--reparto", default=str(BASE / "comercial" / "reparto_de_jugadas.json"))
    ap.add_argument("--receta")
    ap.add_argument("--forma")
    a = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    try:
        orden, reparto = cargar(a.orden), cargar(a.reparto)
        receta = cargar(a.receta) if a.receta else None
        forma = cargar(a.forma) if a.forma else None
    except (OSError, ValueError) as e:
        print(f"NO SE PUDO CRUZAR: {e}")
        return 2
    total = 0
    cruces = [("ORDEN <-> REPARTO", lambda f, w: cruce_reparto(orden, reparto, f, w))]
    if receta is not None:
        cruces.append(("ORDEN <-> RECETA", lambda f, w: cruce_receta(orden, receta, f, w)))
    if forma is not None:
        cruces.append(("ORDEN <-> FORMA", lambda f, w: cruce_forma(orden, forma, f, w)))
    for nombre, fn in cruces:
        fallos, avisos = [], []
        fn(fallos, avisos)
        print(f"{nombre}: {'PASA' if not fallos else 'NO PASA'}")
        for x in fallos:
            print("  NO PASA · " + x)
        for x in avisos:
            print("  aviso   · " + x)
        total += len(fallos)
    print(f"\n{orden.get('codigo', '')}: {'PASA' if not total else 'NO PASA (%d)' % total}")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
