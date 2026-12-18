#!/usr/bin/env python3
"""Une las medidas de varios tramos del motor de acción en una sola carpeta, con los fotogramas de la pieza entera (0 créditos).

Para qué: la partitura y los pedidos del canal (A4 a A8) se escriben con los tiempos de la pieza completa. Medidos tramo
por tramo dan falsos NO PASA («0 cambios de imagen» en tramos que no son de ese render). Con esta carpeta unida,
`control_previo.py`, `partitura_medida.py` y `control_de_pedidos.py` miden la pieza como se va a ver.

Uso: python herramientas/unir_medidas.py <salida> <carpeta>:<desfase>[:<desde>[:<hasta>]] …
  carpeta  render del tramo (con eventos.json y pistas.json; sirve la medida en seco)
  desfase  fotograma de la pieza donde cae el fotograma 0 del tramo
  desde, hasta  fotogramas del tramo que entran (por omisión, todos): el recorte de la cabeza y la cola en la unión

Cada fotograma se corre por su desfase y se descarta lo que queda fuera de [desde, hasta]. Se corren los campos de fotograma
conocidos (f, f0, f1, k, L, enciende, apaga) y las listas de fotogramas (visto, fuera…). Si el render tiene fotogramas
(`fotogramas/f_NNNN.jpg`), se enlazan con su número de la pieza, para los controles de imagen.
"""
import json, pathlib, shutil, sys

CAMPOS = {'f', 'f0', 'f1', 'k', 'L', 'enciende', 'apaga', 'cuadro'}
LISTAS = {'visto', '_v'}          # listas de fotogramas
PARES = {'relevos'}          # listas de [f0, f1]
GRANDE = 10 ** 8          # «hasta el final» (relevo de 0 a 1e9): no se corre


def corre(x, d, a, b):
    """x con sus fotogramas corridos d; None si cae entero fuera de [a, b] (en fotogramas del tramo)."""
    if isinstance(x, dict):
        fs = [x[k] for k in ('f', 'k') if isinstance(x.get(k), (int, float))]
        if fs and not all(a <= v <= b for v in fs): return None
        if isinstance(x.get('f0'), (int, float)) and isinstance(x.get('f1'), (int, float)) and (x['f1'] < a or x['f0'] > b): return None
        y = {}
        for k, v in x.items():
            if k in CAMPOS and isinstance(v, (int, float)) and not isinstance(v, bool):
                if abs(v) < GRANDE: v = (min(max(v, a), b) if k in ('f0', 'f1') else v) + d
                y[k] = v
            elif k == 'efectos' and isinstance(v, dict):          # rastro de efectos del motor: {tipo: [fotogramas]} (control de pedidos)
                y[k] = {t: [e + d for e in fs if a <= e <= b] for t, fs in v.items()}
            else: y[k] = corre_lista(v, d, a, b, k) if isinstance(v, list) else corre(v, d, a, b) if isinstance(v, dict) else v
        return y
    return x


def corre_lista(v, d, a, b, clave=None):
    if clave not in LISTAS | PARES: return [r for r in (corre(e, d, a, b) if isinstance(e, dict) else e for e in v) if r is not None] if any(isinstance(e, dict) for e in v) else v          # puntos [x, y] y demás: sin tocar
    if v and all(isinstance(e, int) and not isinstance(e, bool) for e in v):          # lista de fotogramas (visto, fuera)
        return [e + d for e in v if a <= e <= b]
    if v and all(isinstance(e, list) and len(e) == 2 and all(isinstance(z, (int, float)) for z in e) for e in v):          # pares [f0, f1] (relevos)
        return [[max(e[0], a) + d if e[0] < GRANDE else e[0], (min(e[1], b) + d) if e[1] < GRANDE else e[1]] for e in v if e[1] >= a and e[0] <= b]
    out = []
    for e in v:
        r = corre(e, d, a, b) if isinstance(e, dict) else e
        if r is not None: out.append(r)
    return out


def junta(acum, nuevo):
    for k, v in nuevo.items():
        if k not in acum: acum[k] = v
        elif isinstance(v, list) and isinstance(acum[k], list): acum[k] = acum[k] + v
        elif isinstance(v, dict) and isinstance(acum[k], dict): junta(acum[k], v)
        else: acum[k] = v          # escalares y objetos sueltos: queda el último tramo


def main():
    if len(sys.argv) < 3: sys.exit(__doc__)
    sal = pathlib.Path(sys.argv[1]); sal.mkdir(parents=True, exist_ok=True); (sal / 'fotogramas').mkdir(exist_ok=True)
    ev_tot, pistas, vel, fin, con_img = {'medidas': {}}, [], {}, 0, True
    for arg in sys.argv[2:]:
        partes = arg.split(':'); n_num = 0
        while n_num < 3 and partes[-1 - n_num].lstrip('-').isdigit(): n_num += 1          # la carpeta puede traer «C:» en la ruta
        nums = [int(x) for x in partes[len(partes) - n_num:]]; carpeta = pathlib.Path(':'.join(partes[:len(partes) - n_num]))
        ev = json.load(open(carpeta / 'eventos.json', encoding='utf-8')); n = ev['cuadros']
        d = nums[0]; a = nums[1] if len(nums) > 1 else 0; b = nums[2] if len(nums) > 2 else n - 1
        junta(ev_tot['medidas'], corre(ev.get('medidas', {}), d, a, b))
        junta(ev_tot, {'eventos': [r for r in (corre(e, d, a, b) for e in ev.get('eventos', [])) if r is not None]})
        for i, x in enumerate(ev.get('velocidades', [])):
            if a <= i <= b: vel[i + d] = x
        pistas += [corre(x, d, a, b) for x in json.load(open(carpeta / 'pistas.json', encoding='utf-8')) if a <= x['f'] <= b]
        fotos = carpeta / 'fotogramas'
        for i in range(a, b + 1):
            src = fotos / f'f_{i:04d}.jpg'
            if src.exists(): shutil.copyfile(src, sal / 'fotogramas' / f'f_{i + d:04d}.jpg')
            else: con_img = False
        fin = max(fin, b + d + 1)
        print(f'{carpeta}: tramo f{a}–f{b} → pieza f{a + d}–f{b + d}')
    pistas.sort(key=lambda x: x['f'])
    huecos = sorted(set(range(fin)) - {x['f'] for x in pistas})
    if huecos: print(f'AVISO: la pieza no tiene medida en {len(huecos)} fotogramas (el primero, f{huecos[0]})')
    ev_tot.update({'fps': 30, 'cuadros': fin, 'seco': not con_img, 'velocidades': [vel.get(i, 0) for i in range(fin)], 'unida_de': sys.argv[2:]})
    json.dump(ev_tot, open(sal / 'eventos.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False)
    json.dump(pistas, open(sal / 'pistas.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False)
    print(f'MEDIDAS UNIDAS: {fin} fotogramas en {sal}' + ('' if con_img else ' (sin fotogramas de imagen: solo controles en seco)'))


if __name__ == '__main__':
    main()
