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
    print(f"PRUEBA DE CONTROLES: {'PASA' if ok else 'NO PASA'} ({n} casos fallidos, {t_n} casos de tolerancia)"); sys.exit(0 if ok else 1)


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

    def caso(tmp, fondos, luz=None, planos=(0,), papel=(), z_rival=-1.0):
        """fondos: color de fondo por fotograma; luz: fotograma desde el que aparece una mancha clara lejos del rival."""
        c = pathlib.Path(tmp); (c / 'fotogramas').mkdir()
        for f, col in enumerate(fondos):
            im = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(im); d.ellipse((140, 140, 220, 220), fill=FUCSIA)
            if luz is not None and f >= luz: d.ellipse((430, 120, 520, 210), fill=(240, 240, 240))
            im.save(c / 'fotogramas' / f'f_{f:04d}.jpg', quality=95, subsampling=0)
        ev = {'medidas': {'personajes': {'contactos': []}, 'planos': [{'f0': x} for x in planos], 'jugadas': [{'k': 1, 'pega': 'tin', 'recibe': 'duda'}],
                          'papel': [{'color': '#F3E9D2', 'z': -1.9, 'medios': [[f, 0.5] for f in papel]}]}}
        (c / 'eventos.json').write_text(json.dumps(ev), encoding='utf-8')
        (c / 'pistas.json').write_text(json.dumps([{'f': f, 'duda': {'v': 1, 'pos': [0, 60, z_rival]}} for f in range(len(fondos))]), encoding='utf-8')
        return c

    N = (0, 0, 0); ok, n = True, 0
    pruebas = [
        ('contraste: 3 fotogramas seguidos bajo 3:1 se toleran', True, dict(fondos=[N] * 8 + [GRIS] * 3 + [N] * 9), 'contraste'),
        ('contraste: 4 fotogramas seguidos bajo 3:1 fallan', False, dict(fondos=[N] * 8 + [GRIS] * 4 + [N] * 8), 'contraste'),
        ('apariciones: luz nueva en un corte de cámara se exime', True, dict(fondos=[N] * 12, luz=6, planos=(0, 6)), 'apariciones'),
        ('apariciones: la misma luz nueva sin corte falla', False, dict(fondos=[N] * 12, luz=6), 'apariciones'),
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
    return ok, n

if __name__ == '__main__':
    main()
