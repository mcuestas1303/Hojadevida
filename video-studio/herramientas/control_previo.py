#!/usr/bin/env python3
"""Control previo: UNA sola orden que corre todos los controles automáticos de una pieza del motor de acción (0 créditos).

Uso: python herramientas/control_previo.py <proyecto> <carpeta del render>

Regla (dueño, 2026-12-06: «identifiques qué es lo que está causando esos problemas y sistematices los procesos»):
  1. Medida en seco (`SECO=1 node render.js …`, ≈ 3 min para 84 s de video): este control debe decir LISTO PARA EL RENDER.
     Sin eso no se lanza el render largo.
  2. Render largo: este control, sobre la misma carpeta ya con fotogramas, debe decir LISTO PARA FIRMAS.
     Sin eso no se pide ninguna firma ni se compone la pieza para presentarla.
Corre, en orden: control_de_personajes (geometría: 16 puntos), control_de_textos (tarjetas y subtítulos contra personajes) y,
si la carpeta tiene todos los fotogramas, control_empalme --laminas (imagen: contraste y apariciones) y control_de_forma
(tono plano de apertura y cierre, con el `forma.json` del proyecto). Deja el resultado en <carpeta>/control_previo.json.
Con `02_prompt/partitura.json` suma los topes de la orden (`topes_de_arranque.json`, o los de la partitura): forma de la voz
(línea mínima y silencio de voz, en `control_de_voz.py`), partitura medida (silencio de voz, racha de imagen quieta, golpes),
pedidos del canal dibujados (`control_de_pedidos.py`: que el guion dibuje cada pedido A4 a A8 declarado, y en su tramo) y
sonido callado de la mezcla (`05_audio/medidas_audio.json`).
Todo fallo que una firma o el dueño encuentren y que un programa pueda ver se agrega aquí antes de corregir la pieza.
"""
import re, json, pathlib, subprocess, sys

def main():
    if len(sys.argv) < 3: sys.exit(__doc__)
    aqui = pathlib.Path(__file__).resolve().parent; proyecto, carpeta = sys.argv[1], pathlib.Path(sys.argv[2])
    pdir = aqui.parent / 'proyectos' / proyecto
    if not pdir.is_dir(): sys.exit(f'CONTROL PREVIO: no existe el proyecto «{proyecto}» en proyectos/ (se pasa el nombre de la carpeta, sin ruta). Sin proyecto no se cruzan la orden, los textos ni la forma.')
    cuadros = json.load(open(carpeta / 'eventos.json', encoding='utf-8'))['cuadros']
    con_imagen = len(list((carpeta / 'fotogramas').glob('f_*.jpg'))) >= cuadros
    pasos = [('traje', [aqui / 'control_de_traje.py']), ('personajes', [aqui / 'control_de_personajes.py', carpeta])]          # traje: Tin y Tan sin contorno ni traje (dueño, 2026-12-11)
    if (pdir / '05_audio' / 'linea_de_tiempo.json').exists(): pasos.insert(0, ('voz', [aqui / 'control_de_voz.py', proyecto]))          # cada línea contra su texto, antes del render (≈ 2 min)
    if (pdir / 'codigo' / 'video.py').exists(): pasos.append(('textos', [aqui / 'control_de_textos.py', proyecto, carpeta]))
    if (pdir / '02_prompt' / 'partitura.json').exists(): pasos.append(('partitura', [aqui / 'partitura_medida.py', carpeta, '--proyecto', proyecto]))          # golpes y silencio de voz en seco; imagen quieta cuando hay fotogramas
    if (pdir / '02_prompt' / 'partitura.json').exists(): pasos.append(('pedidos', [aqui / 'control_de_pedidos.py', carpeta, '--proyecto', proyecto]))          # lo declarado (A4 a A8) contra lo que el motor midió: que el guion lo dibuje y en su tramo (piloto v2: dos renders sin fuego)
    if con_imagen:
        pasos.append(('destellos', [aqui / 'control_de_destellos.py', carpeta]))          # antes del empalme: tarda 1 min y el empalme 12
        pasos.append(('empalme', [aqui / 'control_empalme.py', carpeta, '--laminas']))
        if (pdir / 'forma.json').exists(): pasos.append(('forma', [aqui / 'control_de_forma.py', carpeta, pdir / 'forma.json']))
    res, ok = {}, True
    # 0. los controles mismos: cada caso fallido guardado debe seguir dando NO PASA (nadie afloja un control sin que se note)
    r = subprocess.run([sys.executable, str(aqui / 'probar_controles.py')], capture_output=True, text=True, encoding='utf-8', errors='replace')
    pasa = r.returncode == 0; ok = ok and pasa; res['controles_contra_casos_fallidos'] = {'pasa': pasa, 'fallas': [l for l in r.stdout.splitlines() if l.startswith('NO ')]}
    print(('PASA    ' if pasa else 'NO PASA ') + 'los controles siguen viendo los casos fallidos guardados'); [print('   ' + l) for l in res['controles_contra_casos_fallidos']['fallas']]
    # 0a. la pieza contra la orden del Motor: quién hace cada jugada y las cuentas (herramientas/cruzar_orden.py, del Motor)
    rec = pdir / 'receta.json'
    if rec.exists() and (aqui / 'cruzar_orden.py').exists():
        texto = rec.read_text(encoding='utf-8'); orden = None
        cod = (re.search(r'"codigo"\s*:\s*"([^"]+)"', texto) or [None, None])[1]          # con código propio se cruza solo la orden de ese código: la receta del océano nombra TIN-EN-L-001 al pasar y tomaba la orden del piloto (2026-12-18)
        for c in sorted((aqui.parent / 'comercial').glob('*.cruce.json')):          # la orden cuyo código nombra la receta
            k = json.load(open(c, encoding='utf-8')).get('codigo') or 'sin-codigo'
            if (k == cod) if cod else (k in texto): orden = c
        if orden:
            orden_args = [sys.executable, str(aqui / 'cruzar_orden.py'), str(orden), '--receta', str(rec)] + (['--forma', str(pdir / 'forma.json')] if (pdir / 'forma.json').exists() else [])
            r = subprocess.run(orden_args, capture_output=True, text=True, encoding='utf-8', errors='replace')
            pasa = r.returncode == 0; ok = ok and pasa; res['orden'] = {'pasa': pasa, 'fallas': [l.strip() for l in r.stdout.splitlines() if 'NO PASA ·' in l]}
            print(('PASA    ' if pasa else 'NO PASA ') + 'la receta y las cuentas coinciden con la orden del Motor'); [print('   ' + l[:400]) for l in res['orden']['fallas']]
        else: print('AVISO   no hay orden cruzable (comercial/*.cruce.json) para este proyecto: se le pide al Motor')
    # 0b. observaciones abiertas de firmas anteriores: las marcadas «bloquea» frenan (antes quedaban en un informe y se olvidaban)
    pen = pdir / '07_revision' / 'pendientes.md'
    if pen.exists():
        abiertas = [l.strip() for l in pen.read_text(encoding='utf-8').splitlines() if l.strip().startswith('- [ ]')]
        bloq = [l for l in abiertas if 'bloquea' in l.lower()]; ok = ok and not bloq; res['pendientes'] = {'pasa': not bloq, 'abiertas': abiertas}
        print(('PASA    ' if not bloq else 'NO PASA ') + f'observaciones abiertas: {len(abiertas)} ({len(bloq)} bloquean)'); [print('   ' + l[:300]) for l in abiertas]
    # 0c. costo del ciclo: una medida en seco lenta es la primera causa de las vueltas largas
    ev = json.load(open(carpeta / 'eventos.json', encoding='utf-8'))
    if ev.get('seco') and ev.get('segundos') and ev['segundos'] / max(1, cuadros) > 0.25:
        print(f"AVISO   la medida en seco tardó {ev['segundos']} s ({ev['segundos'] / cuadros:.2f} s por fotograma; meta 0,1). Algo pinta de más: se arregla antes de seguir midiendo.")
    # 0d. sonido callado de la mezcla contra el tope (piloto v1: 25 % por la música de pulso y vacío). Solo en piezas con partitura.
    ma = pdir / '05_audio' / 'medidas_audio.json'
    if (pdir / '02_prompt' / 'partitura.json').exists():
        arr = json.load(open(aqui / 'topes_de_arranque.json', encoding='utf-8')); m = json.load(open(ma, encoding='utf-8')) if ma.exists() else {}
        if 'sonido_callado_pct' not in m: print('AVISO   la mezcla no trae la medida de sonido callado (se rehace con sonido_canal.py antes de firmas)')
        else:
            pasa = m['sonido_callado_pct'] <= arr['sonido_callado_pct'] and m['sonido_callado_mas_largo_s'] <= arr['sonido_callado_s']; ok = ok and pasa
            res['sonido_callado'] = {'pasa': pasa, 'pct': m['sonido_callado_pct'], 'mas_largo_s': m['sonido_callado_mas_largo_s']}
            print(('PASA    ' if pasa else 'NO PASA ') + f"sonido callado {m['sonido_callado_pct']} % del tiempo, el más largo {m['sonido_callado_mas_largo_s']} s (tope {arr['sonido_callado_pct']} % y {arr['sonido_callado_s']} s, fuera de silencios escritos)")
        # 0e. pedidos del canal declarados en la partitura (el piloto v2 se escribió sin ellos porque la orden no los nombraba)
        par = json.load(open(pdir / '02_prompt' / 'partitura.json', encoding='utf-8')); dec = par.get('pedidos_canal') or {}
        if str(par.get('codigo', '')).startswith('TIN-'):
            faltan_p = [x for x in arr['pedidos_canal']['obligatorios'] if not dec.get(x)]; ok = ok and not faltan_p; res['pedidos_canal'] = {'pasa': not faltan_p, 'faltan': faltan_p}
            print(('PASA    ' if not faltan_p else 'NO PASA ') + 'pedidos del canal declarados en la partitura' + ('' if not faltan_p else ': faltan ' + ', '.join(faltan_p) + ' (PARAMETROS.md, sección 7: ninguna prueba a medias)'))
    else: print('AVISO   el proyecto no tiene 02_prompt/partitura.json: sin topes de voz, imagen quieta ni sonido callado. Toda pieza nueva la lleva (dueño, 2026-12-07).')
    for nombre, orden in pasos:
        r = subprocess.run([sys.executable, *map(str, orden)], capture_output=True, text=True, encoding='utf-8', errors='replace')
        malas = [l for l in r.stdout.splitlines() if l.startswith('NO PASA')]
        pasa = r.returncode == 0 and not malas; ok = ok and pasa; res[nombre] = {'pasa': pasa, 'fallas': malas}
        avisos = [l for l in r.stdout.splitlines() if l.startswith('AVISO')] if nombre == 'empalme' else []          # lo que el empalme descuenta (saltos de pose) no queda callado: se imprime y se guarda para la firma de animación
        if avisos: res[nombre]['avisos'] = avisos
        print(('PASA    ' if pasa else 'NO PASA ') + nombre)
        for l in malas: print('   ' + l[:600])
        for l in avisos: print('   ' + l[:600])
        if r.returncode != 0 and not malas: print('   ' + (r.stderr or r.stdout).strip()[-600:])
    faltan = [] if con_imagen else ['empalme', 'forma']
    estado = ('LISTO PARA FIRMAS' if con_imagen else 'LISTO PARA EL RENDER (faltan los controles de imagen: ' + ', '.join(faltan) + ')') if ok else 'NO PASA: se corrige y se vuelve a medir en seco'
    json.dump({'proyecto': proyecto, 'cuadros': cuadros, 'con_imagen': con_imagen, 'pasa': ok, 'controles': res}, open(carpeta / 'control_previo.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
    print('CONTROL PREVIO: ' + estado); sys.exit(0 if ok else 1)

if __name__ == '__main__':
    main()
