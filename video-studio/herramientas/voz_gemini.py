#!/usr/bin/env python3
"""Toma de voz de Tin y Tan: el guion entero en UN pedido, dos voces, un estilo por línea (0 dólares; solo biblioteca estándar).

Uso:
  python herramientas/voz_gemini.py <proyecto> [--tramos 1-12] [--sufijo _b1]     guion y estilos de 02_prompt/partitura.json
  python herramientas/voz_gemini.py --prueba <carpeta de salida>                 texto de prueba fijo, sin secretos
  python herramientas/voz_gemini.py <proyecto> --respaldo                        voz local (Kokoro), pasaje entero, sin red
  python herramientas/voz_gemini.py --cuenta                                     pedidos gastados hoy
Añadir --en-seco para ver el pedido armado sin enviarlo (no gasta).

Decisiones del dueño (2026-12-08, `REGLAS_CEREBRO.md`): modelo `gemini-3.8-flash-tts`, nivel gratuito; Tin = Puck, Tan = Kore;
la voz se genera por programa; el guion entero en un pedido con un estilo por línea; nunca se enlaza una clave de pago.
Forma de la llamada: `estudios/2026-12-08_voz_de_nivel_alto_sin_costo.md`, 5e, y la página del servicio leída el 2026-12-08
(POST /v1beta/interactions; un elemento de `content` por turno con `speech_metadata`; respuesta WAV 24 kHz mono en base64).

Reglas que el programa hace cumplir:
  - La clave se lee de la variable GEMINI_API_KEY (del proceso o del usuario de Windows). No se imprime ni se escribe nunca.
  - Cuenta de pedidos del día en ~/.video_studio/pedidos_voz_gemini.json (día del Pacífico, que es cuando se renueva la
    cuota). Tope 10 al día y 3 por minuto: al llegar, se niega. Cada pedido ENVIADO cuenta, salga bien o mal.
  - Sin reintentos: si el servicio falla, se informa y se decide (otro pedido, o --respaldo). Un fallo no es una factura.
  - Antes de enviar: cada línea con quién, texto y estilo de 2 a 4 palabras; hasta 2 personajes; `revisar_texto.py` sin errores.
  - Si ya existe la toma de salida, se niega (una sola generación por pieza): rehacerla pide el sí del dueño y `--rehacer`.
Lo que NO comprueba (lo responde quien lanza el pedido): que el texto no lleve secretos del universo ni datos personales
(el nivel gratuito lo lee Google), que la clave sea gratuita y sin tarjeta, y cómo suena (lo oye una persona).
La línea infantil no usa este servicio (cláusula de menores sin aclarar): el programa se niega con canales infantiles.

Deja `05_audio/toma_voz<sufijo>.wav` (no va al repositorio) y `toma_voz<sufijo>.json` (turnos, duración, sha256, consumo).
"""
import base64, datetime, hashlib, json, os, pathlib, subprocess, sys, tempfile, time, urllib.error, urllib.request, wave

MODELO = 'gemini-3.8-flash-tts'
URL = 'https://generativelanguage.googleapis.com/v1beta/interactions'
VOCES = {'tin': 'Puck', 'tan': 'Kore'}
LOCALES = {'tin': ('am_fenrir', 1.0), 'tan': ('af_sarah', 0.9)}          # respaldo: las del piloto v1
TOPE_DIA, TOPE_MIN = 10, 3
PPM = (150, 190)          # palabras por minuto de la toma entera, sin acelerar (decisión devuelta al Motor por el dueño, 2026-12-08)
CUENTA = pathlib.Path.home() / '.video_studio' / 'pedidos_voz_gemini.json'
PY_LOCAL = pathlib.Path('C:/Users/HP/voces_locales/venv/Scripts/python.exe')
PRUEBA = [('tan', 'Okay, quick question. How far can you throw that pencil?', 'curious, teasing'),
          ('tin', 'Far enough that it always comes back. Watch this.', 'confident, playful'),
          ('tan', 'That was not far. That was a loop around the lamp.', 'dry, amused'),
          ('tin', 'A loop still counts. Ask the pencil.', 'mock serious')]


def clave():
    k = os.environ.get('GEMINI_API_KEY')
    if not k and sys.platform == 'win32':
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, 'Environment') as h: k = winreg.QueryValueEx(h, 'GEMINI_API_KEY')[0]
        except OSError: k = None
    return k


def hoy():          # día del Pacífico (UTC−8, sin horario de verano: como mucho adelanta el cambio de día una hora)
    return (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=8)).strftime('%Y-%m-%d')


def cuenta():
    d = json.loads(CUENTA.read_text(encoding='utf-8')) if CUENTA.exists() else {}
    return d, [t for t in d.get(hoy(), [])]


def anotar(d):
    d.setdefault(hoy(), []).append(time.time()); CUENTA.parent.mkdir(exist_ok=True)
    CUENTA.write_text(json.dumps({k: v for k, v in d.items() if k >= hoy()}), encoding='utf-8')


def turnos_de(par, rango):
    t = []
    for tr in par.get('tramos') or []:
        if rango and not rango[0] <= tr['n'] <= rango[1]: continue
        v = tr.get('voz') or []
        for l in (v if isinstance(v, list) else [v]):
            if l.get('texto'): t.append((str(l.get('quien', '')).lower(), l['texto'].strip(), (l.get('estilo') or '').strip(), tr['n']))
    return t


def revisar(turnos, aqui):
    malas = []
    if not turnos: malas.append('no hay líneas de voz')
    if len({q for q, *_ in turnos}) > 2: malas.append('más de 2 personajes en una toma (el servicio admite 2)')
    for i, (q, tx, es, *_) in enumerate(turnos, 1):
        if q not in VOCES: malas.append(f'línea {i}: «{q}» no tiene voz aprobada (solo tin y tan)')
        if not 2 <= len(es.replace(',', ' ').split()) <= 4: malas.append(f'línea {i}: el estilo «{es}» no tiene de 2 a 4 palabras')
    for a, b in zip(turnos, turnos[1:]):
        if a[2] and a[2] == b[2]: malas.append(f'dos líneas seguidas con el mismo estilo «{a[2]}» (regla 9 de la partitura)')
    with tempfile.TemporaryDirectory() as tmp:          # ortografía, nombres propios y cifras: un error de guion no debe costar un pedido
        f = pathlib.Path(tmp) / 'voz.txt'; f.write_text('\n'.join(tx for _, tx, *_ in turnos) + '\n', encoding='utf-8')
        r = subprocess.run([sys.executable, str(aqui / 'revisar_texto.py'), str(f), '--idioma', 'en'], capture_output=True, text=True, encoding='utf-8', errors='replace')
        if r.returncode: malas.append('revisar_texto.py: ' + ' | '.join(l.strip() for l in (r.stdout + r.stderr).splitlines() if l.strip())[-500:])
    return malas


def pedido(turnos):
    quienes = sorted({q for q, *_ in turnos})
    return {'model': MODELO,
            'input': [{'type': 'user_input', 'content': [{'type': 'text', 'text': tx, 'annotations': [{'type': 'speech_metadata', 'speaker': q.capitalize(), 'style': es}]} for q, tx, es, *_ in turnos]}],
            'response_format': {'type': 'audio'},
            'generation_config': {'speech_config': {'speakers': [{'speaker': q.capitalize(), 'voice': VOCES[q]} for q in quienes]}}}


def enviar(cuerpo, k):
    req = urllib.request.Request(URL, data=json.dumps(cuerpo).encode('utf-8'), headers={'x-goog-api-key': k, 'Content-Type': 'application/json'}, method='POST')
    try:
        with urllib.request.urlopen(req, timeout=300) as r: resp = json.loads(r.read().decode('utf-8'))
    except urllib.error.HTTPError as e:
        txt = e.read().decode('utf-8', 'replace')[:600].replace(k, '***')
        sys.exit(f'VOZ: el servicio respondió {e.code}. {txt}\nNo se reintenta. Si es la cuota (429) o el servicio cambió: --respaldo (voz local por pasaje entero); nunca una clave de pago.')
    except (urllib.error.URLError, TimeoutError) as e:
        sys.exit(f'VOZ: no hubo respuesta ({type(e).__name__}). El pedido puede haber contado. No se reintenta sin decidirlo.')
    audio = [c['data'] for s in resp.get('steps', []) if s.get('type') == 'model_output' for c in s.get('content', []) if c.get('type') == 'audio' and c.get('data')]
    if not audio: sys.exit('VOZ: la respuesta no trae audio. Claves de la respuesta: ' + ', '.join(sorted(resp)))
    return base64.b64decode(audio[-1]), resp.get('usage')


def local(turnos, sal):
    """Respaldo sin red: Kokoro, el pasaje entero de corrido con 0,3 s entre líneas. No tiene estilo por línea."""
    if not PY_LOCAL.exists(): sys.exit(f'VOZ: no está la voz local en {PY_LOCAL.parent.parent}')
    codigo = ("import sys,json,numpy as np,soundfile as sf\nfrom kokoro import KPipeline\np=KPipeline(lang_code='a');SR=24000\n"
              "T=json.load(open(sys.argv[1],encoding='utf-8'));V=json.load(open(sys.argv[2],encoding='utf-8'));o=[]\n"
              "for q,t,*_ in T:\n a=np.concatenate([np.asarray(z) for _,_,z in p(t,voice=V[q][0],speed=V[q][1])]);o+=[a,np.zeros(int(SR*0.3))]\n"
              "x=np.concatenate(o[:-1]);sf.write(sys.argv[3],x/(abs(x).max()+1e-9)*0.9,SR,subtype='PCM_16')\n")
    with tempfile.TemporaryDirectory() as tmp:
        a, b = pathlib.Path(tmp) / 't.json', pathlib.Path(tmp) / 'v.json'
        a.write_text(json.dumps(turnos), encoding='utf-8'); b.write_text(json.dumps(LOCALES), encoding='utf-8')
        r = subprocess.run([str(PY_LOCAL), '-c', codigo, str(a), str(b), str(sal)], capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode: sys.exit('VOZ: falló la voz local: ' + r.stderr.strip()[-400:])


def main():
    a = sys.argv[1:]
    try: sys.stdout.reconfigure(encoding='utf-8')
    except Exception: pass
    if not a: sys.exit(__doc__)
    aqui = pathlib.Path(__file__).resolve().parent; d, gastados = cuenta()
    if '--cuenta' in a: print(f'VOZ: {len(gastados)} de {TOPE_DIA} pedidos gastados hoy ({hoy()}, día del Pacífico)'); return
    suf = a[a.index('--sufijo') + 1] if '--sufijo' in a else ''
    if '--prueba' in a:
        turnos = [(q, t, e, 0) for q, t, e in PRUEBA]; sal_dir = pathlib.Path(a[a.index('--prueba') + 1]); origen = 'texto de prueba fijo'
    else:
        pdir = aqui.parent / 'proyectos' / a[0]; pf = pdir / '02_prompt' / 'partitura.json'
        if not pf.exists(): sys.exit(f'VOZ: falta {pf} (la voz sale de la partitura: texto, quién y voz.estilo por línea)')
        if 'granja' in str(pdir).lower() or (pdir / 'ficha_pedagogica.md').exists(): sys.exit('VOZ: la línea infantil no usa este servicio (REGLAS_CEREBRO.md, 2026-12-08)')
        rango = tuple(int(x) for x in a[a.index('--tramos') + 1].split('-')) if '--tramos' in a else None
        turnos = turnos_de(json.loads(pf.read_text(encoding='utf-8')), rango); sal_dir = pdir / '05_audio'; origen = str(pf.relative_to(aqui.parent)).replace('\\', '/')
    malas = revisar(turnos, aqui)
    if malas: sys.exit('VOZ: NO SE ENVÍA · ' + ' | '.join(malas))
    sal_dir.mkdir(parents=True, exist_ok=True); sal = sal_dir / f'toma_voz{suf}.wav'
    if sal.exists() and '--rehacer' not in a: sys.exit(f'VOZ: ya existe {sal.name}. Una sola generación por pieza: rehacerla pide el sí del dueño (--rehacer) u otro --sufijo.')
    palabras = sum(len(t.split()) for _, t, *_ in turnos)
    print(f'VOZ: {len(turnos)} líneas, {palabras} palabras (≈ {palabras / 170 * 60:.0f} s a 170 palabras por minuto) · {origen}')
    if '--respaldo' in a:
        local(turnos, sal); motor, uso = 'kokoro local (respaldo, sin estilo por línea)', None
    else:
        cuerpo = pedido(turnos)
        if '--en-seco' in a: print(json.dumps(cuerpo, ensure_ascii=False, indent=1)); print('VOZ: en seco, no se envió nada'); return
        if len(gastados) >= TOPE_DIA: sys.exit(f'VOZ: ya se gastaron los {TOPE_DIA} pedidos gratuitos de hoy. Mañana, o --respaldo. Nunca una clave de pago.')
        if len([t for t in gastados if time.time() - t < 60]) >= TOPE_MIN: sys.exit(f'VOZ: {TOPE_MIN} pedidos en el último minuto; se espera un minuto.')
        k = clave()
        if not k: sys.exit('VOZ: no hay GEMINI_API_KEY en el entorno. La crea el dueño (gratuita, sin tarjeta) como variable de su usuario; no se pega en ningún chat ni archivo.')
        anotar(d); datos, uso = enviar(cuerpo, k); sal.write_bytes(datos); motor = MODELO
        print(f'VOZ: pedido {len(gastados) + 1} de {TOPE_DIA} de hoy')
    with wave.open(str(sal), 'rb') as w: dur = w.getnframes() / w.getframerate(); sr = w.getframerate()
    info = {'motor': motor, 'voces': {q: (VOCES if motor == MODELO else {k: v[0] for k, v in LOCALES.items()})[q] for q in sorted({q for q, *_ in turnos})}, 'fecha': datetime.datetime.now().strftime('%Y-%m-%d %H:%M'),
            'origen': origen, 'archivo': sal.name, 'sha256': hashlib.sha256(sal.read_bytes()).hexdigest(), 'duracion_s': round(dur, 2), 'palabras_por_minuto': round(palabras / dur * 60), 'hz': sr, 'consumo': uso,
            'turnos': [{'n': i, 'tramo': tr, 'quien': q, 'texto': t, 'estilo': e} for i, (q, t, e, tr) in enumerate(turnos, 1)]}
    (sal_dir / f'toma_voz{suf}.json').write_text(json.dumps(info, ensure_ascii=False, indent=1) + '\n', encoding='utf-8', newline='\n')
    ppm = palabras / dur * 60
    if not PPM[0] <= ppm <= PPM[1]: print(f'AVISO   la toma va a {ppm:.0f} palabras por minuto; el rango es {PPM[0]}–{PPM[1]}. No se vuelve a generar: se corrige en edición lo justo para entrar y se anota en COORDINACION.md.')
    print(f'VOZ: {sal} · {dur:.1f} s · {ppm:.0f} palabras por minuto · {motor}. Sigue: revisar_voz.py (texto) y medir_voz.py; la oye una persona antes de usarla.')


if __name__ == '__main__':
    main()
