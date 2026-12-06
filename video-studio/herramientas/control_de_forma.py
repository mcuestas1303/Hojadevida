#!/usr/bin/env python3
"""Control de forma: compara las cuentas que pide la orden contra lo que el motor de acción midió al renderizar (0 créditos).

Uso: python herramientas/control_de_forma.py <carpeta del render o eventos.json> <forma.json> [--estricto]

Las cuentas de la orden son OBJETIVO, no puerta (dueño, 2026-12-05: «no seas rígido en todo […] persigue esa lógica pero no
limites la acción, que eso se puede reflejar de otra forma»; motor 9i, claves de estructura y de número). Este control mide y
reporta esperado, obtenido y diferencia; no frena las firmas. Si cumplir una cuenta obliga a estirar o cortar la acción, manda
la acción: se avisa al Motor con este informe. Sale con 1 solo con `--estricto` o si una cuenta trae `"puerta": true`.

`forma.json` (lo escribe el Motor en la orden; solo cuentas y posiciones, sin su porqué):
  { "cuentas": [
      { "que": "fotogramas", "esperado": 224, "tolerancia": 8 },
      { "que": "golpes", "esperado": 2 },                       // jugadas con contacto
      { "que": "golpes", "de": "tin", "esperado": 2 },          // solo los que pega ese personaje
      { "que": "jugadas", "nombre": "jab", "esperado": 1 },
      { "que": "paradas", "esperado": 3 },                      // paradas de «despedido por escalas»
      { "que": "objetos", "esperado": 1 },                      // objetos de paso declarados (guiños)
      { "que": "planos", "esperado": 5 },
      { "que": "eventos", "nombre": "golpe", "esperado": 2 },   // marcas con ese nombre
      { "que": "entre", "de": "contacto#2", "a": "escala_via_lactea", "esperado": 110, "tolerancia": 6 }   // fotogramas entre dos marcas; #n = la enésima
      { "que": "color_plano", "fotogramas": [0, 5], "esperado": "#F3E9D2", "tolerancia": 6 }   // cuadro lleno de un solo color, sin textura; con "puntos": 0 se mira además a tamaño completo que no quede ningún resto chico
  ] }
`color_plano` lee los fotogramas grabados (hace falta la carpeta del render, no solo eventos.json): da la mayor distancia de
canal entre cualquier punto del cuadro y el color pedido (0 a 255) en ese tramo; cumple si no pasa de la tolerancia.
Marcas para «entre»: `contacto#n` (fotograma de contacto de la enésima jugada), `despegue`, `escala_<nombre de la parada>` y
cualquier otra marca de sonido que el guion deje en eventos.json (`golpe`, `golpe_grave`…).
Solo cuenta lo DECLARADO al motor (jugadas, paradas, objetos, marcas): lo que venga dentro de una foto no se cuenta. No ve
audio ni texto en pantalla hasta que sonido y subtítulos exporten sus marcas.
"""
import json, pathlib, re, sys


def marca(eventos, ref, jugadas=()):
    nombre, _, n = ref.partition('#')
    fs = [j['k'] for j in jugadas] if nombre == 'contacto' else [e['cuadro'] for e in eventos if e['nombre'] == nombre]
    i = int(n) - 1 if n else 0
    return fs[i] if 0 <= i < len(fs) else None


def color_plano(c, carpeta):
    import numpy as np
    from PIL import Image
    h = c['esperado'].lstrip('#'); obj = np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)])
    f0, f1 = c['fotogramas']; peor = None
    for f in range(f0, f1 + 1):
        ruta = carpeta / 'fotogramas' / f'f_{f:04d}.jpg'
        if not ruta.exists(): return None
        a = np.asarray(Image.open(ruta).convert('RGB').resize((192, 192))).astype(int)   # reducido: no cuenta el grano de un punto
        d = int(np.abs(a - obj).max()); peor = d if peor is None else max(peor, d)
        if 'puntos' in c:          # a tamaño completo: ningún resto chico sobre el plano (el reducido los diluye). Cuenta los puntos que se apartan más de 12
            n = int((np.abs(np.asarray(Image.open(ruta).convert('RGB')).astype(int) - obj).max(axis=2) > 12).sum())
            if n > c['puntos']: peor = max(peor, 255)
    return peor


def medir(c, e):
    med, ev, que = e.get('medidas', {}), e.get('eventos', []), c['que']
    jug = [j for j in med.get('jugadas', []) if 'k' in j]
    if que == 'fotogramas': return e.get('cuadros')
    if que == 'duracion_s': return round(e.get('cuadros', 0) / e.get('fps', 30), 2)
    if que == 'golpes': return len([j for j in jug if not c.get('de') or j.get('pega') == c['de']])
    if que == 'jugadas': return len([j for j in jug if not c.get('nombre') or j.get('jugada') == c['nombre']])
    if que == 'paradas': return sum(len(j.get('escalas', [])) for j in med.get('jugadas', []))
    if que == 'objetos': return len(med.get('control_empalme', {}).get('guinos', [])) + len(med.get('objetos', []))
    if que == 'planos': return len(med.get('planos', []))
    if que == 'eventos': return len([x for x in ev if x['nombre'] == c['nombre']])
    if que == 'entre':
        a, b = marca(ev, c['de'], jug), marca(ev, c['a'], jug)
        return None if a is None or b is None else b - a
    return None


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if len(args) < 2:
        print(__doc__); return 2
    p = pathlib.Path(args[0]); p = p / 'eventos.json' if p.is_dir() else p
    e = json.loads(p.read_text(encoding='utf-8'))
    forma = json.loads(re.sub(r'//[^\n"]*$', '', pathlib.Path(args[1]).read_text(encoding='utf-8'), flags=re.M))
    estricto, falla, fuera = '--estricto' in sys.argv, False, 0
    print('| Cuenta | Esperado | Obtenido | Diferencia | Estado |\n|---|---|---|---|---|')
    for c in forma.get('cuentas', []):
        if c['que'] == 'color_plano':
            v = color_plano(c, p.parent); d = None if v is None else max(0, v - c.get('tolerancia', 0))
            estado = 'NO SE PUDO MEDIR' if v is None else ('cumple' if d == 0 else 'DIFIERE')
            if estado != 'cumple': fuera += 1; falla |= estricto or c.get('puerta', False)
            print(f"| color_plano f{c['fotogramas'][0]}–f{c['fotogramas'][1]} | {c['esperado']} ± {c.get('tolerancia', 0)} | {'—' if v is None else 'distancia máxima ' + str(v)} | {'—' if v is None else f'{d:+d}'} | {estado} |")
            continue
        v, esp, tol = medir(c, e), c['esperado'], c.get('tolerancia', 0)
        rot = c['que'] + ''.join(f" {k}={c[k]}" for k in ('de', 'a', 'nombre') if k in c)
        if v is None:
            estado, dif = 'NO SE PUDO MEDIR', '—'; fuera += 1; falla |= estricto or c.get('puerta', False)
        else:
            d = v - esp; dif = f"{d:+g}"
            if d == 0: estado = 'cumple'
            elif abs(d) <= tol: estado = 'dentro de la tolerancia'
            else:
                estado = 'DIFIERE'; fuera += 1; falla |= estricto or c.get('puerta', False)
        print(f"| {rot} | {esp} | {'—' if v is None else v} | {dif} | {estado} |")
    print(f"\nCONTROL DE FORMA: {fuera} cuenta(s) fuera del objetivo de {len(forma.get('cuentas', []))}. " + ('NO PASA (cuenta marcada como puerta o --estricto).' if falla else 'Es informe, no puerta: si difiere, se avisa al Motor y manda la acción.'))
    return 1 if falla else 0


if __name__ == '__main__':
    sys.exit(main())
