#!/usr/bin/env python3
"""Revisa un prompt de video antes de gastar un solo credito.

Uso:
    python3 validar_prompt.py <proyecto>/02_prompt/prompt.md

Falla (codigo 1) si el elenco no esta definido, si se usa un personaje que no
existe en personajes/, o si falta algun dato que el generador necesita.
Si el prompt pertenece a una serie, aplica ademas las reglas de series/<serie>/serie.md.
"""
import re
import sys
from pathlib import Path

ESTUDIO = Path(__file__).resolve().parent.parent
PERSONAJES = ESTUDIO / "personajes"
IMAGENES = {".png", ".jpg", ".jpeg", ".webp"}
METODOS_PAGADOS = ("imagen", "texto")
MAX_TOMA_S = 10
TIPOS = ("intro", "capitulo", "short", "otro")
# Formatos de salida (video-studio/formatos.md)
ASPECTO = {"capitulo": "16:9", "intro": "16:9", "short": "9:16"}
SHORT_MAX_S, SHORT_REDES_S = 180, 60


def seccion(texto, numero):
    m = re.search(rf"^## {numero}\..*?$(.*?)(?=^## \d+\.|\Z)", texto, re.M | re.S)
    return m.group(1) if m else None


def campo(bloque, etiqueta):
    m = re.search(rf"\*\*{etiqueta}:\*\*[ \t]*(.*)", bloque)
    return re.sub(r"<!--.*?-->", "", m.group(1)).strip() if m else None


def ids(texto):
    return re.findall(r"@([a-z0-9_]+)", texto or "")


def numero(texto):
    m = re.search(r"\d+(?:[.,]\d+)?", texto or "")
    return float(m.group().replace(",", ".")) if m else None


def bloque_identidad(pid):
    ficha = PERSONAJES / pid / "ficha.md"
    if not ficha.is_file():
        return None
    m = re.search(r"## Bloque de identidad.*?```text\n(.*?)```", ficha.read_text(), re.S)
    return " ".join(m.group(1).split()) if m else ""


def lista(texto):
    return [x.strip().lower() for x in (texto or "").split(",") if x.strip()]


def reglas_de_serie(ruta, ficha, elenco, tomas, total_s, errores):
    """Reglas propias de una serie (publico, elenco, ritmo, revision)."""
    nombre = (campo(ficha, "Serie") or "").strip().strip('"').lower()
    if nombre in ("", "ninguna"):
        return None
    biblia = ESTUDIO / "series" / nombre / "serie.md"
    if not biblia.is_file():
        errores.append(f"La serie '{nombre}' no existe (falta series/{nombre}/serie.md).")
        return nombre
    reglas = biblia.read_text()

    permitidos = ids(campo(reglas, "Elenco permitido"))
    for pid in elenco:
        if permitidos and pid not in permitidos:
            errores.append(f"@{pid} no puede salir en la serie '{nombre}' "
                           f"(elenco permitido: {', '.join('@' + x for x in permitidos)}).")

    objetivo = campo(ficha, "Objetivo de aprendizaje") or ""
    if not objetivo or objetivo.lower().startswith("no aplica"):
        errores.append("Falta el objetivo de aprendizaje en la ficha técnica.")

    maximo = numero(campo(reglas, "Duración máxima del episodio"))
    if maximo and total_s > maximo:
        errores.append(f"El episodio dura {total_s:g} s y la serie admite {maximo:g} s como máximo.")
    minimo = numero(campo(reglas, "Duración mínima de toma"))
    camaras = lista(campo(reglas, "Cámaras permitidas"))
    vetados = lista(campo(reglas, "Términos prohibidos en prompts"))
    for titulo, t in tomas:
        dur = numero(campo(t, "Duración"))
        if minimo and dur is not None and dur < minimo:
            errores.append(f"{titulo}: dura {dur:g} s; en esta serie ninguna toma baja de {minimo:g} s.")
        cam = (campo(t, "Cámara") or "").lower()
        if camaras and not any(cam.startswith(c) for c in camaras):
            errores.append(f"{titulo}: cámara '{cam or 'sin indicar'}' no permitida "
                           f"(usa: {', '.join(camaras)}).")
        prompts = " ".join(re.findall(r"```text\n(.*?)```", t, re.S)).lower()
        for palabra in vetados:
            if re.search(rf"\b{re.escape(palabra)}\b", prompts):
                errores.append(f"{titulo}: el prompt contiene '{palabra}', prohibido en esta serie.")

    if (campo(reglas, "Requiere revisión aprobada") or "").lower().startswith("s"):
        revision = ruta.parent / "revision.md"
        veredicto = campo(revision.read_text(), "Veredicto") if revision.is_file() else None
        if (veredicto or "").upper() != "APROBADO":
            errores.append("El guion no tiene la revisión aprobada "
                           f"({revision.name}: veredicto '{veredicto or 'no existe'}').")
    idiomas = [x.strip() for x in (campo(reglas, "Idiomas") or "").split(",") if x.strip()]
    if len(idiomas) > 1:
        voz = ruta.parent / "voz_idiomas.md"
        if not voz.is_file():
            errores.append(f"Falta voz_idiomas.md con la voz en: {', '.join(idiomas)}.")
        else:
            tabla = re.sub(r"<!--.*?-->", "", voz.read_text(), flags=re.S)
            cabecera = next((l for l in tabla.splitlines() if l.startswith("| Plano")), "")
            for idioma in idiomas:
                if f"| {idioma} " not in cabecera + " ":
                    errores.append(f"voz_idiomas.md no tiene la columna del idioma '{idioma}'.")
            if re.search(r"\[[^\]\n]*\]", tabla) or re.search(r"\|[ \t]*\|", tabla):
                errores.append("voz_idiomas.md tiene celdas vacías o sin llenar.")

    if (campo(reglas, "Requiere ficha técnica") or "").lower().startswith("s"):
        ficha_tecnica = ruta.parent / "ficha_tecnica.md"
        if not ficha_tecnica.is_file():
            errores.append("Falta la ficha técnica con la rúbrica (ficha_tecnica.md).")
        else:
            from puntuar_ficha import revisar
            fallos, _ = revisar(re.sub(r"<!--.*?-->", "", ficha_tecnica.read_text(), flags=re.S))
            errores.extend(f"Ficha técnica: {f}" for f in fallos)
    return nombre


# Línea de voz de 2 s o más, estimada por palabras (hipótesis de arranque; medida de Producción, 2026-12-07).
PALABRAS_POR_S, PALABRAS_LINEA_MIN, PALABRAS_LINEA_ERROR = 4.45, 9, 5
# Excepciones con nombre a la regla de los 2 s por línea (Motor, 2026-12-20). La regla general no cambia: aquí solo
# entran líneas de un guion aprobado, una por una, con su motivo. Clave: (código del video, número de línea).
EXCEPCIONES_LINEA_CORTA = {
    ("TIN-EN-L-003", 11): "es un llamado que nadie contesta",
    ("TIN-EN-L-003", 21): "es el cierre",
}


def revisar_partitura(carpeta, errores, avisos):
    """Exige 02_prompt/partitura_emocional.md y partitura.json llenos (plantillas/partitura_emocional.md).

    Decisión del dueño (2026-12-07): la partitura emocional reemplaza al perfil emocional. Un paquete anterior a esa
    fecha que solo trae perfil_emocional.md no se bloquea: se avisa y se revisa su perfil como antes.
    Desde el 2026-12-08 (voz aprobada por el dueño; orden del piloto v2) cada línea de voz lleva «voz.estilo» en
    inglés (dos a cuatro palabras, distinto del de la línea anterior), pide unas nueve palabras (error con cinco o menos, aviso con seis a ocho), y un
    tramo con cifra lleva su equivalencia. Casos de prueba: herramientas/probar_validar_prompt.py.
    Aquí se mira que esté llena y que el .md y el .json digan lo mismo; las reglas de la curva las revisa
    partitura_medida.py y las firma cada oficio.
    """
    import json
    md, js, perfil = carpeta / "partitura_emocional.md", carpeta / "partitura.json", carpeta / "perfil_emocional.md"
    corchetes = r"\[[^\]\n]*\]"
    if not md.exists() and not js.exists():
        if perfil.exists():
            avisos.append("Paquete anterior al 2026-12-07: trae perfil_emocional.md y no partitura. Desde esa fecha se "
                          "exige 02_prompt/partitura_emocional.md y partitura.json (plantillas/partitura_emocional.md).")
            cuerpo = re.sub(r"<!--.*?-->", "", perfil.read_text(encoding="utf8"), flags=re.S)
            if re.search(corchetes, cuerpo):
                errores.append("Falta la partitura emocional (02_prompt/partitura_emocional.md y partitura.json; plantilla: "
                               "plantillas/partitura_emocional.md). El perfil_emocional.md sin llenar ya no se usa: "
                               "la partitura lo reemplaza.")
        else:
            errores.append("Falta la partitura emocional: 02_prompt/partitura_emocional.md y 02_prompt/partitura.json "
                           "(plantilla: plantillas/partitura_emocional.md). Reemplaza al perfil emocional.")
        return
    for falta in (x for x in (md, js) if not x.exists()):
        errores.append(f"Falta 02_prompt/{falta.name}: la partitura va en .md y en su copia .json.")

    def vacio(v):
        return v is None or (isinstance(v, str) and v.strip() in ("", "…", "..."))

    def tabla_de(cuerpo, numero):
        m = re.search(r"^## %d\.[^\n]*\n(.*?)(?=^## |\Z)" % numero, cuerpo, flags=re.S | re.M)
        lineas = [l for l in (m.group(1) if m else "").splitlines() if l.strip().startswith("|")]
        return [[c.strip() for c in l.strip().strip("|").split("|")] for l in lineas[2:]]

    filas = None
    if md.exists():
        cuerpo = re.sub(r"<!--.*?-->", "", md.read_text(encoding="utf8"), flags=re.S)
        datos = [c for c in tabla_de(cuerpo, 2) if c and c[0] not in ("…", "...")]
        filas = len(datos)
        if filas < 2:
            errores.append("partitura_emocional.md: la sección 2 necesita al menos dos tramos llenos.")
        for c in datos:
            huecos = sum(1 for x in c if vacio(x))
            if huecos:
                errores.append(f"partitura_emocional.md: el tramo {c[0] or '?'} tiene {huecos} columnas sin llenar.")
        for c in tabla_de(cuerpo, 0):
            if len(c) >= 2 and (vacio(c[1]) or c[1].startswith("(")):
                errores.append(f"partitura_emocional.md: falta «{c[0]}» en los datos del video (sección 0).")
        if re.search(corchetes, re.sub(r"\[[ xX]\]", "", cuerpo)):
            errores.append("partitura_emocional.md tiene campos sin llenar (corchetes).")
    if js.exists():
        try:
            p = json.loads(js.read_text(encoding="utf8"))
        except ValueError as e:
            errores.append(f"partitura.json no se puede leer: {e}")
            return
        if vacio(p.get("codigo")) or str(p.get("codigo")).endswith("-000"):
            errores.append("partitura.json: falta el código del video.")
        if vacio(p.get("pregunta_abierta")):
            errores.append("partitura.json: falta la pregunta abierta.")
        if not isinstance(p.get("topes"), dict) or all(v is None for v in p["topes"].values()):
            avisos.append("partitura.json: ningún tope lleno; partitura_medida.py solo informará, sin PASA ni NO PASA.")
        tramos = p.get("tramos") or []
        if len(tramos) < 2:
            errores.append("partitura.json: hacen falta al menos dos tramos.")
        fin, estilo_anterior = None, None
        for i, tr in enumerate(tramos, 1):
            n = tr.get("n", i)
            fo = tr.get("fotogramas")
            if not (isinstance(fo, list) and len(fo) == 2 and all(isinstance(x, (int, float)) for x in fo)
                    and fo[0] < fo[1]):
                errores.append(f"partitura.json, tramo {n}: «fotogramas» debe ser [inicio, fin] con inicio < fin.")
            else:
                if fin is not None and fo[0] != fin:
                    avisos.append(f"partitura.json, tramo {n}: empieza en {fo[0]} y el anterior termina en {fin}.")
                fin = fo[1]
            for k in ("comunica", "paso", "ritmo"):
                if vacio(tr.get(k)):
                    errores.append(f"partitura.json, tramo {n}: falta «{k}».")
            if not re.fullmatch(r"E\d+", str(tr.get("emocion", ""))) or tr.get("emocion") == "E00":
                errores.append(f"partitura.json, tramo {n}: «emocion» lleva el identificador del manual 15 (E..).")
            if tr.get("intensidad") not in (1, 2, 3, 4, 5):
                errores.append(f"partitura.json, tramo {n}: «intensidad» va de 1 a 5.")
            med = tr.get("medida")
            if not isinstance(med, dict) or vacio(med.get("produccion")) or vacio(med.get("publico")):
                errores.append(f"partitura.json, tramo {n}: falta la medida de producción o la de público.")
            # Voz (dueño, 2026-12-08): guion entero en un pedido, un estilo por línea en inglés de 2 a 4 palabras.
            voz = tr.get("voz")
            lineas = voz if isinstance(voz, list) else ([voz] if isinstance(voz, dict) else [])
            sil = (tr.get("sonido") or {}).get("silencio_s") if isinstance(tr.get("sonido"), dict) else None
            if not lineas and not (isinstance(sil, (int, float)) and sil > 0):
                errores.append(f"partitura.json, tramo {n}: sin línea de voz y sin silencio escrito (sonido.silencio_s).")
            texto_tramo = ""
            for j, ln in enumerate(lineas, 1):
                donde = f"partitura.json, tramo {n}, línea {j}"
                if not isinstance(ln, dict):
                    errores.append(f"{donde}: «voz» lleva quien, texto y estilo.")
                    continue
                for k in ("quien", "texto"):
                    if vacio(ln.get(k)):
                        errores.append(f"{donde}: falta «voz.{k}».")
                est = ln.get("estilo")
                if vacio(est):
                    errores.append(f"{donde}: falta «voz.estilo» (inglés, dos a cuatro palabras; lo lee el servicio de voz).")
                else:
                    est = str(est).strip()
                    palabras_est = re.findall(r"[A-Za-z][A-Za-z'-]*", est)
                    if not re.fullmatch(r"[A-Za-z ,'-]+", est) or not 2 <= len(palabras_est) <= 4:
                        errores.append(f"{donde}: «voz.estilo» va en inglés y con dos a cuatro palabras; dice «{est}».")
                    clave = " ".join(w.lower() for w in palabras_est)
                    if clave and clave == estilo_anterior:
                        errores.append(f"{donde}: «voz.estilo» igual al de la línea anterior; entre una línea y la "
                                       "siguiente cambia al menos una cosa (regla 9 de la partitura).")
                    estilo_anterior = clave
                txt = "" if vacio(ln.get("texto")) else str(ln["texto"])
                texto_tramo += " " + txt
                np_ = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’.,-]*", txt))
                # Medida de Producción (una toma de prueba, 2026-12-07): 7 palabras = 1,54 s y 9 = 2,02 s; dentro de la
                # línea la voz va a unas 4,5 palabras por segundo. Hipótesis de arranque: se corrige con la toma real.
                motivo = EXCEPCIONES_LINEA_CORTA.get((str(p.get("codigo")), ln.get("linea")))
                if txt and np_ < PALABRAS_LINEA_MIN and motivo:
                    avisos.append(f"{donde}: {np_} palabras; línea corta aceptada por excepción con nombre "
                                  f"({p.get('codigo')}, línea {ln.get('linea')}: {motivo}).")
                elif txt and np_ <= PALABRAS_LINEA_ERROR:
                    errores.append(f"{donde}: {np_} palabras (≈ {np_ / PALABRAS_POR_S:.1f} s estimados); cada línea dura 2 s o "
                                   f"más (unas {PALABRAS_LINEA_MIN} palabras): se une a la vecina o se reescribe.")
                elif txt and np_ < PALABRAS_LINEA_MIN:
                    avisos.append(f"{donde}: {np_} palabras (≈ {np_ / PALABRAS_POR_S:.1f} s estimados); la línea debe durar 2 s o "
                                  f"más en la toma: unas {PALABRAS_LINEA_MIN} palabras (lo mide Producción con tiempos_de_toma.py).")
            # Dato palpable (orden del 2026-12-08): ninguna cifra sola.
            dato = tr.get("dato") if isinstance(tr.get("dato"), dict) else {}
            sin_equiv = vacio(dato.get("equivalencia"))
            if not vacio(dato.get("cifra")) and sin_equiv:
                errores.append(f"partitura.json, tramo {n}: «dato.cifra» sin «dato.equivalencia»; ninguna cifra va sola.")
            if sin_equiv and re.search(r"\d", texto_tramo):
                errores.append(f"partitura.json, tramo {n}: la voz dice una cifra y el tramo no tiene «dato.equivalencia»; "
                               "la voz dice la equivalencia y la cifra exacta va en tarjeta.")
            elif sin_equiv and re.search(r"\b(hundred|thousand|million|billion|trillion)s?\b", texto_tramo, re.I):
                avisos.append(f"partitura.json, tramo {n}: la voz nombra una cantidad y el tramo no tiene «dato.equivalencia».")
        if filas is not None and tramos and filas != len(tramos):
            errores.append(f"La partitura tiene {filas} tramos en el .md y {len(tramos)} en el .json: deben ser los mismos.")


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    ruta = Path(sys.argv[1])
    if not ruta.is_file():
        sys.exit(f"No existe: {ruta}")
    crudo = ruta.read_text()
    texto = re.sub(r"<!--.*?-->", "", crudo, flags=re.S)
    errores, avisos = [], []

    # Partitura emocional (dueño, 2026-12-07): reemplaza al perfil emocional del 2026-11-23.
    revisar_partitura(ruta.parent, errores, avisos)
    if re.search(r"\[[^\]\n]*\]", re.sub(r"\[[ xX]\]", "", texto)):
        pendientes = sorted(set(re.findall(r"\[[^\]\n]*\]", texto)))[:5]
        errores.append("Quedan campos de plantilla sin llenar: " + ", ".join(pendientes))

    for n, nombre in [(1, "Ficha técnica"), (2, "Elenco"), (4, "Estilo global"), (6, "Tomas")]:
        if seccion(texto, n) is None:
            errores.append(f"Falta la sección {n} ({nombre}).")

    tipo = (campo(seccion(texto, 1) or "", "Tipo") or "").lower().replace("í", "i")
    if tipo not in TIPOS:
        errores.append(f"Tipo '{tipo or 'sin indicar'}' no válido (usa: intro, capítulo, short u otro).")
    elif tipo in ("capitulo", "short") and numero(campo(seccion(texto, 1) or "", "Número")) is None:
        errores.append(f"Falta el número del {tipo}.")

    aspecto = (campo(seccion(texto, 1) or "", "Aspecto") or "").split(" ")[0]
    if tipo in ASPECTO and aspecto != ASPECTO[tipo]:
        errores.append(f"Un {tipo} va en {ASPECTO[tipo]} (formatos.md); el prompt dice '{aspecto or 'nada'}'.")

    # --- Elenco -----------------------------------------------------------
    elenco_txt = seccion(texto, 2) or ""
    sin_personajes = bool(re.search(r"Elenco:\s*ninguno", elenco_txt, re.I))
    elenco = list(dict.fromkeys(ids(elenco_txt)))
    if not elenco and not sin_personajes:
        errores.append("El elenco no está definido: lista los personajes como @id "
                       "o escribe 'Elenco: ninguno'.")
    if elenco and sin_personajes:
        errores.append("El elenco dice 'ninguno' pero también lista personajes.")

    identidad = {}
    for pid in elenco:
        carpeta = PERSONAJES / pid
        bloque = bloque_identidad(pid)
        if bloque is None:
            errores.append(f"@{pid} no existe en personajes/ (falta {carpeta.relative_to(ESTUDIO)}/ficha.md).")
            continue
        if not bloque or bloque == "PENDIENTE":
            errores.append(f"@{pid}: su ficha no tiene el bloque de identidad escrito.")
        else:
            identidad[pid] = bloque
        if "## Definición para generar" not in (carpeta / "ficha.md").read_text():
            errores.append(f"@{pid}: su ficha no tiene la sección «Definición para generar» "
                           "(proporciones, lista de comprobación, fallos conocidos).")
        refs = carpeta / "referencias"
        if not any(f.suffix.lower() in IMAGENES for f in refs.glob("*")) if refs.is_dir() else True:
            errores.append(f"@{pid}: no hay ninguna imagen en personajes/{pid}/referencias/.")

    # --- Tomas ------------------------------------------------------------
    tomas = re.split(r"^### ", seccion(texto, 6) or "", flags=re.M)[1:]
    if not tomas:
        errores.append("No hay ninguna toma (### Toma N — nombre).")
    usados, total_s, pagados_s, por_titulo = set(), 0.0, 0.0, []
    for t in tomas:
        titulo = t.splitlines()[0].strip()
        por_titulo.append((titulo, t))
        dur = numero(campo(t, "Duración"))
        metodo = (campo(t, "Método") or "").lower()
        quien = campo(t, "Personajes")
        if dur is None:
            errores.append(f"{titulo}: falta la duración.")
        else:
            total_s += dur
            if metodo.startswith(METODOS_PAGADOS):
                pagados_s += dur
                if dur > MAX_TOMA_S:
                    avisos.append(f"{titulo}: {dur:g} s en una sola generación; pártela en tomas de 5 s o menos.")
        if not metodo:
            errores.append(f"{titulo}: falta el método.")
        if quien is None or quien == "":
            errores.append(f"{titulo}: falta la línea de Personajes (usa @id o 'ninguno').")
            continue
        en_toma = ids(quien)
        if not en_toma and "ninguno" not in quien.lower():
            errores.append(f"{titulo}: Personajes debe llevar @id o 'ninguno' (dice: {quien}).")
        for pid in en_toma:
            usados.add(pid)
            if pid not in elenco:
                errores.append(f"{titulo}: usa @{pid}, que no está en el elenco.")
            elif pid in identidad and metodo.startswith(METODOS_PAGADOS) and identidad[pid] not in " ".join(t.split()):
                avisos.append(f"{titulo}: el bloque de identidad de @{pid} no está pegado tal cual en el prompt.")
        for pid in set(ids(t)) - set(en_toma):
            errores.append(f"{titulo}: menciona @{pid} pero no está en su línea de Personajes.")
        if en_toma and metodo.startswith("texto"):
            avisos.append(f"{titulo}: lleva personajes con texto→video; usa imagen→video para que no cambien de cara.")
        if metodo.startswith(METODOS_PAGADOS) and "Prompt de video:" not in t:
            errores.append(f"{titulo}: falta el 'Prompt de video'.")
        if metodo.startswith("imagen") and "Prompt de keyframe:" not in t:
            errores.append(f"{titulo}: falta el 'Prompt de keyframe'.")
    for pid in elenco:
        if pid not in usados:
            errores.append(f"@{pid} está en el elenco pero no aparece en ninguna toma.")

    # --- Duracion y presupuesto --------------------------------------------
    ficha = seccion(texto, 1) or ""
    declarada = numero(campo(ficha, "Duración total"))
    if declarada is not None and tomas and abs(declarada - total_s) > 0.5:
        avisos.append(f"Las tomas suman {total_s:g} s y la ficha dice {declarada:g} s.")
    if tipo == "short" and total_s > SHORT_MAX_S:
        errores.append(f"Un short no puede pasar de {SHORT_MAX_S} s; este dura {total_s:g} s.")
    elif tipo == "short" and total_s > SHORT_REDES_S:
        avisos.append(f"El short dura {total_s:g} s: con más de {SHORT_REDES_S} s no se reutiliza igual en todas las redes.")
    serie = reglas_de_serie(ruta, ficha, elenco, por_titulo, total_s, errores)
    intentos = numero(campo(ficha, "Intentos estimados por toma")) or 1
    precio = numero(campo(ficha, "Precio por segundo"))

    print(f"Prompt: {ruta}")
    if serie:
        print(f"Serie: {serie}")
    print("Elenco: " + (", ".join("@" + p for p in elenco) if elenco else "ninguno"))
    print(f"Tomas: {len(tomas)} | {total_s:g} s en pantalla | {pagados_s:g} s generados (el resto es edición)")
    aprox = pagados_s * intentos
    linea = f"Presupuesto: ~{aprox:g} s de generación con {intentos:g} intentos por toma"
    if precio:
        linea += f" = ~{aprox * precio:.2f} en la moneda de tu plan"
    print(linea)
    for a in avisos:
        print(f"  AVISO  {a}")
    for e in errores:
        print(f"  ERROR  {e}")
    if errores:
        print(f"\nNO generes todavía: {len(errores)} error(es).")
        sys.exit(1)
    print("\nListo para generar.")


if __name__ == "__main__":
    main()
