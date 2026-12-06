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
     movimiento desde fuera del cuadro o creciendo; no por corte ni por fundido.
Sale con 0 si todo pasa y con 1 si algo falla. No reemplaza a los oficios: no ve movimiento, lectura ni gusto.
"""
import glob, json, pathlib, sys
import numpy as np
from PIL import Image, ImageFilter


def lum(c):
    c = np.asarray(c, float) / 255
    c = np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]


def contraste(carpeta, f0, f1, paso=4):
    peor = (99.0, None)
    for f in sorted(glob.glob(str(carpeta / 'fotogramas' / 'f_*.jpg')))[f0:f1:paso]:
        a = np.asarray(Image.open(f).convert('RGB')).astype(int)
        m = (a[..., 0] > 215) & (a[..., 1] < 110) & (a[..., 2] > 170)
        if m.sum() < 40:
            continue
        ys, xs = np.where(m)
        y0, y1, x0, x1 = max(0, ys.min() - 40), min(a.shape[0], ys.max() + 40), max(0, xs.min() - 40), min(a.shape[1], xs.max() + 40)
        caja, mc = a[y0:y1, x0:x1], m[y0:y1, x0:x1]
        fondo = caja[~mc & ~(caja.min(axis=2) > 200)]
        lf, lr = (lum(fondo).mean() if len(fondo) else 0.0), lum(caja[mc]).mean()
        cr = (max(lr, lf) + 0.05) / (min(lr, lf) + 0.05)
        if cr < peor[0]:
            peor = (round(float(cr), 2), pathlib.Path(f).name)
    return peor


def apariciones(carpeta, f0, f1, tope=0.0025, paso=14, margen=2, salto=1):
    """Luz nueva y aislada entre fotogramas seguidos, como fracción del cuadro. Devuelve los que pasan del tope."""
    fs = sorted(glob.glob(str(carpeta / 'fotogramas' / 'f_*.jpg')))
    crece = lambda m, n: np.asarray(Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.MaxFilter(n))) > 0
    antes, malos, peor = None, [], (0.0, None)
    exentos = set()
    try:
        import json as _j
        for c in _j.load(open(carpeta / 'eventos.json', encoding='utf-8'))['medidas']['personajes']['contactos']:
            exentos.update(range(c['f'], c['f'] + 3))
    except Exception:
        pass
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
                malos.append((i, round(fr * 100, 2)))
        if (i - f0) % salto == 0:
            antes = (luz, rival)
    return malos, peor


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
    cr, donde = contraste(carpeta, f0, f1)
    pasa = cr >= 3; ok &= pasa
    print(f"{'PASA' if pasa else 'NO PASA'} · contraste mínimo rival/fondo cercano: {cr}:1 en {donde} (mínimo 3:1)")
    malos, peor = apariciones(carpeta, f0, f1)
    ok &= not malos
    print(f"{'PASA' if not malos else 'NO PASA'} · apariciones de golpe: {len(malos)}" + (f" (fotograma, % del cuadro: {malos[:6]})" if malos else f" (la mayor: {round(peor[0] * 100, 2)} % en f{peor[1]}; tope 0,25 %)"))
    print('CONTROL DE EMPALME: ' + ('PASA' if ok else 'NO PASA'))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
