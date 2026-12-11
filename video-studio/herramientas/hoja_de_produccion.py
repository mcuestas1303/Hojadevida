#!/usr/bin/env python3
"""Arma la hoja de producción: lo único que lee Producción (orden 2026-12-10, secciones 2, 6b y 6c).

Uso:
    python3 hoja_de_produccion.py <proyecto> [--tiempos <tiempos.json>] [--inventario <archivo.json>]

Entra:  <proyecto>/02_prompt/datos_de_hoja.json   (lo escribe el Generador; plantilla y ejemplo en plantillas/)
        <proyecto>/receta.json                    (las líneas de voz: n, quien, estilo, en, f_voz, dura_f)
Sale:   <proyecto>/hoja_de_produccion.md          (para leer)
        <proyecto>/receta.json, clave «hoja_de_produccion» (la misma hoja para programas; solo se agrega)

Antes de escribir pasa control_de_hoja.py; si hay un error no escribe nada.
Manda el ancla: los fotogramas los calcula este programa y van marcados «estimado» hasta que se le pasa
--tiempos con la toma medida (lineas: [{n, f0, f1}]); entonces la hoja se recalcula sola y dicen «medido».
Nadie escribe fotogramas a mano.
"""
import json
import sys
from pathlib import Path

import control_de_hoja as control


def seg(f, fps):
    return f"{f / fps:.1f}".replace(".", ",") + " s"


def frase(x):
    """Primera letra en mayúscula y punto final, para que cada renglón de la ficha se lea como una oración."""
    x = str(x).strip()
    return x[:1].upper() + x[1:] + ("" if x[-1:] in ".!?»" else ".")


def estado_md(est, quienes, objetos):
    r = []
    for q in quienes:
        p = est["personajes"][q]
        r.append(f"  - **{q.capitalize()}:** {p['lado']}; {p['postura']}, sobre {p['apoyo']}; al {p['altura_pct']} % del "
                 f"alto del cuadro; mira {p['mira']}; mano izquierda: {p['mano_izq']}; mano derecha: {p['mano_der']}.")
    for o in objetos:
        r.append(f"  - *{o}:* {est['objetos'][o]}.")
    return r


def armar(proyecto, tiempos=None, corta=None, inventario=None):
    proyecto = Path(proyecto)
    datos, receta = control.cargar(proyecto)
    estado = "estimado"
    if tiempos:
        medidos = {x["n"]: x for x in json.loads(Path(tiempos).read_text(encoding="utf-8"))["lineas"]}
        for v in receta["voz"]:
            if v["n"] in medidos:
                v["f_voz"], v["dura_f"] = medidos[v["n"]]["f0"], medidos[v["n"]]["f1"] - medidos[v["n"]]["f0"]
        estado = "medido"
    errores, avisos, pedir = control.revisar(datos, receta, control.verbos_de_la_hoja_corta(corta or control.HOJA_CORTA),
                                             control.inventario_de_produccion(inventario or control.INVENTARIO))
    if errores:
        for e in errores:
            print("  ERROR ", e)
        print(f"\nNO se escribe la hoja: {len(errores)} errores del control.")
        return 1

    voz = {v["n"]: v for v in receta["voz"]}
    resolver = control.anclas_a_fotogramas(datos, {n: (v["f_voz"], v["dura_f"]) for n, v in voz.items()})
    pieza, fps = datos["pieza"], datos["pieza"].get("fps", 30)
    quienes, objetos = pieza["quienes"], [o["nombre"] for o in datos["objetos"]]

    def f(ancla, n):
        x = resolver(ancla, n)
        return "lo fija Producción" if x is None else f"f{x}"

    L = [f"# Hoja de producción — {pieza['codigo']} · versión {pieza['version']}", "",
         f"Fotogramas: **{estado}s**. Manda el ancla (a qué línea de voz o a qué acción va atada cada cosa); el "
         "fotograma lo calcula el programa y cambia solo cuando se mide la toma. Copia para programas: "
         "`receta.json`, clave `hoja_de_produccion`. Texto que se graba: `voz_en.txt`.", "",
         "## Qué cambió", ""]
    L += [f"- {x}" for x in datos["que_cambio"]] or ["- Primera versión."]
    L += ["", "## Cabecera", "",
          f"- **Formato:** {pieza['formato']}, {fps} fotogramas por segundo.",
          f"- **Duración:** {pieza['duracion_f']} fotogramas ({seg(pieza['duracion_f'], fps)}), {estado}.",
          f"- **Quién aparece:** {', '.join(q.capitalize() for q in quienes)}. Nadie más.", "",
          "| Objeto | De quién es | Quién puede tocarlo | Quién nunca |", "|---|---|---|---|"]
    L += [f"| {o['nombre']} | {o['dueno']} | {', '.join(o['puede_tocarlo']) or '—'} | {', '.join(o['nunca']) or '—'} |"
          for o in datos["objetos"]]
    L += ["", "| Color | Código | Dónde va |", "|---|---|---|"]
    L += [f"| {c['nombre']} | `{c['codigo']}` | {c['uso']} |" for c in datos["colores"]]
    L += ["", "| Escenario | Superficies (dónde se puede estar parado, sentado o agarrado) |", "|---|---|"]
    L += [f"| {n} | {'; '.join(s['nombre'] + ': ' + s['que_es'] + ' [' + s['existe'] + ']' for s in e['superficies'])} |"
          for n, e in datos["escenarios"].items()]
    rotulos = [(t["n"], r) for t in datos["tramos"] for r in t["texto"]]
    L += ["", "| Texto en pantalla | Dónde | Entra | Sale |", "|---|---|---|---|"]
    L += [f"| {r['rotulo']} | {r['donde']} | {f(r['ancla_entra'], n)} (`{r['ancla_entra']}`) | "
          f"{f(r['ancla_sale'], n)} (`{r['ancla_sale']}`) |" for n, r in rotulos] or ["| — | — | — | — |"]
    L += ["", "**Prohibiciones de toda la pieza:**", ""] + [f"- {x}" for x in datos["prohibiciones"]]
    if pedir:
        L += ["", "**Hay que pedir antes de animar (no existe todavía):**", ""] + [f"- {x}" for x in pedir]

    salida = {"estado_de_fotogramas": estado, "que_cambio": datos["que_cambio"], "tramos": []}
    for t in datos["tramos"]:
        n, (a, b) = t["n"], t["fotogramas"]
        L += ["", f"## Tramo {n} — {t['etapa']}", "",
              f"- **Etapa del círculo:** {t['etapa']}. Aquí: {t['aqui']}",
              f"- **Fotogramas:** f{a} a f{b} ({b - a} fotogramas, {seg(b - a, fps)}), {estado}.",
              f"- **Escenario:** {t['escenario']}.", "- **Cómo empieza:**"]
        L += estado_md(t["empieza"], quienes, objetos) + ["- **Cómo termina:**"] + estado_md(t["termina"], quienes, objetos)
        L += ["", "**Acciones** (en orden; cada una con su ficha de seis tiempos):"]
        acciones = []
        for acc in t["acciones"]:
            f0 = resolver(acc["ancla"], n)
            fc = resolver(acc["contacto_ancla"], n)
            fot = "lo fija Producción" if f0 is None else f"f{f0}"
            L += ["", f"**{acc['id']} · {acc['quien'].capitalize()}** — verbo `{acc['verbo']}` · pose `{acc['pose']}` · "
                      f"atada a `{acc['ancla']}` · {fot} ({estado}) · dura {acc['dura_f']} f",
                  f"  - Manera: {frase(acc['manera'])}",
                  f"  1. Apoyo antes: {acc['apoyo']}.",
                  f"  2. Anticipación: {frase(acc['anticipacion'])}",
                  f"  3. Acción: {frase(acc['gesto'])} Desde: {acc['desde']}. Hacia: {acc['hacia']}.",
                  f"  4. Contacto: {'lo fija Producción' if fc is None else 'f' + str(fc)} (`{acc['contacto_ancla']}`), "
                  f"con {acc['contacto_con']}, en {acc['contacto_en']}.",
                  f"  5. Consecuencia en el medio: {frase(acc['consecuencia'])} Efecto: `{acc['efecto']}`. Sonido: "
                  f"{acc['consecuencia_sonido']}.",
                  f"  6. Recuperación y reacción: {frase(acc['recuperacion'])} {frase(acc['reaccion'])}"]
            acciones.append({**acc, "f0": f0, "f_contacto": fc, "f0_estado": estado})
        lineas = [v for v in voz.values() if a <= v["f_voz"] < b]
        L += ["", "**Voz:**", ""]
        L += [f"- Línea {v['n']}, {v['quien'].capitalize()} ({v['estilo']}): entra en f{v['f_voz']}, dura "
              f"{v['dura_f']} f. «{v['en']}»" for v in lineas] or ["- Sin voz en este tramo."]
        L += ["", "**Pausas:**", ""]
        L += [f"- De {f(p['ancla_desde'], n)} a {f(p['ancla_hasta'], n)} (`{p['ancla_desde']}` → `{p['ancla_hasta']}`): "
              f"{p['se_ve']}" for p in t["pausas"]] or ["- Ninguna de más de 1,5 s."]
        c, z = t["camara"], t["fondo_y_luz"]
        L += ["", f"- **Cámara:** empieza {c['empieza']}; termina {c['termina']}; {c['movimiento']}; velocidad: "
                  f"{c['velocidad']}.",
              f"- **Fondo y luz:** oscuridad al empezar {z['oscuridad_inicio']}; al terminar {z['oscuridad_fin']}; "
              f"círculo de luz: {z['circulo_de_luz']}."]
        L += [f"- **Instrumento, {i['nombre']}:** al empezar, {i['inicio']}; al terminar, {i['fin']}."
              for i in t["instrumentos"]]
        L += [f"- **Texto en pantalla:** «{r['rotulo']}», {r['donde']}, de {f(r['ancla_entra'], n)} a "
              f"{f(r['ancla_sale'], n)}." for r in t["texto"]] or ["- **Texto en pantalla:** ninguno."]
        L += ["- **Sonido:**"] + [f"  - {f(s['ancla'], n)} (`{s['ancla']}`): {s['que']}" for s in t["sonido"]]
        L += [f"  - Música: {t['musica']}", "- **Lo que no puede pasar aquí:**"]
        L += [f"  - {x}" for x in t["no_puede_pasar"]] or ["  - Nada propio de este tramo."]
        salida["tramos"].append({**t, "acciones": acciones,
                                 "texto": [{**r, "f_entra": resolver(r["ancla_entra"], n),
                                            "f_sale": resolver(r["ancla_sale"], n)} for r in t["texto"]],
                                 "sonido": [{**s, "f": resolver(s["ancla"], n)} for s in t["sonido"]]})

    L += ["", "## Dudas ya resueltas", ""]
    L += [f"- **{x['pregunta']}** {x['respuesta']}" for x in datos["dudas_resueltas"]] or ["- Ninguna todavía."]
    for campo in ("pieza", "objetos", "colores", "prohibiciones", "escenarios", "dudas_resueltas"):
        salida[campo] = datos[campo]
    salida["por_pedir"] = pedir

    (proyecto / "hoja_de_produccion.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    original = json.loads((proyecto / "receta.json").read_text(encoding="utf-8"))
    original["hoja_de_produccion"] = salida  # solo se agrega: ninguna otra clave de la receta se toca
    (proyecto / "receta.json").write_text(json.dumps(original, ensure_ascii=False, indent=1) + "\n",
                                          encoding="utf-8", newline="\n")
    for x in avisos:
        print("  AVISO ", x)
    for x in pedir:
        print("  PEDIR ", x)
    print(f"\nHoja escrita: hoja_de_produccion.md y receta.json (clave hoja_de_produccion). Fotogramas: {estado}s. "
          f"{len(avisos)} avisos, {len(pedir)} por pedir.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    arg = sys.argv
    sys.exit(armar(arg[1],
                   tiempos=arg[arg.index("--tiempos") + 1] if "--tiempos" in arg else None,
                   corta=Path(arg[arg.index("--hoja-corta") + 1]) if "--hoja-corta" in arg else None,
                   inventario=Path(arg[arg.index("--inventario") + 1]) if "--inventario" in arg else None))
