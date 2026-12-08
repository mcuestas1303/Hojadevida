#!/usr/bin/env python3
"""Control automático de un empalme sobre recursos reales, ANTES de pedir firmas (0 créditos).

Uso: python herramientas/control_empalme.py <carpeta del render> [fotograma inicial del tramo real] [fotograma final] [--laminas]
     --laminas: video armado con láminas (`B.lamina`), sin la consecuencia de viaje por escalas: los controles 1 a 3 no
     aplican (lo real y lo dibujado los mide el control de personajes) y se dice; corren el 4 y el 5.

Lee `eventos.json` (lo que mide `motor_de_accion/jugadas2.js` al renderizar) y los fotogramas, y comprueba lo que un
programa puede ver, para no gastar una firma en ello (motor, ciclo de abaratar; reglas de entornos_reales/README.md y
personajes/GUINOS.md):
  1. ningún borde de imagen visible (el perímetro de cada parada queda negro tras la máscara);
  2. el que sale despedido no cruza sobre el cuerpo iluminado de ningún astro;
  3. cada guiño está al menos 12 fotogramas entre 0,6 y 1,2 cabezas de Tin de alto;
  4. contraste >= 3:1 entre el rival (fucsia de la hoja oscura) y lo que tiene alrededor, medido sobre el cuadro compuesto.
  5. nada aparece de golpe: de un fotograma al siguiente, la luz nueva que queda a más de 14 px (de 480 de alto, ≈ 3 %)
     de algo ya encendido, del borde del cuadro o del rival no pasa del 0,25 % del cuadro. Lo que entra, entra por
     movimiento desde fuera del cuadro o creciendo; no por corte ni por fundido. El tope no se mueve. Cuando un fotograma lo
     pasa, antes de contarlo se descuenta lo único que NO es una aparición (piloto v2, 2026-12-08: de 13 avisos, 11 eran un
     personaje que ya estaba y cambió de pose o se desplazó más de 14 px en un fotograma): la luz nueva dentro de la zona de un
     personaje a la vista en este fotograma y en el anterior, cuando `pistas.json` dice que alguno de sus puntos (cabeza,
     cadera, manos, pies) se movió más de esos mismos 14 px. Si el personaje no se movió, lo que se enciende a su lado apareció
     y cuenta. Lo que nace ya asomado en el borde del cuadro (Júpiter en f593 y el Sol en f686 de ese piloto) sigue contando.
     Lo descontado no queda callado (condición del Motor, 2026-12-08): cada salto de pose descontado sale como AVISO (no
     bloquea) con fotograma, personaje, píxeles que se movió y % del cuadro descontado; `control_previo.py` lo guarda en
     `control_previo.json` (`empalme.avisos`) y animación firma sobre esa lista.
Sale con 0 si todo pasa y con 1 si algo falla. No reemplaza a los oficios: no ve movimiento, lectura ni gusto.
"""
import glob, json, pathlib, sys
import numpy as np
from PIL import Image, ImageFilter


def lum(c):
    c = np.asarray(c, float) / 255
    c = np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]


def cubierto(carpeta):
    """Fotogramas en que un telón de papel a medio fundir tapa al rival, que está DETRÁS de él: ahí el rival no pierde contraste,
    se va con el mundo. Vale solo dentro del último plano de cámara (el cierre de un largo). Misma regla que el punto 17 del control de personajes. Sale de la medida, no de la imagen."""
    try:
        import json as _j
        ev = _j.load(open(carpeta / 'eventos.json', encoding='utf-8'))['medidas']; pistas = _j.load(open(carpeta / 'pistas.json', encoding='utf-8'))
        rec = [j['recibe'] for j in ev.get('jugadas', []) if 'k' in j]; rival = max(set(rec), key=rec.count)
        cierre = max([p['f0'] for p in ev.get('planos', [])] or [0])          # solo dentro del último plano (el cierre de la orden): en cualquier otra parte un telón que tapa al rival es un fallo (Motor, 2026-12-06)
        return {f for tel in ev.get('papel', []) for f, o in tel['medios'] if f >= cierre and f < len(pistas) and (pistas[f].get(rival) or {}).get('v') and pistas[f][rival]['pos'][2] < tel['z']}
    except Exception:
        return set()


def contraste(carpeta, f0, f1, paso=4):
    """Devuelve (peor contraste, dónde y tramos, tramos de más de 3 fotogramas seguidos por debajo de 3:1). La tolerancia de 3
    fotogramas es la misma de los puntos 16 y 17 del control de personajes: un destello de un golpe no es un rival perdido."""
    peor, bajos = _contraste(carpeta, f0, f1, paso)
    largos = []
    if paso > 1:
        vistos = set()
        for f in bajos:
            if f in vistos: continue
            _, cerca = _contraste(carpeta, max(0, f - 8), f + 9, 1); tramo = [x for x in cerca if abs(x - f) <= 8]
            # el tramo seguido que contiene a f
            run = [f]
            while run[0] - 1 in tramo: run.insert(0, run[0] - 1)
            while run[-1] + 1 in tramo: run.append(run[-1] + 1)
            vistos.update(run)
            if len(run) > 3: largos.append(f'f{run[0]}–f{run[-1]}')
    else:
        largos = [f'f{x}' for x in bajos]
    texto = (peor[1] or 'sin rival') + (f"; por debajo de 3:1 en {len(bajos)} muestras ({', '.join(map(str, bajos[:12]))}{'…' if len(bajos) > 12 else ''})" if bajos else '') + (f"; tramos de más de 3 fotogramas: {', '.join(largos)}" if largos else '')
    return peor[0], texto, largos


def _contraste(carpeta, f0, f1, paso=4):
    peor, bajos, tapado = (99.0, None), [], cubierto(carpeta)
    for f in sorted(glob.glob(str(carpeta / 'fotogramas' / 'f_*.jpg')))[f0:f1:paso]:
        if int(pathlib.Path(f).stem.split('_')[1]) in tapado:
            continue
        a = np.asarray(Image.open(f).convert('RGB')).astype(int)
        m = (a[..., 0] > 215) & (a[..., 1] < 110) & (a[..., 2] > 170)
        if m.sum() < 40:
            continue
        ys, xs = np.where(m)
        y0, y1, x0, x1 = max(0, ys.min() - 40), min(a.shape[0], ys.max() + 40), max(0, xs.min() - 40), min(a.shape[1], xs.max() + 40)
        caja, mc = a[y0:y1, x0:x1], m[y0:y1, x0:x1]
        borde = np.asarray(Image.fromarray((mc * 255).astype('uint8')).filter(ImageFilter.MaxFilter(7))) > 0          # el filo suavizado del rival (mezcla de su fucsia con el fondo) no es fondo: sobre el papel daba 1,9:1 falso
        fondo = caja[~borde & ~(caja.min(axis=2) > 200)]
        lf, lr = (lum(fondo).mean() if len(fondo) else 0.0), lum(caja[mc]).mean()
        cr = (max(lr, lf) + 0.05) / (min(lr, lf) + 0.05)
        if cr < 3:
            bajos.append(int(pathlib.Path(f).stem.split('_')[1]))          # todos, no solo el peor: de a uno costaba un control de 12 min por fallo
        if cr < peor[0]:
            peor = (round(float(cr), 2), pathlib.Path(f).name)
    return peor, bajos


def _se_mueve_un_personaje(forma, fila, fila_antes, alto, paso):
    """Zona de cada personaje que ya estaba a la vista y que se movió de un fotograma al siguiente más de `paso` px (de 480 de
    alto) en alguno de sus puntos medidos (`pistas.json`: cabeza, cadera, manos, pies). La luz nueva ahí es su cuerpo que cambió
    de sitio, no una aparición. Un personaje quieto no da zona: lo que se enciende a su lado cuenta.
    Devuelve (zona, [(personaje, píxeles de 480 que se movió su punto más rápido, su zona)])"""
    fuera = np.zeros(forma, bool); quienes = []
    if not fila or not fila_antes: return fuera, quienes
    k = forma[0] / alto; P = ('c', 'k', 'm', 'mb', 'pa', 'pie', 'a')
    for q, d in fila.items():
        e = fila_antes.get(q)
        if not (isinstance(d, dict) and isinstance(e, dict) and d.get('v') and e.get('v') and d.get('r') and d.get('c')): continue
        mov = max([((d[p][0] - e[p][0]) ** 2 + (d[p][1] - e[p][1]) ** 2) ** 0.5 for p in P if isinstance(d.get(p), list) and isinstance(e.get(p), list)] or [0]) * k
        if mov <= paso: continue
        pts = [x[p] for x in (d, e) for p in P if isinstance(x.get(p), list)]
        r = 1.5 * max(d['r'], e.get('r') or 0)          # la cabeza mide r; el lápiz en la mano y el borde de papel caben en media cabeza más
        x0, x1 = (min(p[0] for p in pts) - r) * k, (max(p[0] for p in pts) + r) * k; y0, y1 = (min(p[1] for p in pts) - r) * k, (max(p[1] for p in pts) + r) * k
        zona = np.zeros(forma, bool); zona[max(0, int(y0)):max(0, int(y1) + 1), max(0, int(x0)):max(0, int(x1) + 1)] = True
        fuera |= zona; quienes.append((q, mov, zona))
    return fuera, quienes


def texto_salto(s):
    """La línea de AVISO de un salto de pose descontado (la misma en el control y en la prueba)."""
    return f"AVISO · salto de pose descontado en f{s['f']}: {s['quien']} se movió {s['px_480']} px de 480 de alto (≈ {s['px']} px del cuadro) en un fotograma; {s['pct']} % del cuadro descontado de las apariciones (lo mira animación)"


def apariciones(carpeta, f0, f1, tope=0.0025, paso=14, margen=2, salto=1):
    """Luz nueva y aislada entre fotogramas seguidos, como fracción del cuadro. Devuelve (los que pasan del tope, el peor, los
    saltos de pose descontados: fotograma, personaje, píxeles y % del cuadro que se descontó por él)."""
    fs = sorted(glob.glob(str(carpeta / 'fotogramas' / 'f_*.jpg')))
    crece = lambda m, n: np.asarray(Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.MaxFilter(n))) > 0
    antes, malos, peor, saltos = None, [], (0.0, None), []
    exentos = set()
    try:
        import json as _j
        for c in _j.load(open(carpeta / 'eventos.json', encoding='utf-8'))['medidas']['personajes']['contactos']:
            exentos.update(range(c['f'], c['f'] + 3))
        exentos.update(p['f0'] for p in _j.load(open(carpeta / 'eventos.json', encoding='utf-8'))['medidas'].get('planos', []))      # un corte de cámara cambia todo el cuadro: no es una aparición (misma regla que el punto 15 del control de personajes)
        for j in _j.load(open(carpeta / 'eventos.json', encoding='utf-8'))['medidas'].get('jugadas', []):
            if j.get('accion') == 'cruce': exentos.update(range(j['f0'], j['f1'] + 2))      # el cruce de portal (la hoja que se dobla, A17) es un barrido de cuadro entero y cada personaje se redibuja al pasar el canto: no es una aparición; su salto de luz lo mide el control de destellos (prueba del tramo 10, 2026-12-08)
    except Exception:
        pass
    try:
        pistas = {x['f']: x for x in json.load(open(carpeta / 'pistas.json', encoding='utf-8')) if isinstance(x, dict) and 'f' in x}
    except Exception:
        pistas = {}
    for i, f in enumerate(fs):
        if i < f0 or (f1 is not None and i > f1):
            continue
        im = Image.open(f).convert('RGB')
        a = np.asarray(im.resize((270, 480) if im.height > im.width else (round(480 * im.width / im.height), 480))).astype(int)      # 480 de alto, sin deformar el 16:9
        luz, rival = a.max(axis=2), crece((a[..., 0] > 170) & (a[..., 1] < 140) & (a[..., 2] > 130), 25)
        if antes is not None and (i - f0) % salto == 0:
            previo = antes[0] > 30
            previo[:margen, :] = previo[-margen:, :] = True; previo[:, :margen] = previo[:, -margen:] = True   # lo que entra desde fuera del cuadro viene «de algo que ya estaba»: el borde
            nuevo = (luz > 30) & (antes[0] < 14) & ~crece(previo, 2 * paso + 1) & ~rival & ~antes[1]
            fr = float(nuevo.sum()) / nuevo.size
            if fr > peor[0]:
                peor = (fr, i)
            if fr > tope and i not in exentos:          # la estrella de un golpe nace en el contacto: es un efecto, no una aparición
                # antes de contarlo: el movimiento brusco de un personaje que ya estaba no es una aparición
                zona, quienes = _se_mueve_un_personaje(luz.shape, pistas.get(i), pistas.get(i - salto), im.height, paso)
                for q, mov, zq in quienes:
                    quita = float((nuevo & zq).sum()) / nuevo.size
                    if quita > 0: saltos.append({'f': i, 'quien': q, 'px_480': round(mov, 1), 'px': round(mov * im.height / luz.shape[0]), 'pct': round(quita * 100, 2)})
                nuevo &= ~zona
                fr = float(nuevo.sum()) / nuevo.size
                if fr > tope: malos.append((i, round(fr * 100, 2)))
        if (i - f0) % salto == 0:
            antes = (luz, rival)
    return malos, peor, saltos


def main():
    if len(sys.argv) < 2:
        print(__doc__); return 2
    laminas = '--laminas' in sys.argv; args = [x for x in sys.argv if x != '--laminas']
    carpeta = pathlib.Path(args[1])
    f0, f1 = int(args[2]) if len(args) > 2 else 0, int(args[3]) if len(args) > 3 else None
    c = json.loads((carpeta / 'eventos.json').read_text(encoding='utf-8')).get('medidas', {}).get('control_empalme')
    if not c and not laminas:
        print('NO PASA: el render no trae «control_empalme» (¿la consecuencia no usa recursos reales?)'); return 1
    ok = True
    if not c:
        print('NO APLICA · bordes, cruces y guiños del viaje por escalas: el video va con láminas (--laminas)'); c = {'bordes': [], 'n_cruces': 0, 'guinos': []}
    for b in c['bordes']:
        ok &= b['pasa']; print(f"{'PASA' if b['pasa'] else 'NO PASA'} · borde de «{b['parada']}»: máximo {b['maximo_en_el_borde']} de 255 en el perímetro")
    sin = c['n_cruces'] == 0; ok &= sin
    print(f"{'PASA' if sin else 'NO PASA'} · cruces sobre un astro: {c['n_cruces']}" + ('' if sin else f" (primeros: {c['cruces'][:5]})"))
    for g in c['guinos']:
        ok &= g['pasa']; print(f"{'PASA' if g['pasa'] else 'NO PASA'} · guiño «{g['nombre']}»: {g['fotogramas_entre_0_6_y_1_2_cabezas']} fotogramas entre 0,6 y 1,2 cabezas (mínimo 12); visible {g['fotogramas_visibles']}")
    cr, donde, largos = contraste(carpeta, f0, f1)
    pasa = not largos; ok &= pasa          # falla un tramo de más de 3 fotogramas seguidos por debajo de 3:1
    print(f"{'PASA' if pasa else 'NO PASA'} · contraste mínimo rival/fondo cercano: {cr}:1 en {donde} (mínimo 3:1)")
    malos, peor, saltos = apariciones(carpeta, f0, f1)
    ok &= not malos
    print(f"{'PASA' if not malos else 'NO PASA'} · apariciones de golpe: {len(malos)}" + (f" (fotograma, % del cuadro: {malos[:6]})" if malos else f" (la mayor: {round(peor[0] * 100, 2)} % en f{peor[1]}; tope 0,25 %)"))
    for s in saltos: print(texto_salto(s))
    if saltos: print(f'AVISO · {len(saltos)} salto(s) de pose descontado(s) de las apariciones: no bloquean; animación firma sobre esta lista')
    print('CONTROL DE EMPALME: ' + ('PASA' if ok else 'NO PASA'))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
