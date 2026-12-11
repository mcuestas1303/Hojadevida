#!/usr/bin/env python3
"""Control automático de la hoja de producción (orden 2026-12-10, secciones 2.3, 6b y 6c).

Uso:
    python3 control_de_hoja.py <proyecto> [--inventario <archivo.json>] [--hoja-corta <archivo.md>]

Lee <proyecto>/02_prompt/datos_de_hoja.json y <proyecto>/receta.json (las líneas de voz) y comprueba lo
que se puede comprobar solo:

  1. cada tramo trae todos sus campos fijos;
  2. «cómo termina» de un tramo coincide con «cómo empieza» del siguiente;
  3. ningún objeto cambia de mano sin una acción que lo diga;
  4. todo verbo, pose y efecto nombrado existe en el inventario de Producción
     (metodo/inventario_de_produccion.json), o dice «no existe: pedir (tipo: qué)»; la pose sirve para ese personaje;
  5. cada acción trae ancla válida, duración y su ficha de seis tiempos (manual/18): apoyo antes, anticipación,
     acción (gesto, desde, hacia y manera), contacto, consecuencia en el medio y recuperación y reacción;
     el apoyo es una superficie declarada por el escenario del tramo;
  6. rótulos y sonidos van atados a un ancla; nadie escribe fotogramas a mano;
  7. quien entra al agua desde una superficie deja salpicadura; quien se posa levanta sedimento;
  8. la hoja no lleva probatorios (códigos de pedido, fuentes, porqués, créditos, avisos de proceso).

Sale con 0 si no hay errores. Lo que ningún programa comprueba (que el primer y el último fotograma de cada
tramo se puedan dibujar con lo escrito) lo revisa a mano el Generador antes de entregar.
"""
import json
import re
import sys
from pathlib import Path

ESTUDIO = Path(__file__).resolve().parent.parent
HOJA_CORTA = ESTUDIO / "metodo" / "guion_por_acciones_hoja_corta.md"
INVENTARIO = ESTUDIO / "metodo" / "inventario_de_produccion.json"
DATOS = "02_prompt/datos_de_hoja.json"

NO_EXISTE = "no existe: pedir"
TIPOS_DE_PEDIDO = ("verbo", "pose", "superficie", "partícula", "cámara")
PEDIR = re.compile(r"^no existe: pedir \((%s): .+\)$" % "|".join(TIPOS_DE_PEDIDO))
CAMPOS_TRAMO = ("n", "etapa", "aqui", "fotogramas", "escenario", "empieza", "termina", "acciones", "pausas",
                "camara", "fondo_y_luz", "instrumentos", "texto", "sonido", "musica", "no_puede_pasar")
CAMPOS_PERSONAJE = ("lado", "postura", "apoyo", "altura_pct", "mira", "mano_izq", "mano_der")
CAMPOS_ACCION = ("id", "quien", "verbo", "pose", "ancla", "dura_f", "manera", "apoyo", "anticipacion", "gesto",
                 "desde", "hacia", "contacto_ancla", "contacto_con", "contacto_en", "efecto", "consecuencia",
                 "consecuencia_sonido", "recuperacion", "reaccion")
CAMPOS_CAMARA = ("empieza", "termina", "movimiento", "velocidad")
CAMPOS_LUZ = ("oscuridad_inicio", "oscuridad_fin", "circulo_de_luz")
ANCLA = re.compile(r"^(voz:(?P<voz>\d+)(?P<fin>\.fin)?|escena(?P<efin>\.fin)?|pieza\.fin|marca:[\w-]+|"
                   r"accion:(?P<acc>[\w-]+)(?P<afin>\.fin)?)(?P<mas>[+-]\d+)?$")
PROBATORIOS = [
    (re.compile(r"\bA\d{1,2}\b"), "código de pedido del canal"),
    (re.compile(r"\b(fuente|fuentes|estadística|estadísticas|demanda)\b", re.I), "probatorio (fuente o estadística)"),
    (re.compile(r"\b(porque|por qué|ya que|para que el público)\b", re.I), "porqué de una decisión"),
    (re.compile(r"\b(crédito|créditos|presupuesto|USD)\b", re.I), "costo"),
    (re.compile(r"\b(el dueño|su sí|validado|sección \d|la orden)\b", re.I), "aviso de proceso o referencia"),
]


def norm(x):
    return re.sub(r"\s+", " ", str(x)).strip().lower()


def verbos_de_la_hoja_corta(ruta):
    """Los verbos y tomas que Producción tiene hoy: lo que va entre comillas invertidas en «## Verbos»."""
    if not ruta.is_file():
        return None
    dentro, verbos = False, set()
    for renglon in ruta.read_text(encoding="utf-8").splitlines():
        if renglon.startswith("## "):
            dentro = renglon.lower().startswith("## verbos")
            continue
        if dentro:
            verbos.update(v for v in re.findall(r"`([a-z_0-9]+)`", renglon))
    return verbos


def inventario_de_produccion(ruta):
    """Verbos, poses (con para quién) y efectos del inventario de Producción. Se lee la copia de datos (.json) que
    arma herramientas/inventario_de_produccion.py; si se pasa un .md se leen sus tablas (lectura frágil, de respaldo)."""
    if not ruta.is_file():
        return None
    if ruta.suffix == ".json":
        d = json.loads(ruta.read_text(encoding="utf-8"))
        return {"verbos": set(d["verbos"]),
                "poses": {p["id"]: {norm(x) for x in p["para"]} for p in d["poses"]},
                # un efecto del inventario puede traer varios nombres en un renglón («mancha, trazoSuelo»)
                "efectos": {m.group(1).lower() for e in d["efectos"] for trozo in e["id"].split(",")
                            for m in [re.match(r"\s*([\wáéíóúñ]+)", trozo)] if m}}
    inv, seccion = {"verbos": set(), "poses": {}, "efectos": set()}, ""
    for renglon in ruta.read_text(encoding="utf-8").splitlines():
        if renglon.startswith("## "):
            seccion = renglon[3:5]
            continue
        if not renglon.startswith("| ") or renglon.startswith("|---"):
            continue
        celdas = [c.strip() for c in renglon.strip("|").split("|")]
        if seccion == "2." and celdas[0].startswith("`"):
            inv["verbos"].add(celdas[0].strip("`"))
        elif seccion == "3." and len(celdas) > 2 and celdas[1].startswith("`"):
            inv["poses"][celdas[1].strip("`")] = {norm(x) for x in celdas[2].split(",")}
        elif seccion == "4." and celdas[0] not in ("Efecto",):
            for trozo in celdas[0].split(","):
                m = re.match(r"\s*([\wáéíóúñ]+)", trozo)
                if m:
                    inv["efectos"].add(m.group(1).lower())
    return inv


def anclas_a_fotogramas(datos, voz):
    """Calcula el fotograma estimado de cada ancla. Devuelve (función, errores de ancla)."""
    escenas = {t["n"]: t["fotogramas"] for t in datos["tramos"] if isinstance(t.get("fotogramas"), list)}
    fin_pieza = max((f[1] for f in escenas.values()), default=0)
    acciones = {}

    def resolver(ancla, n_tramo, pila=()):
        m = ANCLA.match(str(ancla).strip())
        if not m:
            raise ValueError(f"ancla «{ancla}» mal escrita (se espera voz:N, voz:N.fin, escena, escena.fin, "
                             "accion:id, marca:x, con +k o -k)")
        mas = int(m.group("mas") or 0)
        if m.group("voz"):
            n = int(m.group("voz"))
            if n not in voz:
                raise ValueError(f"ancla «{ancla}»: la línea {n} no existe en la voz")
            f0, dura = voz[n]
            return (f0 + dura if m.group("fin") else f0) + mas
        if ancla.startswith("escena"):
            a, b = escenas[n_tramo]
            return (b if m.group("efin") else a) + mas
        if ancla.startswith("pieza.fin"):
            return fin_pieza + mas
        if m.group("acc"):
            ident = m.group("acc")
            if ident not in acciones:
                raise ValueError(f"ancla «{ancla}»: no hay ninguna acción con id «{ident}»")
            if ident in pila:
                raise ValueError(f"ancla «{ancla}»: las acciones se atan en círculo")
            otra, tramo_otra = acciones[ident]
            f0 = resolver(otra["ancla"], tramo_otra, pila + (ident,))
            return (f0 + int(otra.get("dura_f") or 0) if m.group("afin") else f0) + mas
        return None  # marca:x la fija Producción

    for t in datos["tramos"]:
        for a in t.get("acciones") or []:
            if a.get("id"):
                acciones[a["id"]] = (a, t["n"])
    return resolver


def revisar(datos, receta, verbos, inv=None):
    errores, avisos, pedir = [], [], []
    voz = {v["n"]: (v["f_voz"], v["dura_f"]) for v in receta.get("voz", []) if v.get("f_voz") is not None}
    quienes = set(datos.get("pieza", {}).get("quienes", []))
    objetos = {o["nombre"]: o for o in datos.get("objetos", [])}
    escenarios = datos.get("escenarios", {})

    for campo in ("pieza", "que_cambio", "objetos", "colores", "prohibiciones", "escenarios", "tramos",
                  "dudas_resueltas"):
        if campo not in datos:
            errores.append(f"cabecera: falta «{campo}»")
    for o in datos.get("objetos", []):
        for campo in ("nombre", "dueno", "puede_tocarlo", "nunca"):
            if campo not in o:
                errores.append(f"objeto «{o.get('nombre', '?')}»: falta «{campo}»")
    for nombre, e in escenarios.items():
        if not e.get("superficies"):
            errores.append(f"escenario «{nombre}»: no nombra sus superficies (suelo, borde, línea del agua…)")
        for sup in e.get("superficies", []):
            existe = norm(sup.get("existe", ""))
            if existe == "sí":
                continue
            if PEDIR.match(existe):
                pedir.append(f"escenario «{nombre}», superficie «{sup['nombre']}»: {sup['existe']}")
            else:
                errores.append(f"escenario «{nombre}», superficie «{sup.get('nombre')}»: «existe» dice «sí» o "
                               "«no existe: pedir (superficie: qué)»")
    if errores:
        return errores, avisos, pedir

    resolver = anclas_a_fotogramas(datos, voz)
    tramos = datos["tramos"]
    ids = set()

    for i, t in enumerate(tramos):
        d = f"tramo {t.get('n', i + 1)}"
        faltan = [c for c in CAMPOS_TRAMO if c not in t]
        if faltan:
            errores.append(f"{d}: faltan campos: {', '.join(faltan)}")
            continue
        esc = escenarios.get(t["escenario"])
        if esc is None:
            errores.append(f"{d}: el escenario «{t['escenario']}» no está en la cabecera")
            continue
        superficies = {norm(s["nombre"]) for s in esc["superficies"]}
        a, b = t["fotogramas"]

        # estados
        for cual in ("empieza", "termina"):
            est = t[cual]
            for q in sorted(quienes):
                p = est.get("personajes", {}).get(q)
                if p is None:
                    errores.append(f"{d}, cómo {cual}: falta «{q}» (si no está en cuadro, postura «fuera de cuadro»)")
                    continue
                for c in CAMPOS_PERSONAJE:
                    if p.get(c) in (None, ""):
                        errores.append(f"{d}, cómo {cual}, {q}: falta «{c}»")
                if p.get("apoyo") and norm(p["apoyo"]) not in superficies:
                    errores.append(f"{d}, cómo {cual}, {q}: el apoyo «{p['apoyo']}» no es una superficie del "
                                   f"escenario «{t['escenario']}» ({', '.join(sorted(superficies))})")
                for mano in ("mano_izq", "mano_der"):
                    cosa = p.get(mano)
                    if cosa and norm(cosa) != "vacía" and cosa not in objetos:
                        errores.append(f"{d}, cómo {cual}, {q}: «{cosa}» en {mano} no está en la lista de objetos")
                    if cosa in objetos and q in objetos[cosa].get("nunca", []):
                        errores.append(f"{d}, cómo {cual}: {q} tiene «{cosa}» y nunca puede tocarlo")
            for nombre in objetos:
                if nombre not in est.get("objetos", {}):
                    errores.append(f"{d}, cómo {cual}: no dice dónde está «{nombre}»")

        # continuidad con el tramo siguiente
        if i + 1 < len(tramos) and "empieza" in tramos[i + 1]:
            sig = tramos[i + 1]["empieza"]
            for q in sorted(quienes):
                p1, p2 = t["termina"].get("personajes", {}).get(q, {}), sig.get("personajes", {}).get(q, {})
                for c in CAMPOS_PERSONAJE:
                    if norm(p1.get(c)) != norm(p2.get(c)):
                        errores.append(f"{d} → tramo {tramos[i + 1].get('n')}: {q}, «{c}» termina en "
                                       f"«{p1.get(c)}» y empieza en «{p2.get(c)}»")
            for nombre in objetos:
                o1, o2 = t["termina"].get("objetos", {}).get(nombre), sig.get("objetos", {}).get(nombre)
                if norm(o1) != norm(o2):
                    errores.append(f"{d} → tramo {tramos[i + 1].get('n')}: «{nombre}» termina «{o1}» y empieza «{o2}»")

        # acciones
        manos = {(q, m): t["empieza"].get("personajes", {}).get(q, {}).get(m)
                 for q in quienes for m in ("mano_izq", "mano_der")}
        for acc in t["acciones"]:
            da = f"{d}, acción «{acc.get('id', '?')}»"
            for c in CAMPOS_ACCION:
                if acc.get(c) in (None, ""):
                    errores.append(f"{da}: falta «{c}»")
            if acc.get("id") in ids:
                errores.append(f"{da}: id repetido en la pieza")
            ids.add(acc.get("id"))
            quien = acc.get("quien")
            if quien and quien not in quienes and quien not in objetos:
                errores.append(f"{da}: «{quien}» no es un personaje ni un objeto de la cabecera")
            verbo = acc.get("verbo", "")
            conocidos = inv["verbos"] if inv else verbos
            if PEDIR.match(norm(verbo)):
                pedir.append(f"{da}: {verbo}")
            elif norm(verbo).startswith(NO_EXISTE):
                errores.append(f"{da}: el pedido de verbo se escribe «{NO_EXISTE} (tipo: qué)», con tipo "
                               f"{', '.join(TIPOS_DE_PEDIDO)}")
            elif conocidos is None:
                avisos.append(f"{da}: no se encontró el inventario de Producción; el verbo «{verbo}» queda sin comprobar")
            elif verbo not in conocidos:
                errores.append(f"{da}: el verbo «{verbo}» no está en el inventario de Producción "
                               f"(si hace falta uno nuevo: «{NO_EXISTE} (verbo: qué)»)")
            pose = acc.get("pose", "")
            if PEDIR.match(norm(pose)):
                pedir.append(f"{da}: {pose}")
            elif inv is None:
                avisos.append(f"{da}: no se encontró el inventario de Producción; la pose «{pose}» queda sin comprobar")
            elif pose not in inv["poses"]:
                errores.append(f"{da}: la pose «{pose}» no está en el inventario de Producción "
                               f"(se nombra una del banco o «{NO_EXISTE} (pose: qué)»)")
            elif quien in quienes and norm(quien) not in inv["poses"][pose]:
                errores.append(f"{da}: la pose «{pose}» no es para {quien} (es para {', '.join(sorted(inv['poses'][pose]))})")
            efecto = norm(acc.get("efecto", ""))
            if PEDIR.match(efecto):
                pedir.append(f"{da}: {acc['efecto']}")
            elif efecto.startswith("ninguno: "):
                pass
            elif efecto and inv is not None and efecto not in inv["efectos"] \
                    and acc.get("efecto") not in inv["verbos"]:
                errores.append(f"{da}: el efecto «{acc.get('efecto')}» no está en el inventario (se nombra un efecto o un verbo que "
                               f"exista, «{NO_EXISTE} (partícula: qué)» o «ninguno: <por qué>»)")
            if "fotograma" in acc or "f0" in acc:
                errores.append(f"{da}: trae un fotograma escrito a mano; manda el ancla")
            try:
                f0 = resolver(acc.get("ancla", ""), t["n"])
                if f0 is not None and isinstance(acc.get("dura_f"), int):
                    if f0 < a or f0 + acc["dura_f"] > b:
                        avisos.append(f"{da}: f{f0}–f{f0 + acc['dura_f']} (estimado) se sale del tramo f{a}–f{b}")
            except (ValueError, KeyError) as e:
                errores.append(f"{da}: {e}")
            # leyes básicas
            apoyo = norm(acc.get("apoyo", ""))
            if apoyo and apoyo not in superficies:
                errores.append(f"{da}: el apoyo «{acc.get('apoyo')}» no es una superficie del escenario "
                               f"«{t['escenario']}» ({', '.join(sorted(superficies))}): nadie actúa desde la nada")
            medio = norm(acc.get("consecuencia", "")) + " " + efecto
            if acc.get("contacto_ancla"):
                try:
                    resolver(acc["contacto_ancla"], t["n"])
                except (ValueError, KeyError) as e:
                    errores.append(f"{da}, contacto: {e}")
            destino = norm(acc.get("hacia", ""))
            if re.search(r"bajo (la línea d)?el agua|dentro del agua|entra al agua", destino) and "agua" not in apoyo                     and "salpic" not in medio:
                errores.append(f"{da}: entra al agua desde «{acc.get('apoyo')}» y la consecuencia no dice la salpicadura")
            if verbo == "posarse" and "sediment" not in medio:
                errores.append(f"{da}: se posa en el fondo y la consecuencia no dice el sedimento que levanta")
            # objetos que cambian de mano
            ob = acc.get("objeto")
            if ob:
                nombre, de, hacia = ob.get("nombre"), ob.get("de"), ob.get("a")
                if nombre not in objetos:
                    errores.append(f"{da}: el objeto «{nombre}» no está en la cabecera")
                    continue
                for punta in (de, hacia):
                    if punta and "." in punta:
                        q, m = punta.split(".", 1)
                        if (q, "mano_" + m) not in manos:
                            errores.append(f"{da}: «{punta}» no es una mano conocida (personaje.izq o personaje.der)")
                        elif q in objetos[nombre].get("nunca", []):
                            errores.append(f"{da}: {q} nunca puede tocar «{nombre}»")
                if de and "." in de:
                    q, m = de.split(".", 1)
                    if manos.get((q, "mano_" + m)) != nombre:
                        errores.append(f"{da}: «{nombre}» sale de {de}, pero ahí hay «{manos.get((q, 'mano_' + m))}»")
                    else:
                        manos[(q, "mano_" + m)] = "vacía"
                if hacia and "." in hacia:
                    q, m = hacia.split(".", 1)
                    if (q, "mano_" + m) in manos:
                        manos[(q, "mano_" + m)] = nombre
        for (q, m), cosa in sorted(manos.items()):
            final = t["termina"].get("personajes", {}).get(q, {}).get(m)
            if norm(cosa) != norm(final):
                errores.append(f"{d}: {q}, {m}: según las acciones termina con «{cosa}» y la hoja dice «{final}»; "
                               "ningún objeto cambia de mano sin una acción que lo diga (campo «objeto»)")

        # cámara, luz, rótulos, sonido
        for c in CAMPOS_CAMARA:
            if t["camara"].get(c) in (None, ""):
                errores.append(f"{d}, cámara: falta «{c}»")
        for c in CAMPOS_LUZ:
            if t["fondo_y_luz"].get(c) in (None, ""):
                errores.append(f"{d}, fondo y luz: falta «{c}»")
        for r in t["texto"]:
            for c in ("rotulo", "donde", "ancla_entra", "ancla_sale"):
                if r.get(c) in (None, ""):
                    errores.append(f"{d}, texto en pantalla: falta «{c}»")
        for s in t["sonido"]:
            if not s.get("que") or not s.get("ancla"):
                errores.append(f"{d}, sonido: cada contacto lleva «que» y «ancla»")
        for grupo, claves in (("texto", ("ancla_entra", "ancla_sale")), ("sonido", ("ancla",)),
                              ("pausas", ("ancla_desde", "ancla_hasta"))):
            for x in t[grupo]:
                for c in claves:
                    if x.get(c):
                        try:
                            resolver(x[c], t["n"])
                        except (ValueError, KeyError) as e:
                            errores.append(f"{d}, {grupo}: {e}")
        for p in t["pausas"]:
            if not p.get("se_ve"):
                errores.append(f"{d}, pausas: cada silencio dice qué se ve mientras tanto")

    # probatorios
    def textos(o, ruta=""):
        if isinstance(o, str):
            yield ruta, o
        elif isinstance(o, dict):
            for k, v in o.items():
                if k not in ("dudas_resueltas", "que_cambio"):
                    yield from textos(v, f"{ruta}/{k}")
        elif isinstance(o, list):
            for j, v in enumerate(o):
                yield from textos(v, f"{ruta}[{j}]")
    for ruta, texto in textos(datos):
        for patron, que in PROBATORIOS:
            m = patron.search(texto)
            if m:
                errores.append(f"{ruta}: «{m.group(0)}» es {que}: no va en la hoja de producción")
    return errores, avisos, pedir


def cargar(proyecto):
    proyecto = Path(proyecto)
    datos = json.loads((proyecto / DATOS).read_text(encoding="utf-8"))
    receta = json.loads((proyecto / "receta.json").read_text(encoding="utf-8"))
    return datos, receta


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    corta = Path(argv[argv.index("--hoja-corta") + 1]) if "--hoja-corta" in argv else HOJA_CORTA
    datos, receta = cargar(argv[1])
    inventario = Path(argv[argv.index("--inventario") + 1]) if "--inventario" in argv else INVENTARIO
    errores, avisos, pedir = revisar(datos, receta, verbos_de_la_hoja_corta(corta),
                                     inventario_de_produccion(inventario))
    for e in errores:
        print("  ERROR ", e)
    for a in avisos:
        print("  AVISO ", a)
    for p in pedir:
        print("  PEDIR ", p)
    print(f"\nControl de hoja: {len(errores)} errores, {len(avisos)} avisos, {len(pedir)} por pedir.")
    print("PASA." if not errores else "NO PASA: la hoja no se entrega.")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
