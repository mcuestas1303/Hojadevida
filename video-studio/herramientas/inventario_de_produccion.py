#!/usr/bin/env python3
"""Inventario de Producción: lo que el motor de acción SABE dibujar hoy y lo que NO (0 créditos, sin render).

Uso: python herramientas/inventario_de_produccion.py            escribe metodo/inventario_de_produccion.md
     python herramientas/inventario_de_produccion.py --comprobar  sale con 1 si el archivo escrito está viejo

Para qué: el Motor lo lee antes de ordenar, y el Generador con el director de animación y el de fotografía antes del
«texto final» (dueño, 2026-12-11: «que animación escriba las acciones con el inventario de producción a la vista»).
Cada acción del prompt nombra un verbo y una pose de aquí, o dice «no existe: pedir» con su tipo.

De dónde sale cada parte (no se escribe a mano):
  - verbos:   motor_de_accion/acciones.js (VERBOS: campos obligatorios y opcionales)
  - poses:    bancos/pose/*.json (solo se LEEN: el banco es del Creador de personajes)
  - efectos, cámara, entornos, paletas, sonidos: motor_de_accion/catalogo.json; se marca si algún verbo los usa
  - lo que no existe: herramientas/inventario_no_existe.json (lo mantiene Producción; cada fila con dónde se vio la falta)
Se corre al agregar un verbo, al recibir poses del Creador y al cerrar cada pieza.
"""
import json, pathlib, re, subprocess, sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
MOTOR, SALIDA = RAIZ / 'motor_de_accion', RAIZ / 'metodo' / 'inventario_de_produccion.md'


def verbos():
    js = ("import('./acciones.js').then(m=>{const o={};for(const[k,v]of Object.entries(m.VERBOS))"
          "o[k]={pide:v.pide||[],opc:v.opc||[]};console.log(JSON.stringify(o))})")
    r = subprocess.run(['node', '--no-warnings', '-e', js], cwd=MOTOR, capture_output=True, text=True, encoding='utf-8')
    if r.returncode or not r.stdout.strip():
        sys.exit('INVENTARIO: no se pudo leer VERBOS de acciones.js: ' + r.stderr[-300:])
    return json.loads(r.stdout)


def poses():
    filas = []
    for f in sorted((RAIZ / 'bancos' / 'pose').glob('*.json')):
        d = json.loads(f.read_text(encoding='utf-8'))
        if not isinstance(d, list):
            continue
        for p in d:
            if isinstance(p, dict) and p.get('id'):
                filas.append((f.stem, p['id'], ', '.join(p.get('para') or []), p.get('estado') or '', ' '.join((p.get('nota') or '').split())))
    return filas


def corta(t, n=150):
    return t if len(t) <= n else t[:n - 1].rstrip() + '…'


def arma():
    cat = json.loads((MOTOR / 'catalogo.json').read_text(encoding='utf-8'))
    codigo = (MOTOR / 'acciones.js').read_text(encoding='utf-8')
    V, P = verbos(), poses()
    falta = json.loads((RAIZ / 'herramientas' / 'inventario_no_existe.json').read_text(encoding='utf-8'))
    L = ['# Inventario de Producción: qué sabe dibujar el motor hoy', '',
         'Lo escribe `herramientas/inventario_de_produccion.py`; **no se edita a mano**. Lo leen el Motor antes de ordenar y el',
         'Generador, con animación y fotografía, antes del «texto final». Cada acción del prompt nombra un verbo y una pose de',
         'aquí, o dice «no existe: pedir» con su tipo (verbo, pose, superficie, partícula, cámara). Las leyes básicas que toda',
         'acción cumple están en `metodo/2_produccion_audiovisual.md`, sección 0e, y la física de cada acción (ficha de seis',
         'tiempos y ejemplos) en `manual/18_fisica_basica_de_las_acciones.md`.', '',
         f'Resumen: {len(V)} verbos · {len(P)} poses · {len(cat["efectos"]["lista"])} efectos del motor · '
         f'{len(cat["entornos"])} entornos · {len(falta)} cosas que NO existen todavía.', '',
         '## 1. Lo que NO existe todavía (leer primero)', '',
         'Si una acción necesita algo de esta lista, no se escribe como si existiera: se pide.', '',
         '| Qué | Tipo | A quién se pide | Dónde se vio la falta |', '|---|---|---|---|']
    for x in falta:
        L.append(f'| {x["que"]} | {x["tipo"]} | {x["a_quien"]} | {x["visto_en"]} |')
    L += ['', '## 2. Verbos del guion por acciones', '', '| Verbo | Pide | Opcional |', '|---|---|---|']
    for k, v in V.items():
        L.append(f'| `{k}` | {", ".join(v["pide"]) or "—"} | {", ".join(v["opc"]) or "—"} |')
    L += ['', '## 3. Poses del banco (del Creador de personajes)', '', '| Grupo | Pose | Para | Estado | Qué es |', '|---|---|---|---|---|']
    for g, i, para, est, nota in P:
        L.append(f'| {g} | `{i}` | {para} | {est} | {corta(nota)} |')
    L += ['', '## 4. Efectos que el motor ya tiene', '',
          '«Con verbo» = se puede pedir desde el guion por acciones. «Sin verbo» = existe en el motor pero ningún verbo lo usa:',
          'conectarlo es trabajo de Producción (más barato que hacerlo nuevo) y se le dice al Motor con su costo.', '',
          '| Efecto | Tipo | ¿Con verbo? |', '|---|---|---|']
    EF = []
    for e in cat['efectos']['lista']:
        ids = [s.strip() for s in re.split(r'[,(]+', e['id'].split(':')[0]) if re.fullmatch(r'[A-Za-z_]\w{3,}', s.strip())]
        usa = any(re.search(r'\b' + re.escape(s) + r'\s*\(', codigo) for s in ids)          # solo cuenta si un verbo lo LLAMA
        L.append(f'| {e["id"]} | {e["tipo"]} | {"sí" if usa else "sin verbo"} |'); EF.append({'id': e['id'], 'tipo': e['tipo'], 'con_verbo': usa})
    L += ['', '## 5. Entornos, paletas, cámara y sonidos', '']
    for e in cat['entornos']:
        L.append(f'- Entorno `{e["id"]}`: {", ".join(e.get("temas") or [])}. {corta(e.get("nota") or "", 200)}')
    L.append('- Paletas: ' + ', '.join(f'`{p["id"]}`' for p in cat['paletas']) + '.')
    L.append(f'- Cámara: {corta(cat["camara"]["que_es"], 260)} Verbo `camara`: {"sí" if "camara" in V else "no"}.')
    L.append('- Sonidos hechos por programa: ' + ', '.join(cat['sonidos']['lista']) + '.')
    datos = {'que_es': 'Copia en datos de metodo/inventario_de_produccion.md; la escribe herramientas/inventario_de_produccion.py. No se edita a mano.',
             'no_existe': falta, 'verbos': V,
             'poses': [{'grupo': g, 'id': i, 'para': [x for x in para.split(', ') if x], 'estado': est, 'que_es': nota} for g, i, para, est, nota in P],
             'efectos': EF, 'entornos': [e['id'] for e in cat['entornos']], 'paletas': [p['id'] for p in cat['paletas']], 'sonidos': cat['sonidos']['lista']}
    return '\n'.join(L) + '\n', json.dumps(datos, ensure_ascii=False, indent=1) + '\n'


if __name__ == '__main__':
    texto, datos = arma()
    SALIDA_J = SALIDA.with_suffix('.json')
    if '--comprobar' in sys.argv:
        viejo = SALIDA.read_text(encoding='utf-8') if SALIDA.exists() else ''
        ok = viejo == texto and SALIDA_J.exists() and SALIDA_J.read_text(encoding='utf-8') == datos
        print('INVENTARIO: al día' if ok else 'INVENTARIO: viejo; correr herramientas/inventario_de_produccion.py')
        sys.exit(0 if ok else 1)
    SALIDA.write_text(texto, encoding='utf-8', newline='\n')
    SALIDA_J.write_text(datos, encoding='utf-8', newline='\n')
    print(f'INVENTARIO: {SALIDA.relative_to(RAIZ)} · {texto.count(chr(10))} renglones')
