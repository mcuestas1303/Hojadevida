#!/usr/bin/env python3
"""Puerta de presentación: ninguna pieza terminada se le presenta al dueño sin la firma de los oficios.

Regla del dueño (2026-11-26): «La idea de definir un método es que no te lo saltes, que no vuelva a pasar».
El short 4 se le presentó sin que animación, fotografía, sonido, edición ni continuidad lo hubieran visto.

Uso:  python3 video-studio/herramientas/puerta_de_presentacion.py <carpeta del proyecto> <archivo de video o pieza>

Hay dos vías. La pieza pasa (código 0) por una de las dos; si no, se dice qué falta y de quién depende.

Vía 1 · firmas por pieza. <proyecto>/07_revision/firmas.md lleva una fila por oficio:
| Oficio | Pieza (sha256, 12 primeros) | Veredicto | Informe | Fecha |
Pasa si TODOS los oficios tienen «APROBADO» sobre ESTA pieza (mismo sha256) y su informe existe.

Vía 2 · firmas por molde y por escena (aprobada por el dueño el 2026-12-05: «Sí, cambiala», a la pregunta «¿Confirmás que
cambie la puerta a firmas por molde y por escena nueva?»). Los oficios firman una vez cada parte del banco (molde, escena,
entorno, objeto) en motor_de_accion/banco/firmas.md:
| Parte (ruta desde video-studio/) | sha256 (12) | Oficio | Veredicto | Informe | Fecha |
y la pieza trae <proyecto>/07_revision/manifiesto_<nombre de la pieza>.json, escrito por la cadena, no a mano:
{"pieza_sha": "<12>", "partes": ["motor_de_accion/banco/..."], "a_medida": [], "controles": {"encuadre": "PASA", ...}}
Pasa si el manifiesto es de ESTA pieza, no trae nada «a_medida», cada parte tiene los cinco «APROBADO» sobre el sha256 que
el archivo tiene HOY (si alguien lo cambió, se firma de nuevo) con su informe, y todos los controles automáticos obligatorios
dicen PASA. Una escena nueva o un cambio al molde no pasan por aquí hasta que los cinco los firmen.
Límite, dicho al dueño: en esta vía ningún oficio mira la pieza entera; el control no ve color ni si una acción se entiende.
"""
import hashlib, json, pathlib, re, sys

OFICIOS = ['animacion', 'fotografia', 'sonido', 'edicion', 'continuidad']   # infantil añade: pedagogia, psicologia
CONTROLES = ['encuadre', 'destellos', 'sonoridad', 'texto']                  # obligatorios en la vía 2
RAIZ = pathlib.Path(__file__).resolve().parent.parent
BANCO = RAIZ / 'motor_de_accion' / 'banco'


def sha12(ruta):
    return hashlib.sha256(ruta.read_bytes()).hexdigest()[:12]


def celdas(linea):
    return [x.strip().strip('`') for x in linea.strip().strip('|').split('|')]


def via_pieza(proyecto, sha):
    firmas = proyecto / '07_revision' / 'firmas.md'
    filas = {}
    if firmas.is_file():
        for l in firmas.read_text(encoding='utf-8').splitlines():
            c = celdas(l)
            if len(c) >= 4 and c[0].lower() in OFICIOS:
                filas[c[0].lower()] = c
    faltan = []
    for o in OFICIOS:
        c = filas.get(o)
        if not c: faltan.append(f'{o}: sin fila en firmas.md'); continue
        if c[1] != sha: faltan.append(f'{o}: firmó otra pieza ({c[1]}), no esta ({sha})'); continue
        if not re.fullmatch(r'APROBADO', c[2]): faltan.append(f'{o}: veredicto «{c[2]}»'); continue
        if not (proyecto / '07_revision' / c[3]).is_file(): faltan.append(f'{o}: no existe el informe {c[3]}')
    return faltan


def via_molde(proyecto, pieza, sha):
    """Devuelve (hay_manifiesto, faltan)."""
    man = proyecto / '07_revision' / f'manifiesto_{pieza.stem}.json'
    if not man.is_file():
        return False, [f'no hay {man.name}']
    try:
        m = json.loads(man.read_text(encoding='utf-8'))
    except ValueError as e:
        return True, [f'{man.name} no se puede leer: {e}']
    faltan = []
    if m.get('pieza_sha') != sha:
        faltan.append(f'el manifiesto es de otra pieza ({m.get("pieza_sha")}), no de esta ({sha})')
    for x in m.get('a_medida') or []:
        faltan.append(f'parte hecha a medida, fuera del banco: {x} → la firman los cinco oficios (vía 1, o al banco)')
    partes = m.get('partes') or []
    if not partes:
        faltan.append('el manifiesto no nombra ninguna parte del banco')
    firmas = {}
    f = BANCO / 'firmas.md'
    if f.is_file():
        for l in f.read_text(encoding='utf-8').splitlines():
            c = celdas(l)
            if len(c) >= 5 and c[2].lower() in OFICIOS:
                firmas[(c[0], c[2].lower())] = c
    for p in partes:
        ruta = (RAIZ / p).resolve()
        if RAIZ.resolve() not in ruta.parents or not ruta.is_file():
            faltan.append(f'{p}: no existe dentro de video-studio/'); continue
        s = sha12(ruta)
        for o in OFICIOS:
            c = firmas.get((p, o))
            if not c: faltan.append(f'{p}: falta la firma de {o}'); continue
            if c[1] != s: faltan.append(f'{p}: {o} firmó otra versión ({c[1]}); el archivo hoy es {s}'); continue
            if c[3] != 'APROBADO': faltan.append(f'{p}: {o} dio «{c[3]}»'); continue
            if not (BANCO / c[4]).is_file(): faltan.append(f'{p}: no existe el informe de {o} ({c[4]})')
    controles = m.get('controles') or {}
    for k in CONTROLES:
        if controles.get(k) != 'PASA':
            faltan.append(f'control automático «{k}»: {controles.get(k, "sin dato")}')
    return True, faltan


def main():
    if len(sys.argv) < 3:
        print(__doc__); return 2
    proyecto, pieza = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    if not pieza.is_file():
        print(f'NO PASA: no existe la pieza {pieza}'); return 1
    sha = sha12(pieza)
    print(f'Pieza: {pieza.name} · sha256 {sha}')
    f1 = via_pieza(proyecto, sha)
    if not f1:
        print('PASA (vía 1): los cinco oficios aprobaron esta pieza. Queda lo que solo puede hacer una persona (ver y oír).')
        return 0
    hay, f2 = via_molde(proyecto, pieza, sha)
    if hay and not f2:
        print('PASA (vía 2): todas las partes están firmadas por los cinco oficios en el banco y los controles automáticos pasan.')
        print('Ningún oficio miró esta pieza entera; el control no ve color ni si una acción se entiende. Queda ver y oír.')
        return 0
    print('NO PASA: no se presenta al dueño.')
    print('  Vía 1 (firmas sobre la pieza). Falta:'); [print('    -', x) for x in f1]
    print('  Vía 2 (firmas por molde y escena). Falta:'); [print('    -', x) for x in f2]
    return 1


if __name__ == '__main__':
    sys.exit(main())
