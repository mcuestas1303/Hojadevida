#!/usr/bin/env python3
"""Mide el ritmo de un video ya hecho (una referencia o una pieza nuestra) con la misma vara: 0 créditos.

Uso: python herramientas/medir_referencia.py VIDEO.mp4 [--subs VIDEO.en.json3] [--hoja hoja.jpg] [--json salida.json]

Para qué: la orden del Motor (9b.3) pide topes medidos en las referencias y no opinados. Este programa da, de cualquier
mp4, las mismas cuentas que `partitura_medida.py` da de un render nuestro, para poder compararlos.
El video de un tercero NO se copia al repositorio: se mide y se guarda solo el número.

Qué mide (todo a 320x180 y 30 fotogramas por segundo; necesita ffmpeg, numpy y PIL):
  imagen quieta     parte del tiempo con menos del 2 % del cuadro cambiando (misma definición que el diagnóstico del
                    piloto: umbral 12/255) y el tramo quieto más largo, en segundos
                    «en rachas de medio segundo»: lo mismo contando solo los tramos quietos de 0,5 s o más (una
                    animación dibujada a 12 o 15 imágenes por segundo repite fotogramas y eso no es imagen quieta)
  cortes            cambios de plano (salto de más del 40 % del cuadro que no se repite en el fotograma siguiente);
                    duración de plano mediana, p10 y p90
  golpes de imagen  picos de movimiento (más del 15 % del cuadro, separados 0,3 s o más) + cortes. ES UN SUSTITUTO: en
                    nuestros renders el golpe sale de `eventos.json`; en un video ajeno solo se ve el salto de imagen
  golpes de sonido  subidas bruscas del nivel (6 dB o más sobre los 100 ms anteriores, por encima de -35 dBFS, separadas
                    0,25 s o más)
  por 10 s          mediana, p10 (el respiro) y p90 (la ráfaga) de los golpes en ventanas de 10 s
  silencio          parte del tiempo con el sonido por debajo de -45 dBFS y el silencio más largo
  voz               solo si se dan subtítulos automáticos (`--subs`, formato json3 de YouTube): parte del tiempo con
                    palabras y el hueco más largo entre palabras. Sin subtítulos no se afirma nada de la voz
  zona en movimiento  alto (p5 a p95 de las filas que cambian) dividido por el alto del cuadro, mediana de los
                    fotogramas con movimiento parcial. SUSTITUTO del tamaño del sujeto: vale con fondo quieto
`--hoja` guarda 24 fotogramas repartidos para leer a ojo el tamaño del sujeto (fuera del repositorio).
"""
import argparse, json, subprocess, sys
import numpy as np

W, H, FPS, SR = 320, 180, 30, 16000


def rachas(mask):
    """Largo de la racha más larga de True."""
    mejor = act = 0
    for v in mask:
        act = act + 1 if v else 0
        mejor = max(mejor, act)
    return mejor


def rachas_largas(mask, minimo):
    """Largos (en fotogramas) de las rachas de True de al menos `minimo`."""
    out, act = [], 0
    for v in list(mask) + [False]:
        if v: act += 1
        else:
            if act >= minimo: out.append(act)
            act = 0
    return out


def imagen(video, hoja=None):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', video, '-vf', f'fps={FPS},scale={W}:{H}', '-pix_fmt', 'gray',
                          '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
    prev, frac, alto, n = None, [], [], 0
    guardar = []
    while True:
        b = p.stdout.read(W * H)
        if len(b) < W * H: break
        a = np.frombuffer(b, np.uint8).astype(np.int16).reshape(H, W)
        if prev is not None:
            m = np.abs(a - prev) > 12
            f = float(m.mean()); frac.append(f)
            if 0.002 < f < 0.30:
                filas = np.nonzero(m.any(axis=1))[0]
                if len(filas) > 3:
                    alto.append((np.percentile(filas, 95) - np.percentile(filas, 5)) / H)
            else:
                alto.append(np.nan)
        prev = a; n += 1
    p.wait()
    frac = np.array(frac)
    # cortes: salto grande que no sigue (un barrido o una explosión siguen varios fotogramas)
    cortes = []
    for i in range(1, len(frac) - 1):
        if frac[i] > 0.40 and frac[i] > 3 * max(frac[i - 1], 0.01) and frac[i] > 3 * max(frac[i + 1], 0.01):
            if not cortes or i - cortes[-1] >= 5: cortes.append(i)
    # picos de movimiento
    picos = []
    for i in range(1, len(frac) - 1):
        if frac[i] > 0.15 and frac[i] >= frac[i - 1] and frac[i] > frac[i + 1]:
            if not picos or i - picos[-1] >= int(0.3 * FPS): picos.append(i)
    golpes = sorted(set(picos) | set(cortes))
    if hoja:
        from PIL import Image
        dur = n / FPS; cols, fil = 6, 4
        lienzo = Image.new('RGB', (cols * 320, fil * 180))
        for k in range(cols * fil):
            t = dur * (k + 0.5) / (cols * fil)
            raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.2f}', '-i', video, '-frames:v', '1', '-vf',
                                  'scale=320:180', '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-'], capture_output=True).stdout
            if len(raw) == 320 * 180 * 3:
                lienzo.paste(Image.frombytes('RGB', (320, 180), raw), ((k % cols) * 320, (k // cols) * 180))
        lienzo.save(hoja, quality=85)
    return n, frac, cortes, golpes, np.array(alto)


def sonido(video):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', video, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'],
                         capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float64) / 32768
    v = SR // 50                                   # ventanas de 20 ms
    k = len(x) // v
    if k < 10: return None
    rms = np.sqrt((x[:k * v].reshape(k, v) ** 2).mean(axis=1) + 1e-12)
    db = 20 * np.log10(rms + 1e-9)
    onsets = []
    for i in range(5, k):
        antes = 20 * np.log10(np.sqrt((rms[i - 5:i] ** 2).mean()) + 1e-9)
        if db[i] > -35 and db[i] - antes >= 6 and (not onsets or i - onsets[-1] >= 13): onsets.append(i)
    callado = db < -45
    return {'silencio_pct': round(100 * float(callado.mean()), 1), 'silencio_mas_largo_s': round(rachas(callado) / 50, 2),
            'nivel_medio_db': round(float(db.mean()), 1), 'nivel_p10_db': round(float(np.percentile(db, 10)), 1),
            'nivel_p90_db': round(float(np.percentile(db, 90)), 1)}, [o / 50 for o in onsets]


def voz(subs, dur):
    d = json.load(open(subs, encoding='utf-8'))
    t = []
    for e in d.get('events', []):
        for s in e.get('segs') or []:
            w = s.get('utf8', '').strip()
            if w and not w.startswith('['): t.append((e.get('tStartMs', 0) + s.get('tOffsetMs', 0)) / 1000)
    t = sorted(set(t))
    if len(t) < 5: return {'palabras': len(t)}
    cubierto, hueco = 0.0, max(t[0], dur - t[-1])
    for a, b in zip(t, t[1:]):
        cubierto += min(b - a, 0.6); hueco = max(hueco, b - a - 0.6)
    huecos = sorted((b - a - 0.6 for a, b in zip(t, t[1:]) if b - a > 1.6), reverse=True)
    return {'palabras': len(t), 'voz_pct': round(100 * cubierto / dur, 1), 'hueco_mas_largo_s': round(hueco, 1),
            'huecos_de_mas_de_1s': len(huecos), 'hueco_p90_s': round(float(np.percentile(huecos, 90)), 1) if huecos else 0,
            'palabras_por_min': round(60 * len(t) / dur)}


def por_10s(tiempos, dur):
    n = max(1, int(dur // 10))
    c = np.histogram(tiempos, bins=n, range=(0, n * 10))[0]
    return {'mediana': float(np.median(c)), 'p10': float(np.percentile(c, 10)), 'p90': float(np.percentile(c, 90)),
            'maximo': int(c.max()), 'ventanas_en_cero': int((c == 0).sum()), 'ventanas': int(n)}


def main():
    ap = argparse.ArgumentParser(description='Medidas de ritmo de un video ya hecho')
    ap.add_argument('video'); ap.add_argument('--subs'); ap.add_argument('--hoja'); ap.add_argument('--json')
    a = ap.parse_args()
    n, frac, cortes, golpes, alto = imagen(a.video, a.hoja)
    dur = n / FPS
    quieto = frac < 0.02
    planos = np.diff([0] + cortes + [len(frac)]) / FPS
    r = {'video': a.video.replace('\\', '/').split('/')[-1], 'duracion_s': round(dur, 1),
         'imagen_quieta_pct': round(100 * float(quieto.mean()), 1), 'imagen_quieta_mas_larga_s': round(rachas(quieto) / FPS, 2),
         'quieta_en_rachas_de_medio_s_pct': round(100 * sum(rachas_largas(quieto, FPS // 2)) / len(frac), 1),
         'rachas_quietas_de_mas_de_2s': len(rachas_largas(quieto, 2 * FPS)),
         'cuadro_en_movimiento_mediana_pct': round(100 * float(np.median(frac)), 1),
         'cortes': len(cortes), 'cortes_por_min': round(60 * len(cortes) / dur, 1),
         'plano_s': {'mediana': round(float(np.median(planos)), 2), 'p10': round(float(np.percentile(planos, 10)), 2),
                     'p90': round(float(np.percentile(planos, 90)), 2), 'maximo': round(float(planos.max()), 1)},
         'golpes_imagen_10s': por_10s([g / FPS for g in golpes], dur),
         'zona_en_movimiento_alto_pct': round(100 * float(np.nanmedian(alto)), 1) if np.isfinite(alto).any() else None}
    s = sonido(a.video)
    if s:
        r['sonido'] = s[0]; r['golpes_sonido_10s'] = por_10s(s[1], dur)
    if a.subs: r['voz'] = voz(a.subs, dur)
    txt = json.dumps(r, ensure_ascii=False, indent=1)
    if a.json: open(a.json, 'w', encoding='utf-8', newline='\n').write(txt + '\n')
    try: sys.stdout.reconfigure(encoding='utf-8')
    except Exception: pass
    print(txt)


if __name__ == '__main__':
    main()
