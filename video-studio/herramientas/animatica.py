#!/usr/bin/env python3
"""Animática: el borrador barato que se mira ANTES de pintar (0 créditos, sin el motor, ≈ 2 min por cada 2.700 fotogramas).

Uso:
  python herramientas/animatica.py <corrida_en_seco> [--voz voz.wav] [--textos textos.json] [--salida carpeta_o.mp4]
         [--hoja 24] [--tramo 600-900]

  <corrida_en_seco>  carpeta con `eventos.json` y `pistas.json` de una pasada SECO=1 del motor
  --voz     wav de la voz; sin él la animática sale marcada «PROVISIONAL: sin voz»
  --textos  JSON con los textos en pantalla y subtítulos (formato abajo)
  --salida  carpeta (escribe animatica.mp4 y animatica_hoja.jpg) o ruta .mp4 (la hoja queda al lado, _hoja.jpg);
            por omisión, la carpeta de la corrida
  --hoja    cuántos cuadros lleva la hoja de contacto (repartidos parejo; por omisión 24)
  --tramo   solo esos fotogramas (f0-f1), para revisar un arreglo sin sacar todo

Sale un mp4 de 960×540 a los f/s de la corrida (30 reales: dibujar es más barato que codificar, duplicar no ahorra nada)
y una hoja de contacto jpg.

Qué dibuja: fondo (con `medidas.descenso`: azul claro → azul hondo a los 200 m → negro a los 1.000 m; sin él, gris
oscuro), los personajes visibles de `pistas.json` como muñecos de palitos, la regla de profundidad a escala honesta si hay
descenso, los textos del JSON, el número de fotograma y los segundos, la marca «ANIMÁTICA» y un destello en el borde en
cada evento de `eventos.json`.

Formato de --textos (una lista, o un objeto con la lista en "textos"):
  [{"f0": 30, "f1": 120, "texto": "How deep is the ocean?", "tipo": "pantalla"},
   {"t0": 4.0, "t1": 6.5, "texto": "¿Qué tan hondo es el océano?", "tipo": "subtitulo"},
   {"f0": 200, "f1": 260, "texto": "≈ 200 m", "tipo": "pantalla", "pos": [0.5, 0.2]}]
  f0/f1 son fotogramas (f1 incluido); en su lugar valen t0/t1 en segundos. "tipo": "subtitulo" (abajo, sobre banda oscura;
  es el valor por omisión) o "pantalla" (grande, arriba al centro, o donde diga "pos": fracción del ancho y del alto).

`regla_de_profundidad()` y `fila_de_profundidad()` se importan desde la composición final: son la misma regla.
"""
import argparse, json, math, os, subprocess, sys, time
from PIL import Image, ImageDraw, ImageFont

ANCHO, ALTO = 960, 540          # la animática
BASE = (1920, 1080)             # el cuadro en que vienen los píxeles de pistas.json
CLARO, HONDO, NEGRO, GRIS = (0x2E, 0x86, 0xC1), (0x0B, 0x2A, 0x4A), (0, 0, 0), (0x2A, 0x2A, 0x2E)
CREMA, TINTA = (0xF3, 0xE9, 0xD2), (0x2B, 0x24, 0x20)
LUZ_HASTA, NEGRO_DESDE = 200, 1000      # metros: fin de la zona con luz y comienzo del negro
PERSONAJES = {  # color de la cabeza y nombre; cualquier otro personaje de la pista sale gris con su clave
    'tin': {'color': (0xE0, 0x7A, 0x2E), 'nombre': 'Tin', 'gorra': (0x7A, 0x4B, 0x2A)},
    'tan': {'color': (0x2F, 0xA5, 0x9D), 'nombre': 'Tan'},
    'duda': {'color': (0xD8, 0x1B, 0x8C), 'nombre': 'rival'},
}
_FUENTES = {}


def fuente(px, negrita=True):
    clave = (int(px), negrita)
    if clave not in _FUENTES:
        for ruta in (['C:/Windows/Fonts/arialbd.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 'DejaVuSans-Bold.ttf'] if negrita else
                     ['C:/Windows/Fonts/arial.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 'DejaVuSans.ttf']):
            try: _FUENTES[clave] = ImageFont.truetype(ruta, int(px)); break
            except OSError: continue
        else: _FUENTES[clave] = ImageFont.load_default()
    return _FUENTES[clave]


def mezcla(a, b, t):
    t = max(0.0, min(1.0, t)); return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def metros_texto(m):
    """«≈ 10.935 m»: punto de millar y «≈» (el 0 es exacto y va sin «≈»)."""
    m = int(round(m)); return '0 m' if m == 0 else '≈ ' + f'{m:,}'.replace(',', '.') + ' m'


def color_de_fondo(metros=None, luz=None):
    """Azul claro en la superficie, azul hondo a los 200 m, negro desde los 1.000 m. Con `metros` manda la profundidad;
    solo con `luz` (0–1) se usan los mismos quiebres del motor (luz 0,25 a los 200 m, 0 a los 1.000 m)."""
    if metros is not None:
        if metros <= LUZ_HASTA: return mezcla(CLARO, HONDO, metros / LUZ_HASTA)
        return mezcla(HONDO, NEGRO, (metros - LUZ_HASTA) / (NEGRO_DESDE - LUZ_HASTA))
    if luz is not None:
        return mezcla(HONDO, CLARO, (luz - 0.25) / 0.75) if luz >= 0.25 else mezcla(NEGRO, HONDO, luz / 0.25)
    return GRIS


def fila_de_profundidad(metros, maximo, y0, y1):
    """Fila (píxel) de una profundidad en una regla lineal que va de 0 m en `y0` a `maximo` en `y1`."""
    return int(round(y0 + (y1 - y0) * max(0.0, min(1.0, metros / float(maximo)))))


def regla_de_profundidad(imagen, metros, paradas, maximo, caja=None, luz_hasta=LUZ_HASTA, lado='derecha', px=None):
    """Dibuja sobre `imagen` (PIL, RGB) la regla de profundidad A ESCALA HONESTA: lineal de 0 a `maximo`.

    metros   profundidad del fotograma (donde va el cursor); None = sin cursor
    paradas  lista de metros, o de objetos con «metros» (las paradas de medidas.descenso): cada una lleva su marca y su
             cifra («≈ 1.000 m»). Las cifras que se pisarían se corren y se unen a su marca con una línea: la marca no se mueve.
    maximo   la profundidad del fondo de la regla
    caja     (x0, y0, x1, y1) de la barra; por omisión, una barra al costado `lado` proporcional al tamaño de la imagen
    luz_hasta  hasta qué profundidad llega la franja con luz, pintada clara (None = sin franja)
    px       alto del texto; por omisión, proporcional al alto de la imagen
    Devuelve {'caja', 'y_cursor', 'y_luz', 'marcas': [(metros, y_marca, y_cifra)]} para quien componga encima."""
    W, H = imagen.size; d = ImageDraw.Draw(imagen)
    px = px or max(11, round(H * 0.026)); f = fuente(px); gr = max(1, round(H / 540))
    if caja is None:
        a = max(8, round(W * 0.012)); x1 = W - round(W * 0.02) if lado == 'derecha' else round(W * 0.02) + a
        caja = (x1 - a, round(H * 0.14), x1, round(H * 0.93))
    x0, y0, x1, y1 = caja; izq = lado == 'derecha'      # las cifras van del lado de adentro del cuadro
    d.rectangle([x0 - gr, y0 - gr, x1 + gr, y1 + gr], fill=NEGRO, outline=CREMA, width=gr)
    d.rectangle([x0, y0, x1, y1], fill=(0x10, 0x18, 0x24))
    y_luz = None
    if luz_hasta:
        y_luz = fila_de_profundidad(luz_hasta, maximo, y0, y1)
        d.rectangle([x0, y0, x1, max(y0, y_luz)], fill=(0x8F, 0xD3, 0xFF))
    ms = sorted({int(p['metros'] if isinstance(p, dict) else p) for p in paradas})
    marcas, libre, paso = [], -10 ** 9, px + max(2, px // 5)
    for m in ms:
        ym = fila_de_profundidad(m, maximo, y0, y1); yc = max(ym, libre); libre = yc + paso
        marcas.append([m, ym, yc])
    sobra = (marcas[-1][2] + px // 2) - (y1 + px // 2) if marcas else 0
    if sobra > 0:                                       # si las últimas cifras se salen por abajo, se apilan hacia arriba
        tope = y1
        for mk in reversed(marcas):
            mk[2] = min(mk[2], tope); tope = mk[2] - paso
    largo, sep = max(4, px // 2), max(10, px)
    for m, ym, yc in marcas:
        xa, xb = (x0 - gr - largo, x0 - gr) if izq else (x1 + gr, x1 + gr + largo)
        d.line([xa, ym, xb, ym], fill=CREMA, width=gr); d.line([x0, ym, x1, ym], fill=CREMA, width=gr)
        t = metros_texto(m); tw = d.textlength(t, font=f)
        xt = (xa - sep - tw) if izq else (xb + sep)
        if yc != ym: d.line([xa if izq else xb, ym, (xa - sep + 2) if izq else (xb + sep - 2), yc], fill=CREMA, width=1)
        d.text((xt, yc), t, font=f, fill=CREMA, anchor='lm', stroke_width=max(1, px // 8), stroke_fill=NEGRO)
    y_cur = None
    if metros is not None:
        y_cur = fila_de_profundidad(metros, maximo, y0, y1); am = (0xFF, 0xD2, 0x3F); t = max(5, round(px * 0.6))
        d.line([x0 - gr, y_cur, x1 + gr, y_cur], fill=am, width=max(2, gr * 2))
        xp = x1 + gr + 1 if izq else x0 - gr - 1; s = 1 if izq else -1     # el triángulo va del lado de afuera
        d.polygon([(xp, y_cur), (xp + s * t, y_cur - t), (xp + s * t, y_cur + t)], fill=am, outline=NEGRO)
        d.text(((x0 + x1) // 2 + (0 if not izq else (x1 - x0)), y0 - max(6, px // 2)), metros_texto(metros), font=fuente(round(px * 1.25)), fill=am,
               anchor='rs' if izq else 'ls', stroke_width=max(1, px // 6), stroke_fill=NEGRO)
    return {'caja': caja, 'y_cursor': y_cur, 'y_luz': y_luz, 'marcas': [tuple(m) for m in marcas]}


def _p(pt, ex, ey):
    if not (isinstance(pt, (list, tuple)) and len(pt) >= 2): return None
    x, y = pt[0] * ex, pt[1] * ey
    return (x, y) if -ANCHO < x < 2 * ANCHO and -ALTO < y < 2 * ALTO else None      # los puntos de un personaje guardado lejos no se dibujan


def munieco(d, quien, q, ex, ey):
    """Un muñeco de palitos con lo que trae la pista: cabeza `c`/`r`, cadera `k`, manos `m` y `mb`, pies `pa` y `pie`."""
    c = _p(q.get('c'), ex, ey)
    if not c: return
    info = PERSONAJES.get(quien, {'color': (0xAA, 0xAA, 0xAA), 'nombre': quien}); r = max(4.0, (q.get('r') or 40) * ex)
    k, g = _p(q.get('k'), ex, ey), max(3, int(r / 7))
    trazos = []
    if k:
        dx, dy = k[0] - c[0], k[1] - c[1]; n = math.hypot(dx, dy) or 1.0
        cuello = (c[0] + dx / n * r, c[1] + dy / n * r); hombro = (cuello[0] + (k[0] - cuello[0]) * 0.18, cuello[1] + (k[1] - cuello[1]) * 0.18)
        trazos.append((cuello, k))
        trazos += [(hombro, m) for m in (_p(q.get('m'), ex, ey), _p(q.get('mb'), ex, ey)) if m]
        trazos += [(k, p) for p in (_p(q.get('pa'), ex, ey), _p(q.get('pie'), ex, ey)) if p]
    for a, b in trazos: d.line([a, b], fill=TINTA, width=g + 4)
    for a, b in trazos: d.line([a, b], fill=CREMA, width=g)
    for a, b in trazos[1:]: d.ellipse([b[0] - g, b[1] - g, b[0] + g, b[1] + g], fill=CREMA, outline=TINTA)
    caja = [c[0] - r, c[1] - r, c[0] + r, c[1] + r]
    d.ellipse(caja, fill=info['color'], outline=TINTA, width=2)
    if info.get('gorra'): d.pieslice(caja, 180, 360, fill=info['gorra'], outline=TINTA, width=2)
    d.text((c[0], c[1] - r - 4), info['nombre'], font=fuente(max(13, r * 0.45)), fill=info['color'], anchor='ms', stroke_width=2, stroke_fill=NEGRO)


def partir(d, texto, f, ancho):
    lineas = []
    for parrafo in str(texto).split('\n'):
        act = ''
        for pal in parrafo.split():
            if act and d.textlength(act + ' ' + pal, font=f) > ancho: lineas.append(act); act = pal
            else: act = (act + ' ' + pal).strip()
        lineas.append(act)
    return lineas


def leer_textos(ruta, fps):
    if not ruta: return []
    bruto = json.load(open(ruta, encoding='utf-8')); bruto = bruto.get('textos', []) if isinstance(bruto, dict) else bruto
    sal = []
    for t in bruto:
        f0 = t['f0'] if 'f0' in t else int(round(t['t0'] * fps)); f1 = t['f1'] if 'f1' in t else int(round(t['t1'] * fps))
        sal.append({'f0': f0, 'f1': f1, 'texto': t['texto'], 'tipo': t.get('tipo', 'subtitulo'), 'pos': t.get('pos')})
    return sal


def leer_corrida(carpeta):
    ev = json.load(open(os.path.join(carpeta, 'eventos.json'), encoding='utf-8'))
    pistas = json.load(open(os.path.join(carpeta, 'pistas.json'), encoding='utf-8'))
    des = (ev.get('medidas') or {}).get('descenso') or None
    marcas = {}                                          # fotograma -> nombres de los eventos (golpes, sonidos, firma…)
    for e in ev.get('eventos') or []:
        if isinstance(e, dict):
            f = e.get('cuadro', e.get('f', e.get('f0')))
            if isinstance(f, (int, float)): marcas.setdefault(int(f), []).append(str(e.get('nombre') or e.get('tipo') or 'evento'))
    return {'fps': ev.get('fps', 30), 'cuadros': min(ev.get('cuadros', len(pistas)), len(pistas)), 'pistas': pistas, 'descenso': des, 'marcas': marcas}


def dibujar_cuadro(i, cor, textos=(), sin_voz=True, destello=6):
    """El fotograma `i` de la corrida, en 960×540 (PIL, RGB)."""
    des, fps = cor['descenso'], cor['fps']; q = cor['pistas'][i]; ex, ey = ANCHO / BASE[0], ALTO / BASE[1]
    m = des['metros'][i] if des and i < len(des.get('metros') or []) else None
    luz = des['luz'][i] if des and i < len(des.get('luz') or []) else None
    fondo = color_de_fondo(m, luz); im = Image.new('RGB', (ANCHO, ALTO), fondo); d = ImageDraw.Draw(im)
    for quien in sorted((k for k, v in q.items() if isinstance(v, dict) and 'c' in v), key=lambda k: (q[k].get('r') or 0)):   # el más chico (lejos) primero
        if q[quien].get('v'): munieco(d, quien, q[quien], ex, ey)
    if des and m is not None:
        regla_de_profundidad(im, m, des.get('paradas') or [], des.get('fondo_m') or max(des['metros']))
    for t in textos:
        if not (t['f0'] <= i <= t['f1']): continue
        if t['tipo'] == 'pantalla':
            f = fuente(40); x, y = (t['pos'][0] * ANCHO, t['pos'][1] * ALTO) if t['pos'] else (ANCHO / 2, ALTO * 0.16)
            for n, l in enumerate(partir(d, t['texto'], f, ANCHO * 0.7)):
                d.text((x, y + n * 46), l, font=f, fill=CREMA, anchor='mm', stroke_width=4, stroke_fill=NEGRO)
        else:
            f = fuente(26); ls = partir(d, t['texto'], f, ANCHO * 0.72); alto = len(ls) * 32 + 12; y0 = ALTO - 34 - alto
            d.rectangle([ANCHO * 0.12, y0, ANCHO * 0.88, y0 + alto], fill=(12, 12, 12))
            for n, l in enumerate(ls): d.text((ANCHO / 2, y0 + 22 + n * 32), l, font=f, fill=(255, 255, 255), anchor='mm')
    cerca = [(i - f, ns) for f, ns in cor['marcas'].items() if 0 <= i - f < destello]
    if cerca:
        dt, ns = min(cerca); g = max(2, 14 - 2 * dt); am = (0xFF, 0xD2, 0x3F)
        d.rectangle([0, 0, ANCHO - 1, ALTO - 1], outline=am, width=g)
        d.text((ANCHO / 2, ALTO - 8 - g), ' · '.join(ns), font=fuente(15), fill=am, anchor='ms', stroke_width=2, stroke_fill=NEGRO)
    f = fuente(16)
    d.text((10, 8), 'ANIMÁTICA' + (' · PROVISIONAL: sin voz' if sin_voz else ''), font=f, fill=(0xFF, 0xD2, 0x3F), stroke_width=2, stroke_fill=NEGRO)
    d.text((10, ALTO - 8), f'f {i} · {i / fps:.1f} s'.replace('.', ','), font=f, fill=CREMA, anchor='ls', stroke_width=2, stroke_fill=NEGRO)
    return im


def hoja_de_contacto(cuadros, ruta, columnas=4, ancho=480):
    """cuadros: lista de imágenes ya dibujadas (cada una lleva su número de fotograma en la esquina)."""
    if not cuadros: return
    alto = ancho * ALTO // ANCHO; filas = math.ceil(len(cuadros) / columnas)
    hoja = Image.new('RGB', (columnas * ancho, filas * alto), (20, 20, 20))
    for n, im in enumerate(cuadros): hoja.paste(im.resize((ancho, alto), Image.LANCZOS), ((n % columnas) * ancho, (n // columnas) * alto))
    hoja.save(ruta, quality=88)


def main():
    ap = argparse.ArgumentParser(description='Animática en plano a partir de una corrida en seco del motor.')
    ap.add_argument('corrida'); ap.add_argument('--voz'); ap.add_argument('--textos'); ap.add_argument('--salida')
    ap.add_argument('--hoja', type=int, default=24); ap.add_argument('--tramo')
    a = ap.parse_args(); t0 = time.time()
    cor = leer_corrida(a.corrida); fps = cor['fps']; textos = leer_textos(a.textos, fps)
    f0, f1 = (int(x) for x in a.tramo.split('-')) if a.tramo else (0, cor['cuadros'] - 1)
    f0, f1 = max(0, f0), min(cor['cuadros'] - 1, f1); n = f1 - f0 + 1
    sal = a.salida or a.corrida
    mp4 = sal if sal.lower().endswith('.mp4') else os.path.join(sal, 'animatica.mp4')
    os.makedirs(os.path.dirname(os.path.abspath(mp4)), exist_ok=True); hoja = mp4[:-4] + '_hoja.jpg'
    orden = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{ANCHO}x{ALTO}', '-r', str(fps), '-i', '-']
    if a.voz: orden += ['-ss', f'{f0 / fps:.3f}', '-i', a.voz]
    orden += ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23', '-pix_fmt', 'yuv420p', '-t', f'{n / fps:.3f}']
    if a.voz: orden += ['-c:a', 'aac', '-b:a', '128k']
    ff = subprocess.Popen(orden + [mp4], stdin=subprocess.PIPE)
    k = max(1, min(a.hoja, n)); elegidos = {f0 + round(j * (n - 1) / max(1, k - 1)) for j in range(k)}; muestras = []
    for i in range(f0, f1 + 1):
        im = dibujar_cuadro(i, cor, textos, sin_voz=not a.voz)
        if i in elegidos: muestras.append(im)
        ff.stdin.write(im.tobytes())
    ff.stdin.close(); cod = ff.wait()
    if cod: print(f'NO SALIÓ · ffmpeg terminó con {cod}'); sys.exit(1)
    hoja_de_contacto(muestras, hoja)
    print(f'ANIMÁTICA · {n} fotogramas a {fps} f/s ({n / fps:.1f} s), {"con voz" if a.voz else "PROVISIONAL: sin voz"}, {len(textos)} textos, '
          f'{len(cor["marcas"])} eventos, {"con" if cor["descenso"] else "sin"} regla de profundidad · {time.time() - t0:.0f} s')
    print(mp4); print(hoja)


if __name__ == '__main__':
    main()
