#!/usr/bin/env python3
"""Control de mezcla: una parte pintada sola, ¿es la misma parte dentro de la pieza entera? (0 créditos)

Uso: python herramientas/control_de_mezcla.py <render viejo> <render parcial> --rangos 416-476,686-1006
         [--entrada 24] [--salida 12] [--cajas 416-476,1129-1244] [--tope-caja 0.15] [--mezcla <carpeta nueva>]

Origen (dueño, 2026-12-09: producir por partes y rehacer solo la parte que falla; decisión del Motor del mismo día). Para pegar
un tramo repintado dentro de un render viejo hay que saber que lo que NO se tocó sale igual. Se comprueba con guardas: el parcial
pinta también los `--entrada` fotogramas anteriores a cada rango tocado y los `--salida` posteriores, y esos tienen que ser
IDÉNTICOS BYTE A BYTE a los del render viejo. Si una guarda falla, ese rango NO se mezcla (se queda el viejo) y el control no pasa.

Por qué puede fallar una guarda aunque el guion no haya cambiado ahí (medido el 2026-12-09, Chrome 158 con lienzo acelerado):
  a) calcos: `esqueleto2.js` guarda una copia del lienzo de cada fotograma y los calcos usan los de 2, 4 y 6 atrás; el fotograma
     que no se graba no pinta el borde de papel, así que la copia va sin borde;
  b) la cabeza (sprite): el navegador guarda cada imagen reducida a la escala con que se la pidieron y, una vez que la tuvo que
     subir a tamaño real (un estirón de la pose), la sigue usando así hasta que la descarta por tiempo sin uso. El mismo
     fotograma sale con la cabeza corrida una fracción de píxel según lo que se pintó antes y cuánto tardó.
Por eso el control no confía en el motor: compara bytes.

`--cajas`: dentro de esos rangos tocados las pistas de los personajes no cambiaron; se compara la caja de la cabeza (con su disco)
de cada personaje a la vista contra el render viejo, fotograma a fotograma. Si la cabeza difiere (más de `--tope-caja` % de la
caja con una diferencia mayor que 24 de 255), o las pistas de ese personaje no son las mismas, ese rango no se mezcla. Necesita
`pistas.json` en las dos carpetas. Lo que el guion nuevo pinte ENCIMA de una cabeza también la hace diferir: se dice el fotograma.

Las carpetas pueden ser la del render (con `fotogramas/` dentro) o la de los fotogramas. `--mezcla` arma la carpeta mezclada
(todos los fotogramas del viejo, con los de los rangos aprobados tomados del parcial) y deja `mezcla.json` con el detalle; no
escribe nada en las carpetas de entrada. Sale con 1 si algún rango no se puede mezclar.
"""
import argparse, json, pathlib, shutil, sys

UMBRAL = 24          # diferencia de un canal (de 255) a partir de la cual un píxel de la caja cuenta como distinto


def fotogramas(carpeta):
    c = pathlib.Path(carpeta); c = c / 'fotogramas' if (c / 'fotogramas').is_dir() else c
    return c, {int(p.stem.split('_')[1]): p for p in c.glob('f_*.jpg')}


def rangos(texto):
    r = []
    for t in (texto or '').split(','):
        if t.strip():
            a, b = t.strip().replace('–', '-').split('-'); r.append((int(a), int(b)))
    return r


def caja_de_cabeza(p, w, h):
    """La cabeza con su disco de fondo y el borde de papel: centro `c`, radio `r` de las pistas (en píxeles del cuadro)."""
    m = 1.5 * p['r'] + 10; x, y = p['c']
    return max(0, int(x - m)), max(0, int(y - m)), min(w, int(x + m)), min(h, int(y + m))


def comparar_cajas(a, b, viejos, nuevos, pv, pn, tope):
    """Devuelve (fallas, comparadas, peor): cabezas de [a, b] que difieren del render viejo."""
    from PIL import Image, ImageChops
    fallas, n, peor = [], 0, (0.0, None)
    for f in range(a, b + 1):
        if f not in viejos or f not in nuevos or f >= len(pv) or f >= len(pn): continue
        iv = inu = None
        for q in ('tin', 'tan', 'duda'):
            x, y = pv[f].get(q), pn[f].get(q)
            if not x or not y or not (x.get('v') or y.get('v')): continue
            if any(x.get(k) != y.get(k) for k in ('v', 'c', 'r', 'k', 'm', 'mb', 'pie', 'pa', 'g', 'esc', 'mira')):
                fallas.append(f'f{f}: las pistas de {q} no son las del render viejo (no se puede comparar su cabeza)'); continue
            if iv is None: iv, inu = Image.open(viejos[f]).convert('RGB'), Image.open(nuevos[f]).convert('RGB')
            if iv.size != inu.size: fallas.append(f'f{f}: tamaños distintos {iv.size} y {inu.size}'); break
            c = caja_de_cabeza(x, *iv.size)
            if c[2] <= c[0] or c[3] <= c[1]: continue
            d = ImageChops.difference(iv.crop(c), inu.crop(c)); r, g, bl = d.split()
            dif = ImageChops.lighter(ImageChops.lighter(r, g), bl).point(lambda v: 255 if v > UMBRAL else 0)
            px = dif.histogram()[255]; pct = 100.0 * px / ((c[2] - c[0]) * (c[3] - c[1])); n += 1
            if pct > peor[0]: peor = (pct, f'f{f} {q}')
            if pct > tope: fallas.append(f'f{f}: la cabeza de {q} difiere del render viejo ({px} px, {pct:.2f} % de su caja; tope {tope} %)')
    return fallas, n, peor


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('viejo'); ap.add_argument('parcial'); ap.add_argument('--rangos', required=True)
    ap.add_argument('--entrada', type=int, default=24); ap.add_argument('--salida', type=int, default=12)
    ap.add_argument('--cajas', default=''); ap.add_argument('--tope-caja', type=float, default=0.15); ap.add_argument('--mezcla')
    a = ap.parse_args()
    cv, viejos = fotogramas(a.viejo); cn, nuevos = fotogramas(a.parcial)
    if not viejos: print(f'NO PASA · mezcla: no hay fotogramas en {cv}'); sys.exit(1)
    ultimo = max(viejos); tocados = rangos(a.rangos); con_cajas = rangos(a.cajas); informe = {'viejo': str(cv), 'parcial': str(cn), 'entrada': a.entrada, 'salida': a.salida, 'rangos': []}
    pistas = None
    if con_cajas:
        try: pistas = [json.loads((c.parent / 'pistas.json').read_text(encoding='utf-8')) for c in (cv, cn)]
        except OSError as e: print(f'NO PASA · mezcla: --cajas necesita pistas.json junto a los fotogramas de las dos carpetas ({e})'); sys.exit(1)
    for x in con_cajas:
        if x not in tocados: print(f'NO PASA · mezcla: el rango de cajas {x[0]}–{x[1]} no es uno de los rangos tocados'); sys.exit(1)
    for i, (r0, r1) in enumerate(tocados):
        if r0 > r1 or (i and r0 <= tocados[i - 1][1]): print(f'NO PASA · mezcla: rangos mal escritos o montados en {r0}–{r1}'); sys.exit(1)
    ok = True; aprobados = []
    for r0, r1 in tocados:
        fallas = []; g_in = list(range(max(0, r0 - a.entrada), r0)); g_out = list(range(r1 + 1, min(ultimo, r1 + a.salida) + 1))
        faltan = [f for f in range(r0, r1 + 1) if f not in nuevos]
        if faltan: fallas.append(f'al parcial le faltan {len(faltan)} fotogramas del rango (el primero, f{faltan[0]})')
        if len(g_in) < a.entrada and r0 > 0: fallas.append(f'la guarda de entrada no cabe ({len(g_in)} de {a.entrada})')
        distintos = []
        for nombre, guarda in (('entrada', g_in), ('salida', g_out)):
            sin = [f for f in guarda if f not in nuevos or f not in viejos]
            if sin: fallas.append(f'guarda de {nombre}: falta f{sin[0]}' + (f' y {len(sin) - 1} más' if len(sin) > 1 else '') + (' en el parcial' if sin[0] not in nuevos else ' en el render viejo'))
            malos = [f for f in guarda if f in nuevos and f in viejos and viejos[f].read_bytes() != nuevos[f].read_bytes()]
            if malos: fallas.append(f'guarda de {nombre}: {len(malos)} de {len(guarda)} fotogramas no son idénticos byte a byte al render viejo (' + ', '.join(f'f{f}' for f in malos[:8]) + ('…' if len(malos) > 8 else '') + ')'); distintos += malos
        nota = '' if g_out or r1 < ultimo else ' (sin guarda de salida: llega al último fotograma)'
        cajas = None
        if (r0, r1) in con_cajas and not faltan:
            f_c, n_c, peor = comparar_cajas(r0, r1, viejos, nuevos, pistas[0], pistas[1], a.tope_caja); cajas = {'comparadas': n_c, 'peor_pct': round(peor[0], 3), 'peor': peor[1], 'fallas': f_c}
            if not n_c and not f_c: fallas.append('cajas: no hubo ninguna cabeza que comparar')
            if f_c: fallas.append(f'cajas: {len(f_c)} cabezas difieren; la primera, {f_c[0]}')
        bien = not fallas; ok = ok and bien
        if bien: aprobados.append((r0, r1))
        informe['rangos'].append({'rango': [r0, r1], 'guarda_entrada': [g_in[0], g_in[-1]] if g_in else None, 'guarda_salida': [g_out[0], g_out[-1]] if g_out else None, 'se_mezcla': bien, 'guardas_distintas': distintos, 'cajas': cajas, 'fallas': fallas})
        det = f"guardas f{g_in[0] if g_in else r0}–f{r0 - 1} y " + (f"f{g_out[0]}–f{g_out[-1]}" if g_out else 'ninguna') + ' idénticas byte a byte' + nota + (f"; {cajas['comparadas']} cabezas comparadas, la peor {cajas['peor_pct']} % ({cajas['peor']})" if cajas else '')
        if bien: print(f'PASA · mezcla f{r0}–f{r1}: {det}')
        else:
            for x in fallas: print(f'NO PASA · mezcla f{r0}–f{r1} (no se mezcla): {x}')
    informe['pasa'] = ok; informe['mezclados'] = [list(x) for x in aprobados]
    if a.mezcla:
        dest = pathlib.Path(a.mezcla)
        if dest.resolve() in (cv.resolve(), cn.resolve(), cv.parent.resolve(), cn.parent.resolve()): print('NO PASA · mezcla: la carpeta mezclada no puede ser una de las de entrada'); sys.exit(1)
        (dest / 'fotogramas').mkdir(parents=True, exist_ok=True); del_parcial = 0
        for f, p in sorted(viejos.items()):
            nuevo = any(r0 <= f <= r1 for r0, r1 in aprobados); del_parcial += nuevo
            shutil.copyfile(nuevos[f] if nuevo else p, dest / 'fotogramas' / p.name)
        informe['carpeta'] = str(dest); informe['fotogramas'] = len(viejos); informe['del_parcial'] = del_parcial
        (dest / 'mezcla.json').write_text(json.dumps(informe, ensure_ascii=False, indent=1), encoding='utf-8', newline='\n')
        print(f"mezcla armada en {dest}: {len(viejos)} fotogramas, {del_parcial} del parcial (rangos " + (', '.join(f'{x}–{y}' for x, y in aprobados) or 'ninguno') + '); el resto, del render viejo')
        if not ok: print('AVISO · mezcla: los rangos que no pasaron quedaron con los fotogramas del render viejo')
    print(f"CONTROL DE MEZCLA: {'PASA' if ok else 'NO PASA'} ({len(aprobados)} de {len(tocados)} rangos se mezclan)")
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
