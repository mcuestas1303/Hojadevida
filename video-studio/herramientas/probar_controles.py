#!/usr/bin/env python3
"""Prueba de los controles contra el banco de casos fallidos (0 créditos, segundos).

Uso: python herramientas/probar_controles.py

Cada carpeta de `herramientas/casos_fallidos/` guarda las medidas (`eventos.json.gz`, `pistas.json.gz`) de una pieza que
falló de verdad y un `espera.json` con los textos que el control DEBE seguir diciendo en NO PASA. Si alguien afloja un
control (una exención nueva, un tope más alto) y el caso deja de fallar, esto lo dice. Regla (dueño, 2026-12-06): quien
encuentra un fallo que un programa puede ver guarda aquí el caso antes de corregir la pieza; quien toca un control corre esto.
`control_previo.py` lo corre siempre primero.
"""
import gzip, json, pathlib, shutil, subprocess, sys, tempfile

def main():
    aqui = pathlib.Path(__file__).resolve().parent; ok = True; n = 0
    for caso in sorted((aqui / 'casos_fallidos').glob('*/espera.json')):
        esp = json.loads(caso.read_text(encoding='utf-8')); n += 1
        with tempfile.TemporaryDirectory() as tmp:
            for z in caso.parent.glob('*.json.gz'):
                with gzip.open(z, 'rb') as a, open(pathlib.Path(tmp) / z.name[:-3], 'wb') as b: shutil.copyfileobj(a, b)
            r = subprocess.run([sys.executable, str(aqui / esp['control']), tmp], capture_output=True, text=True, encoding='utf-8', errors='replace')
        malas = [l for l in r.stdout.splitlines() if l.startswith('NO PASA')]
        for texto in esp['debe_fallar']:
            visto = any(texto in l for l in malas); ok = ok and visto
            print(('SIGUE VIENDO · ' if visto else 'NO LO VE · ') + f"{caso.parent.name}: {texto}")
    t_ok, t_n = tolerancias(aqui); ok = ok and t_ok
    v_ok, v_n = exenciones_de_voz(aqui); ok = ok and v_ok; t_n += v_n
    q_ok, q_n = rachas_quietas(aqui); ok = ok and q_ok; t_n += q_n
    p_ok, p_n = pedidos_dibujados(aqui); ok = ok and p_ok; t_n += p_n
    m_ok, m_n = mezcla_de_partes(aqui); ok = ok and m_ok; t_n += m_n
    g_ok, g_n = guion_por_acciones(aqui); ok = ok and g_ok; t_n += g_n
    r_ok, r_n = regla_de_la_animatica(aqui); ok = ok and r_ok; t_n += r_n
    print(f"PRUEBA DE CONTROLES: {'PASA' if ok else 'NO PASA'} ({n} casos fallidos, {t_n} casos de tolerancia)"); sys.exit(0 if ok else 1)


def regla_de_la_animatica(aqui):
    """La regla de profundidad de la animática (y de la composición) es lineal: el cursor cae en la fila de su profundidad."""
    sys.path.insert(0, str(aqui)); import animatica as an
    from PIL import Image
    MAX, caja = 10935, (900, 100, 912, 500); cur = {}
    for m in (0, 200, MAX):
        cur[m] = an.regla_de_profundidad(Image.new('RGB', (960, 540)), m, [0, 200, 1000, MAX], MAX, caja=caja)
    pruebas = [
        ('regla: 0 m cae en el tope y el máximo en el fondo de la barra', cur[0]['y_cursor'] == 100 and cur[MAX]['y_cursor'] == 500),
        ('regla: 200 m cae en su fila lineal (7 px de 400) y la franja con luz ocupa menos del 2 % del alto', cur[200]['y_cursor'] == 107 and cur[200]['y_luz'] == 107 and (cur[200]['y_luz'] - 100) / 400 < 0.02),
        ('regla: las marcas no se mueven aunque sus cifras se corran para no pisarse', [y for _, y, _ in cur[0]['marcas']] == [100, 107, 137, 500] and len({c for _, _, c in cur[0]['marcas']}) == 4),
        ('regla: cifras con punto de millar y «≈»', an.metros_texto(10935) == '≈ 10.935 m' and an.metros_texto(1000) == '≈ 1.000 m' and an.metros_texto(0) == '0 m'),
    ]
    for nombre, bien in pruebas: print(('TOLERANCIA BIEN · ' if bien else 'TOLERANCIA ROTA · ') + nombre)
    return all(b for _, b in pruebas), len(pruebas)


def guion_por_acciones(aqui):
    """`compilar_guion.mjs` (E2 y E4, 2026-12-09): el ejemplo compila; al correr una línea de voz se mueven solas las acciones
    ancladas a ella y no las demás (sin tocar el archivo de acciones); y un verbo, un ancla o un campo desconocidos NO COMPILAN."""
    node = shutil.which('node') or next((c for c in ['C:/Program Files/nodejs/node.exe'] if pathlib.Path(c).exists()), None)
    if not node: print('AVISO · guion por acciones: no encuentro node; sus casos no se corrieron'); return True, 0
    comp = aqui / 'compilar_guion.mjs'; ej = aqui.parent / 'motor_de_accion' / 'guiones' / 'acciones'; ok = True; n = 0
    corre = lambda *a: subprocess.run([node, str(comp), *map(str, a)], capture_output=True, text=True, encoding='utf-8', errors='replace')
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        toma = lambda corre2: {'lineas': [{'n': 1, 'f0': 8, 'f1': 146, 'texto': 'uno dos tres'}, {'n': 2, 'f0': 161 + corre2, 'f1': 262 + corre2, 'texto': 'cuatro cinco'}, {'n': 3, 'f0': 270 + corre2, 'f1': 410 + corre2, 'texto': 'seis'}]}
        res = []
        for d in (0, 10):
            (tmp / f't{d}.json').write_text(json.dumps(toma(d)), encoding='utf-8'); r = corre(ej / 'prueba_e2_piloto_t01_t02.pieza.json', '--tiempos', tmp / f't{d}.json', '--json')
            res.append(json.loads(r.stdout) if r.returncode == 0 else None)
        a, b = res
        en = lambda x, esc, i, campo: x['PIEZA']['escenas'][esc]['acciones'][i][campo]
        pruebas = [('guion por acciones: el ejemplo (tramos 1 y 2 del piloto) compila', a is not None and b is not None)]
        if a and b:
            pruebas += [('guion por acciones: correr la voz 10 fotogramas mueve 10 las marcas ancladas a ella', all(b['marcas'][k] - a['marcas'][k] == 10 for k in a['marcas'])),
                        ('guion por acciones: lo anclado a la línea 1 no se mueve', en(a, 0, 6, 'en') == en(b, 0, 6, 'en') == 58),
                        ('guion por acciones: la escena siguiente empieza 10 fotogramas después', b['PIEZA']['escenas'][1]['f0'] - a['PIEZA']['escenas'][1]['f0'] == 10)]
        r = corre(ej / 'prueba_e2_piloto_t01_t02_v2.pieza.json', '--tiempos', tmp / 't0.json', '--json'); v2 = json.loads(r.stdout) if r.returncode == 0 else None
        pruebas.append(('guion por acciones: la toma «entra» se expande (22 acciones escritas dan 27 al motor) y las omisiones quedan encendidas',
                        bool(v2) and sum(len(e['acciones']) for e in v2['PIEZA']['escenas']) == 27 and v2['PIEZA']['omisiones'] is True and a is not None and a['PIEZA']['omisiones'] is False))
        r = corre(ej / 'oceano_provisional.pieza.json', '--json'); oc = json.loads(r.stdout) if r.returncode == 0 else None
        pruebas.append(('guion por acciones: el océano provisional compila con sus 7 paradas (tomas `descenso` y `parada`)', bool(oc) and sum(x['verbo'] == 'profundidad' for e in oc['PIEZA']['escenas'] for x in e['acciones']) == 7))
        esc = lambda acc: ((tmp / 'e.json').write_text(json.dumps({'id': 'e', 'voz': [1], 'acciones': [acc]}), encoding='utf-8'), (tmp / 'p.json').write_text(json.dumps({'id': 'p', 'escenas': ['e.json']}), encoding='utf-8'), corre(tmp / 'p.json', '--tiempos', tmp / 't0.json', '--json'))[2]
        for nombre, acc, texto in [('un verbo desconocido', {'verbo': 'teletransportar', 'quien': 'tin'}, 'verbo desconocido «teletransportar»'),
                                   ('una toma desconocida', {'toma': 'persecucion', 'quien': 'tin'}, 'toma desconocida «persecucion»'),
                                   ('un campo que la toma no conoce', {'toma': 'entra', 'quien': 'tin', 'a': [0, 0], 'prisa': 1}, 'no conoce el campo «prisa»'),
                                   ('un ancla a una línea que la toma no tiene', {'verbo': 'pose', 'quien': 'tin', 'en': 'voz:9+4', 'pose': 'guardia'}, 'no tiene la línea 9'),
                                   ('un ancla mal escrita', {'verbo': 'pose', 'quien': 'tin', 'en': 'cuando quiera', 'pose': 'guardia'}, 'ancla mal escrita'),
                                   ('un campo que el verbo no conoce', {'verbo': 'pose', 'quien': 'tin', 'en': 'voz:1', 'pose': 'guardia', 'rapidez': 3}, 'no conoce el campo «rapidez»'),
                                   ('una pose del banco que es de otro personaje', {'verbo': 'pose', 'quien': 'tin', 'en': 'voz:1', 'pose': 'GES-tan-E09-3'}, 'es de tan, no de tin'),
                                   ('una pose que no está en el banco', {'verbo': 'pose', 'quien': 'tin', 'en': 'voz:1', 'pose': 'POS-no-existe'}, 'no está en el banco')]:
            r = esc(acc); pruebas.append((f'guion por acciones: NO COMPILA con {nombre}', r.returncode == 1 and texto in r.stdout))
    for nombre, bien in pruebas: n += 1; ok = ok and bien; print(('TOLERANCIA BIEN · ' if bien else 'TOLERANCIA ROTA · ') + nombre)
    return ok, n


def mezcla_de_partes(aqui):
    """`control_de_mezcla.py` (Motor, 2026-12-09): «parte pintada sola = misma parte dentro de la pieza entera». Un tramo repintado
    solo se pega en el render viejo si sus guardas (24 antes, 12 después; aquí 6 y 4) son idénticas byte a byte, y, donde se pide,
    si las cabezas no cambiaron. Los fotogramas se dibujan aquí mismo."""
    from PIL import Image, ImageDraw
    W, H, N, R0, R1 = 320, 180, 40, 20, 29

    def cuadro(f, corre=0, nuevo=False):
        im = Image.new('RGB', (W, H), (0, 0, 0)); d = ImageDraw.Draw(im); d.ellipse((60 + corre, 50, 100 + corre, 90), fill=(240, 232, 210)); d.rectangle((200, 20 + f, 230, 40 + f), fill=(90, 160, 150))
        if nuevo: d.ellipse((250, 100, 300, 150), fill=(230, 120, 40))          # lo que el guion nuevo agrega, lejos de la cabeza
        return im
    pista = lambda f, c=(80, 70): {'f': f, 'tin': {'v': 1, 'c': list(c), 'r': 20, 'k': [80, 120]}}

    def corre(rango=(R0, R1), mala=None, corrida=0, falta=None, cajas=False, cabeza=0, otra_pista=False, hasta=None):
        """mala: fotograma de guarda que el parcial pinta con la cabeza corrida `corrida` px; cabeza: px que se corre la cabeza
        dentro del rango; devuelve (líneas NO PASA, código, bytes del primer fotograma del rango en la mezcla: 'parcial'/'viejo')."""
        with tempfile.TemporaryDirectory() as tmp:
            t = pathlib.Path(tmp); v, p, m = t / 'viejo', t / 'parcial', t / 'mezcla'; (v / 'fotogramas').mkdir(parents=True); (p / 'fotogramas').mkdir(parents=True)
            for f in range(hasta or N): cuadro(f).save(v / 'fotogramas' / f'f_{f:04d}.jpg', quality=95, subsampling=0)
            for f in range(max(0, rango[0] - 6), min((hasta or N) - 1, rango[1] + 4) + 1):
                if f == falta: continue
                dentro = rango[0] <= f <= rango[1]
                cuadro(f, corre=cabeza if dentro else (corrida if f == mala else 0), nuevo=dentro).save(p / 'fotogramas' / f'f_{f:04d}.jpg', quality=95, subsampling=0)
            (v / 'pistas.json').write_text(json.dumps([pista(f) for f in range(N)]), encoding='utf-8')
            (p / 'pistas.json').write_text(json.dumps([pista(f, (83, 70) if otra_pista and f == rango[0] + 2 else (80, 70)) for f in range(N)]), encoding='utf-8')
            r = subprocess.run([sys.executable, str(aqui / 'control_de_mezcla.py'), str(v), str(p), '--rangos', f'{rango[0]}-{rango[1]}', '--entrada', '6', '--salida', '4', '--mezcla', str(m)]
                               + (['--cajas', f'{rango[0]}-{rango[1]}'] if cajas else []), capture_output=True, text=True, encoding='utf-8', errors='replace')
            n = f'f_{rango[0]:04d}.jpg'; b = (m / 'fotogramas' / n).read_bytes() if (m / 'fotogramas' / n).exists() else b''
            de = 'parcial' if b == (p / 'fotogramas' / n).read_bytes() else 'viejo' if b == (v / 'fotogramas' / n).read_bytes() else 'nada'
            entera = len(list((m / 'fotogramas').glob('f_*.jpg'))) == (hasta or N)
        return [l for l in r.stdout.splitlines() if l.startswith('NO PASA')], r.returncode, de, entera

    pruebas = [          # (nombre, debe pasar, texto de la falla, de dónde sale el rango en la mezcla, argumentos)
        ('mezcla: guardas idénticas byte a byte → el rango se toma del parcial y la pieza queda entera', True, None, 'parcial', dict()),
        ('mezcla: un fotograma de la guarda de entrada con la cabeza corrida 1 px → ese rango no se mezcla', False, 'guarda de entrada: 1 de 6 fotogramas no son idénticos byte a byte', 'viejo', dict(mala=17, corrida=1)),
        ('mezcla: un fotograma de la guarda de salida distinto → ese rango no se mezcla', False, 'guarda de salida: 1 de 4 fotogramas no son idénticos byte a byte', 'viejo', dict(mala=31, corrida=1)),
        ('mezcla: al parcial le falta un fotograma de guarda → no se da por buena', False, 'guarda de entrada: falta f15', 'viejo', dict(falta=15)),
        ('mezcla: al parcial le falta un fotograma del rango → no se mezcla', False, 'al parcial le faltan 1 fotogramas del rango', 'viejo', dict(falta=24)),
        ('mezcla: un rango que llega al último fotograma pasa sin guarda de salida', True, None, 'parcial', dict(rango=(30, 39))),
        ('mezcla con cajas: lo nuevo lejos de la cabeza y la cabeza igual → pasa', True, None, 'parcial', dict(cajas=True)),
        ('mezcla con cajas: la cabeza corrida 1 px dentro del rango → ese rango no se mezcla', False, 'la cabeza de tin difiere del render viejo', 'viejo', dict(cajas=True, cabeza=1)),
        ('mezcla con cajas: pistas distintas a las del render viejo → no se puede comparar y no se mezcla', False, 'las pistas de tin no son las del render viejo', 'viejo', dict(cajas=True, otra_pista=True)),
    ]
    ok = True
    for nombre, debe_pasar, texto, origen, k in pruebas:
        malas, cod, de, entera = corre(**k); pasa = not malas and cod == 0
        bien = pasa == debe_pasar and cod in (0, 1) and de == origen and entera and (texto is None or any(texto in l for l in malas)); ok = ok and bien
        print(('TOLERANCIA BIEN · ' if bien else 'TOLERANCIA ROTA · ') + nombre + ('' if bien else f" (dio {'PASA' if pasa else 'NO PASA'}, salida {cod}, rango tomado de {de}, entera {entera}: {malas[:2]})"))
    return ok, len(pruebas)


def pedidos_dibujados(aqui):
    """`control_de_pedidos.py` (Motor, 2026-12-08): lo que la partitura declara tiene que estar en lo que el motor midió, y en su
    tramo. Medidas escritas aquí mismo; el caso real (piloto v2 sin fuego) está en `casos_fallidos/`."""
    TR = [{'n': 1, 'fotogramas': [0, 100]}, {'n': 2, 'fotogramas': [100, 200]}, {'n': 3, 'fotogramas': [200, 300]}]

    def corre(pedidos, efectos=None, laminas=(), marcas=(), golpes=(), encoge=None, sin_rastro=False):
        with tempfile.TemporaryDirectory() as tmp:
            c = pathlib.Path(tmp); med = {'laminas': [{'nombre': n, 'visto': list(range(a, b))} for n, a, b in laminas], 'jugadas': [{'k': k} for k in golpes]}
            if not sin_rastro: med['efectos'] = efectos or {}
            (c / 'eventos.json').write_text(json.dumps({'fps': 30, 'cuadros': 300, 'eventos': [{'nombre': n, 'cuadro': f} for n, f in marcas], 'medidas': med}), encoding='utf-8')
            (c / 'pistas.json').write_text(json.dumps([{'f': f, 'duda': {'v': 1, 'esc': 0.3 if encoge is not None and f >= encoge else 1.0}} for f in range(300)]), encoding='utf-8')
            (c / 'partitura.json').write_text(json.dumps({'codigo': 'TIN-X', 'tramos': TR, 'pedidos_canal': pedidos}), encoding='utf-8')
            r = subprocess.run([sys.executable, str(aqui / 'control_de_pedidos.py'), tmp], capture_output=True, text=True, encoding='utf-8', errors='replace')
        return [l for l in r.stdout.splitlines() if l.startswith('NO PASA')], r.returncode

    A4 = {'A4': {'tramos': [1, 2]}}
    pruebas = [          # (nombre, debe pasar, texto que la falla debe traer, argumentos)
        ('pedidos: fuego y humo dibujados en sus tramos pasan', True, None, dict(pedidos=A4, efectos={'llama': [20, 21], 'humoC': [150]})),
        ('pedidos: A4 declarado y solo humo (el piloto v2) falla diciendo que falta fuego', False, 'pedido A4 (fuego y humo): falta fuego en el guion', dict(pedidos=A4, efectos={'humoC': [20, 150]})),
        ('pedidos: el fuego fuera de los tramos declarados no cuenta', False, 'pedido A4 (fuego y humo): falta fuego en el guion', dict(pedidos=A4, efectos={'fuego': [250], 'humoC': [20, 150]})),
        ('pedidos: un tramo declarado sin fuego ni humo falla y dice cuál', False, 'falta en el guion en el tramo 2 (f100–f200)', dict(pedidos=A4, efectos={'fuego': [20], 'humo': [30]})),
        ('pedidos: con detalle por efecto, el fuego se exige en el tramo que la partitura nombra', False, 'falta fuego en el guion en el tramo 2 (f100–f200)', dict(pedidos={'A4': {'tramos': [1, 2], 'efectos': {'fuego': [1, 2], 'humo': [2]}}}, efectos={'fuego': [20], 'humo': [150]})),
        ('pedidos: una lámina de llamas a la vista en el tramo cuenta como fuego', True, None, dict(pedidos=A4, laminas=[('llamas_del_sol', 10, 60)], efectos={'humo': [150]})),
        ('pedidos: la lámina «sonda» no es una onda (A6 sin explosión ni implosión falla)', False, 'pedido A6 (explosión e implosión): falta en el guion en el tramo 3', dict(pedidos={'A6': {'tramos': [3]}}, laminas=[('sonda', 200, 300)])),
        ('pedidos: un personaje que se encoge de golpe en el tramo es la implosión (A6 pasa)', True, None, dict(pedidos={'A6': {'tramos': [3]}}, encoge=250)),
        ('pedidos: choque con marca pero sin reacción del mundo falla', False, 'pedido A5 (choque): falta en el guion en el tramo 2', dict(pedidos={'A5': {'tramos': [2]}}, marcas=[('choque', 150)])),
        ('pedidos: choque con marca y lámina de marca en el tramo pasa', True, None, dict(pedidos={'A5': {'tramos': [2]}}, marcas=[('choque', 150)], laminas=[('marca_del_choque', 150, 300)])),
        ('pedidos: un golpe sin su marca de sonido pegada falla (A7)', False, 'golpes sin marca de sonido pegada a su fotograma (contacto en f150)', dict(pedidos={'A7': {'tramos': [1, 2]}}, golpes=[50, 150], marcas=[('golpe', 49), ('golpe', 140)])),
        ('pedidos: el daño que se borra antes del último tramo falla (A8)', False, 'el daño no se queda hasta el último tramo 3 (f200–f300)', dict(pedidos={'A8': {'tramos': [2]}}, laminas=[('marca_del_choque', 150, 190)])),
        ('pedidos: el daño que llega al último tramo y deja un cierre de color pasa (A8)', True, None, dict(pedidos={'A8': {'tramos': [2]}}, laminas=[('marca_del_choque', 150, 260)])),
        ('pedidos: una grieta del suelo se queda hasta el final (A8 pasa)', True, None, dict(pedidos={'A8': {'tramos': [2, 3]}}, efectos={'grieta': [150]})),
        ('pedidos: una medida sin rastro de efectos no se da por buena', False, 'la medida no trae «medidas.efectos»', dict(pedidos=A4, sin_rastro=True)),
    ]
    ok = True
    for nombre, debe_pasar, texto, k in pruebas:
        malas, cod = corre(**k); pasa = not malas and cod == 0
        bien = pasa == debe_pasar and cod in (0, 1) and (texto is None or any(texto in l for l in malas)); ok = ok and bien
        print(('TOLERANCIA BIEN · ' if bien else 'TOLERANCIA ROTA · ') + nombre + ('' if bien else f" (dio {'PASA' if pasa else 'NO PASA'}, salida {cod}: {malas[:2]})"))
    return ok, len(pruebas)


def rachas_quietas(aqui):
    """Imagen quieta de `partitura_medida.py` (Motor, 2026-12-08): ninguna racha de más del tope fuera de las ventanas de freno
    escritas (`ventana_quieta`). El piloto v2 traía 4,8 y 5,4 s quietos en los tramos de cierre y 4,2 s en un tramo con silencio de
    voz escrito, y el control no decía nada: el cierre y el silencio de VOZ eximían también a la IMAGEN. Las medidas se escriben
    aquí mismo (`movimiento.json` con la parte del cuadro que cambia): nada binario y ningún fotograma."""
    FPS, N = 30, 600

    def corre(quieto, tramos):
        """quieto: lista de (f0, f1) sin movimiento; devuelve las líneas NO PASA de imagen quieta."""
        with tempfile.TemporaryDirectory() as tmp:
            c = pathlib.Path(tmp); frac = [0.2] * (N - 1)
            for a, b in quieto: frac[a:b] = [0.0] * (b - a)
            (c / 'eventos.json').write_text(json.dumps({'fps': FPS, 'cuadros': N, 'medidas': {}}), encoding='utf-8')
            (c / 'movimiento.json').write_text(json.dumps({'frac': frac, 'cada': 5, 'luz': [0.5] * (N // 5 + 1), 'sat': [0.5] * (N // 5 + 1)}), encoding='utf-8')
            (c / 'partitura.json').write_text(json.dumps({'topes': {'imagen_quieta_s': 4}, 'tramos': tramos}), encoding='utf-8')
            r = subprocess.run([sys.executable, str(aqui / 'partitura_medida.py'), tmp], capture_output=True, text=True, encoding='utf-8', errors='replace')
        return [l for l in r.stdout.splitlines() if l.startswith('NO PASA') and 'imagen quieta' in l], r.returncode

    T = lambda **k: [{'n': 1, 'fotogramas': [0, 300]}, {'n': 2, 'fotogramas': [300, N], **k}]
    pruebas = [          # (nombre, debe pasar, rachas quietas, tramos)
        ('imagen quieta: 3,9 s seguidos pasan (tope 4 s)', True, [(320, 437)], T()),
        ('imagen quieta: 4,5 s seguidos fallan', False, [(320, 455)], T()),
        ('imagen quieta: 4,5 s en un tramo de cierre fallan (el cierre no exime la imagen)', False, [(320, 455)], T(paso='cierre')),
        ('imagen quieta: 4,5 s en un tramo con silencio de voz escrito fallan (el silencio no exime la imagen)', False, [(320, 455)], T(sonido={'silencio_s': 4.5})),
        ('imagen quieta: 5 s con 2 s dentro de la ventana quieta escrita pasan (3 s fuera)', True, [(320, 470)], T(ventana_quieta=[410, 470])),
        ('imagen quieta: 7 s con una ventana de 2 s en medio fallan (2,5 + 2,5 s fuera: la ventana no parte la racha)', False, [(320, 530)], T(ventana_quieta=[395, 455])),
        ('imagen quieta: 5 s que cruzan de un tramo a otro fallan', False, [(225, 375)], T()),
    ]
    ok = True
    for nombre, debe_pasar, quieto, tramos in pruebas:
        malas, cod = corre(quieto, tramos); pasa = not malas and cod == 0; bien = pasa == debe_pasar and (cod in (0, 1)); ok = ok and bien
        print(('TOLERANCIA BIEN · ' if bien else 'TOLERANCIA ROTA · ') + nombre + ('' if bien else f" (dio {'PASA' if pasa else 'NO PASA'}, salida {cod})"))
    return ok, len(pruebas)


def exenciones_de_voz(aqui):
    """La exención por oído de una toma y la excepción con nombre de una línea corta valen solo para lo que nombran (Motor, 2026-12-08)."""
    sys.path.insert(0, str(aqui)); import control_de_voz as cv
    D1, D2 = "SOBRA: «they're»", 'CAMBIA: guion «laniakea» → se oye «lenny ikayah»'
    oido = {'sha256': 'a' * 64, 'escucho': 'dueño', 'fecha': '2026-12-08', 'diferencias': [D1, D2]}
    exc = lambda e: cv.excepciones({'tramos': [{'voz': {'linea': 18, 'excepcion_linea_minima': e}}]})
    pruebas = [
        ('oído: la misma toma y las mismas palabras quedan eximidas', cv.exime_toma([D1, D2], oido, 'a' * 64)[0] == []),
        ('oído: con otro sha (otra toma) no exime', cv.exime_toma([D1, D2], oido, 'b' * 64)[0] == [D1, D2]),
        ('oído: otra palabra no queda eximida', cv.exime_toma([D1, 'CAMBIA: guion «oort» → se oye «oot»'], oido, 'a' * 64)[0] == ['CAMBIA: guion «oort» → se oye «oot»']),
        ('oído: sin quién la oyó o sin fecha no exime', cv.exime_toma([D1], {**oido, 'escucho': ''}, 'a' * 64)[0] == [D1] and cv.exime_toma([D1], {**oido, 'fecha': None}, 'a' * 64)[0] == [D1]),
        ('oído: sin entrada «toma» no exime', cv.exime_toma([D1], None, 'a' * 64)[0] == [D1]),
        ('línea corta: la excepción completa (motivo, decide, fecha) vale para su línea', list(exc({'motivo': 'm', 'decide': 'Motor', 'fecha': '2026-12-08'})) == ['18']),
        ('línea corta: la excepción sin motivo, sin quién decide o sin fecha no vale', not exc({'motivo': '', 'decide': 'Motor', 'fecha': '2026-12-08'}) and not exc({'motivo': 'm', 'fecha': '2026-12-08'}) and not exc(True)),
    ]
    for nombre, bien in pruebas: print(('TOLERANCIA BIEN · ' if bien else 'TOLERANCIA ROTA · ') + nombre)
    return all(b for _, b in pruebas), len(pruebas)


def tolerancias(aqui):
    """Cada tolerancia del control de imagen tiene un caso que DEBE pasar y uno que DEBE fallar (Motor, 2026-12-06: «aflojaste tres
    controles sobre tu propia pieza»). Los fotogramas se dibujan aquí mismo: nada binario en el repositorio."""
    from PIL import Image, ImageDraw
    sys.path.insert(0, str(aqui)); import control_empalme as ce
    FUCSIA, GRIS, W, H = (236, 64, 200), (150, 144, 130), 640, 360

    def caso(tmp, fondos, luz=None, planos=(0,), papel=(), z_rival=-1.0, dibuja=None, pista=None):
        """fondos: color de fondo por fotograma; luz: fotograma desde el que aparece una mancha clara lejos del rival;
        dibuja(d, f): dibujo propio del caso sobre cada fotograma; pista(f): lo que `pistas.json` dice de los personajes en f."""
        c = pathlib.Path(tmp); (c / 'fotogramas').mkdir()
        for f, col in enumerate(fondos):
            im = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(im); d.ellipse((140, 140, 220, 220), fill=FUCSIA)
            if luz is not None and f >= luz: d.ellipse((430, 120, 520, 210), fill=(240, 240, 240))
            if dibuja: dibuja(d, f)
            im.save(c / 'fotogramas' / f'f_{f:04d}.jpg', quality=95, subsampling=0)
        ev = {'medidas': {'personajes': {'contactos': []}, 'planos': [{'f0': x} for x in planos], 'jugadas': [{'k': 1, 'pega': 'tin', 'recibe': 'duda'}],
                          'papel': [{'color': '#F3E9D2', 'z': -1.9, 'medios': [[f, 0.5] for f in papel]}]}}
        (c / 'eventos.json').write_text(json.dumps(ev), encoding='utf-8')
        (c / 'pistas.json').write_text(json.dumps([{'f': f, 'duda': {'v': 1, 'pos': [0, 60, z_rival]}, **(pista(f) if pista else {})} for f in range(len(fondos))]), encoding='utf-8')
        return c

    N = (0, 0, 0); ok, n = True, 0
    CLARO = (240, 240, 240)
    # un disco que entra por la derecha: `asoma` px ya dentro en su primer fotograma (el 4) y `v` px más por fotograma
    disco = lambda asoma, v: (lambda d, f: f >= 4 and d.ellipse((W - asoma - v * (f - 4), 60, W - asoma - v * (f - 4) + 240, 300), fill=CLARO))
    # un personaje dibujado (cabeza y un brazo) con sus puntos en las pistas; el brazo baja hasta `gira` y desde ahí apunta a la derecha
    def tin(gira=None, mancha=None):
        mano = lambda f: [540, 178] if gira is not None and f >= gira else [400, 270]
        def dib(d, f):
            d.ellipse((360, 90, 440, 170), fill=CLARO); d.line((400, 178, *mano(f)), fill=CLARO, width=16)
            if mancha is not None and f >= mancha: d.ellipse((424, 196, 456, 228), fill=CLARO)
        return dict(dibuja=dib, pista=lambda f: {'tin': {'v': 1, 'r': 40, 'c': [400, 130], 'k': [400, 200], 'm': mano(f)}})
    pruebas = [
        ('contraste: 3 fotogramas seguidos bajo 3:1 se toleran', True, dict(fondos=[N] * 8 + [GRIS] * 3 + [N] * 9), 'contraste'),
        ('contraste: 4 fotogramas seguidos bajo 3:1 fallan', False, dict(fondos=[N] * 8 + [GRIS] * 4 + [N] * 8), 'contraste'),
        ('apariciones: luz nueva en un corte de cámara se exime', True, dict(fondos=[N] * 12, luz=6, planos=(0, 6)), 'apariciones'),
        ('apariciones: la misma luz nueva sin corte falla', False, dict(fondos=[N] * 12, luz=6), 'apariciones'),
        ('apariciones: lo que nace ya asomado en el borde y apenas avanza falla (Júpiter y el Sol del piloto v2)', False, dict(fondos=[N] * 12, dibuja=disco(45, 1)), 'apariciones'),
        ('apariciones: lo que nace pegado al borde y se queda quieto falla', False, dict(fondos=[N] * 12, dibuja=disco(45, 0)), 'apariciones'),
        ('apariciones: un personaje que ya estaba y mueve el brazo de golpe no es aparición', True, dict(fondos=[N] * 12, **tin(gira=6)), 'apariciones'),
        ('apariciones: luz nueva en la zona de un personaje que no se movió falla', False, dict(fondos=[N] * 12, **tin(mancha=6)), 'apariciones'),
        ('apariciones: el mismo brazo sin pistas del personaje (nadie dice que ya estaba) falla', False, dict(fondos=[N] * 12, dibuja=tin(gira=6)['dibuja']), 'apariciones'),
        ('telón: rival tapado detrás del telón, dentro del plano de cierre, no cuenta', True, dict(fondos=[N] * 4 + [GRIS] * 12, planos=(0, 2), papel=range(4, 16), z_rival=-2.3), 'contraste'),
        ('telón: el mismo rival tapado fuera del plano de cierre falla', False, dict(fondos=[N] * 4 + [GRIS] * 8 + [N] * 8, planos=(0, 14), papel=range(4, 12), z_rival=-2.3), 'contraste'),
        ('telón: rival DELANTE del telón a medio fundir falla aunque sea el cierre', False, dict(fondos=[N] * 4 + [GRIS] * 12, planos=(0, 2), papel=range(4, 16), z_rival=-1.0), 'contraste'),
    ]
    for nombre, debe_pasar, k, que in pruebas:
        with tempfile.TemporaryDirectory() as tmp:
            c = caso(tmp, **k)
            pasa = (not ce.contraste(c, 0, None)[2]) if que == 'contraste' else (not ce.apariciones(c, 0, None)[0])
        bien = pasa == debe_pasar; ok = ok and bien; n += 1
        print(('TOLERANCIA BIEN · ' if bien else 'TOLERANCIA ROTA · ') + nombre + ('' if bien else f" (dio {'PASA' if pasa else 'NO PASA'})"))
    # lo descontado no queda callado (Motor, 2026-12-08): el salto de pose sale como AVISO con fotograma, personaje, píxeles y %; lo no descontado no avisa
    for nombre, k, espera in [('apariciones: el salto de pose descontado sale como AVISO (fotograma 6, tin, píxeles y % del cuadro)', tin(gira=6), True),
                              ('apariciones: un personaje quieto no da aviso de salto (no se descontó nada)', tin(mancha=6), False)]:
        with tempfile.TemporaryDirectory() as tmp:
            malos, _, saltos = ce.apariciones(caso(tmp, fondos=[N] * 12, **k), 0, None)
        lineas = [ce.texto_salto(x) for x in saltos]
        bien = (len(saltos) == 1 and saltos[0]['f'] == 6 and saltos[0]['quien'] == 'tin' and saltos[0]['px_480'] > 14 and saltos[0]['pct'] > 0.25 and not malos
                and lineas[0].startswith('AVISO · salto de pose descontado en f6: tin se movió ') and '% del cuadro descontado' in lineas[0]) if espera else (not saltos and bool(malos))
        ok = ok and bien; n += 1
        print(('TOLERANCIA BIEN · ' if bien else 'TOLERANCIA ROTA · ') + nombre + ('' if bien else f' (saltos: {saltos}; fallas: {malos})'))
    return ok, n

if __name__ == '__main__':
    main()
