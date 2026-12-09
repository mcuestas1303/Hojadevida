#!/usr/bin/env python3
"""Control de pedidos del canal: lo que la partitura declara (A4 a A8), ¿el guion lo dibuja, y en el tramo que dice? (0 créditos)

Uso: python herramientas/control_de_pedidos.py <carpeta de la medida en seco o del render> [--proyecto <nombre>]

Origen (Motor, 2026-12-08; `metodo/registro_de_fallos.md`): el piloto TIN-EN-L-001 v2 pasó dos renders sin fuego aunque la
partitura declaraba el pedido A4 («llamas y humo del Sol (4) y de la estrella gigante (5)»). El control previo solo miraba que
la partitura DECLARARA el pedido; nadie miraba que el guion lo DIBUJARA. Continuidad lo encontró recién en la firma.

No lee el texto del guion: lee lo que el motor midió al correr (`eventos.json`, se saca en seco en ≈ 4 min):
  medidas.efectos   rastro del motor: tipo de efecto → fotogramas en que se soltó o estuvo a la vista (partículas de `soltar`:
                    fuego, chispa, humo, polvo…; `onda` e `implosion` del suelo; `grieta`, `mancha`, `quemadura`, `rotura`;
                    `llama` y `bola` de `fuego_plano.js`). Lo escribe `motor_de_accion/escena.html` desde el 2026-12-09.
  medidas.laminas   cada lámina con los fotogramas en que estuvo en cuadro (`visto`); cuenta por su NOMBRE (ver límites)
  eventos           marcas de sonido del guion y de las jugadas (`golpe`, `choque`, `implosion`…)
  medidas.jugadas   fotograma de contacto de cada golpe (`k`)
  pistas.json       tamaño de cada personaje por fotograma (una implosión se ve como un personaje que se encoge de golpe)
y `partitura.json` (en la carpeta o en <proyecto>/02_prompt/): `pedidos_canal` con los tramos de cada pedido y `tramos`.

Qué pide cada pedido (PARAMETROS.md del canal Tin & Tan, sección 7). «En el tramo» = dentro de sus fotogramas:
  A4 fuego y humo   hay FUEGO en al menos uno de los tramos declarados y HUMO en al menos uno, y ningún tramo declarado queda
                    sin fuego ni humo. Si la partitura detalla `"efectos": {"fuego": [4, 5], "humo": [5, 7]}` se exige cada
                    efecto en cada tramo que nombra.
  A5 choque         en cada tramo declarado: una marca de choque (`choque`, `caida`) Y una reacción del mundo (grieta, mancha,
                    onda, polvo, rotura, o una lámina de marca/grieta/arruga a la vista).
  A6 explosión e implosión   en cada tramo declarado: una explosión (onda hacia afuera, bola de fuego, lámina de onda o
                    estallido) o una implosión (onda hacia adentro, lámina de implosión, o un personaje a la vista que se
                    encoge 40 % o más en 10 fotogramas o menos). Con `"efectos": {"explosion": [5], "implosion": [11]}`, cada uno.
  A7 sonido de golpe   cada golpe con contacto dentro de los tramos declarados tiene su marca de sonido en el fotograma del
                    contacto o el anterior (nunca antes), y cada tramo declarado tiene al menos un golpe.
  A8 daño en el mundo   en cada tramo declarado hay daño a la vista (calcomanía del suelo ya hecha, o lámina de marca, grieta,
                    pliegue, rotura) y sigue a la vista dentro del último tramo del video («se queda hasta el final»; no se
                    exige el último fotograma: el cierre puede ser un plano de color, que mide `control_de_forma.py`).
Los demás pedidos (A16, A17, A18) no son un dibujo: `control_previo.py` sigue comprobando solo que estén declarados.

Límites, a propósito: ve que el efecto EXISTE y CUÁNDO, no que se lea en un celular, ni dónde está en el cuadro, ni si
pertenece al Sol o a la estrella. Una lámina cuenta por su nombre (`llamas_del_sol`, `humo_…`, `marca_del_choque`): un nombre
que no diga qué es no se reconoce, y un nombre que mienta engaña al control. El sonido (A7) se comprueba por la marca, no por la
mezcla. Sale con 1 si falta algo. La firma de continuidad sigue mirando la imagen.
"""
import json, pathlib, re, sys

PEDIDOS = ('A4', 'A5', 'A6', 'A7', 'A8')
NOMBRE = {'A4': 'fuego y humo', 'A5': 'choque', 'A6': 'explosión e implosión', 'A7': 'sonido de golpe', 'A8': 'daño en el mundo'}
# señal → (tipos del rastro del motor, patrón del nombre de una lámina, marcas de sonido)
SENALES = {
    'fuego':     (('fuego', 'chispa', 'chispaC', 'llama', 'bola'), r'fuego|llama|incend|brasa|flama', ()),
    'humo':      (('humo', 'humoC'), r'humo|vapor|humareda', ()),
    'marca_de_choque': ((), None, ('choque', 'caida')),
    'reaccion':  (('grieta', 'mancha', 'quemadura', 'onda', 'rotura', 'polvo', 'polvoC'), r'choque|grieta|abolla|arruga|marca|rotura|roto', ()),
    'explosion': (('onda', 'bola'), r'onda|estall|explos', ()),
    'implosion': (('implosion',), r'implos', ()),
    'dano':      ((), r'marca|grieta|pliegue|dano|daño|rotura|roto|quemad|abolla|arruga', ()),
}
PERSISTE = ('grieta', 'mancha', 'quemadura', 'trazo_suelo', 'garabato_resto', 'rotura')          # calcomanías del suelo y cosas rotas: una vez hechas, se quedan
MARCAS_DE_GOLPE = ('golpe', 'golpe_grave', 'empuje', 'remate', 'agarre')
QUE_FALTA = {'fuego': 'ninguna llama, bola de fuego, chispa ni lámina de fuego', 'humo': 'ningún humo (partículas o lámina)',
             'explosion': 'ninguna onda hacia afuera, bola de fuego ni lámina de onda o estallido', 'implosion': 'ninguna onda hacia adentro, lámina de implosión ni personaje que se encoja de golpe'}


def implosiones(pistas):
    """Fotogramas en que un personaje a la vista termina de encogerse 40 % o más en 10 fotogramas o menos."""
    fs, hist = set(), {}
    for fila in pistas or []:
        f = fila.get('f')
        for q, d in fila.items():
            if not isinstance(d, dict) or not d.get('v') or not d.get('esc'): hist.pop(q, None); continue
            h = hist.setdefault(q, []); h.append(d['esc']); del h[:-11]
            if d['esc'] <= 0.6 * max(h): fs.add(f)
    return fs


def senales(ev, pistas):
    """Por señal, {fotograma: de dónde sale} con todo lo que la medida trae."""
    m = ev.get('medidas', {}); N = ev.get('cuadros', 0); efe = m.get('efectos') or {}; r = {k: {} for k in SENALES}
    for s, (tipos, patron, marcas) in SENALES.items():
        for t in tipos:
            for f in efe.get(t, []): r[s].setdefault(f, f'efecto «{t}»')
        if patron:
            for l in m.get('laminas', []):
                if re.search(r'(?<![a-záéíóúñ])(?:' + patron + ')', str(l.get('nombre', '')), re.I):          # «sonda» no es una onda
                    for f in l.get('visto') or []: r[s].setdefault(f, f"lámina «{l['nombre']}»")
        for e in ev.get('eventos', []):
            if e.get('nombre') in marcas: r[s].setdefault(e['cuadro'], f"marca «{e['nombre']}»")
    for t in PERSISTE:          # el daño del suelo se queda desde que se hace hasta el final
        if efe.get(t):
            for f in range(min(efe[t]), N): r['dano'].setdefault(f, f'efecto «{t}» (se queda)')
    for f in implosiones(pistas): r['implosion'].setdefault(f, 'un personaje se encoge de golpe (pistas)')
    return r


def main():
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    aqui = pathlib.Path(__file__).resolve().parent; carpeta = pathlib.Path(a[0])
    pdir = aqui.parent / 'proyectos' / a[a.index('--proyecto') + 1] if '--proyecto' in a else None
    pf = next((p for p in [carpeta / 'partitura.json'] + ([pdir / '02_prompt' / 'partitura.json'] if pdir else []) if p.exists()), None)
    par = json.load(open(pf, encoding='utf-8')) if pf else {}; ped = par.get('pedidos_canal') or {}
    declarados = [p for p in PEDIDOS if ped.get(p)]
    if not declarados:
        print('NO APLICA · la partitura no declara pedidos del canal que se dibujen (A4 a A8)'); print('CONTROL DE PEDIDOS: PASA'); return 0
    ev = json.load(open(carpeta / 'eventos.json', encoding='utf-8')); N = ev.get('cuadros', 0)
    if 'efectos' not in ev.get('medidas', {}):
        print('NO PASA · la medida no trae «medidas.efectos» (es anterior al rastro de efectos del motor, 2026-12-09): se vuelve a medir en seco con el motor actual antes de comprobar los pedidos')
        print('CONTROL DE PEDIDOS: NO PASA'); return 1
    try: pistas = json.load(open(carpeta / 'pistas.json', encoding='utf-8'))
    except Exception: pistas = []
    S = senales(ev, pistas); rango = {t['n']: t['fotogramas'] for t in par.get('tramos', [])}; malas, buenas = [], []
    tr = lambda n: f"{n} (f{rango[n][0]}–f{rango[n][1]})" if n in rango else f'{n} (sin fotogramas en la partitura)'
    lista = lambda ns: ', '.join(tr(n) for n in ns)

    def en(senal, n):
        """Primera evidencia de la señal dentro del tramo n, o None."""
        if n not in rango: return None
        f0, f1 = rango[n]; fs = sorted(f for f in S[senal] if f0 <= f < f1)
        return (fs[0], S[senal][fs[0]], len(fs)) if fs else None
    ve = lambda senal, n: (lambda e: f'tramo {n}: {e[1]} desde f{e[0]} ({e[2]} f)')(en(senal, n))

    for p in declarados:
        tramos = [n for n in (ped[p].get('tramos') or [])]; det = ped[p].get('efectos') or {}; cab = f'pedido {p} ({NOMBRE[p]})'; antes = len(malas)
        sin_rango = [n for n in tramos if n not in rango]
        if not tramos or sin_rango:
            malas.append(f"NO PASA · {cab}: la partitura no dice en qué tramo va" + (f' (tramos sin fotogramas: {sin_rango})' if sin_rango else '')); continue
        if p in ('A4', 'A6'):
            dos = ('fuego', 'humo') if p == 'A4' else ('explosion', 'implosion')
            if det:          # la partitura detalla qué efecto va en qué tramo: se exige cada uno donde lo nombra
                for s in dos:
                    for n in det.get(s, []):
                        if not en(s, n): malas.append(f"NO PASA · {cab}: falta {s} en el guion en el tramo {tr(n)}: la partitura lo declara ahí y la medida no trae {QUE_FALTA[s]} en esos fotogramas")
            else:
                if p == 'A4':          # los dos tienen que existir; explosión e implosión son «una u otra» por tramo
                    for s in dos:
                        if not any(en(s, n) for n in tramos): malas.append(f"NO PASA · {cab}: falta {s} en el guion; la partitura lo declara en los tramos {lista(tramos)} y la medida no trae {QUE_FALTA[s]} en ninguno")
                for n in tramos:
                    if not any(en(s, n) for s in dos): malas.append(f"NO PASA · {cab}: falta en el guion en el tramo {tr(n)}: la partitura lo declara ahí y la medida no trae ni {dos[0]} ni {dos[1]} en esos fotogramas")
            if len(malas) == antes: buenas.append(f"PASA · {cab}: " + '; '.join(ve(s, n) for n in tramos for s in dos if en(s, n)))
        elif p == 'A5':
            for n in tramos:
                falta = [t for s, t in (('marca_de_choque', 'la marca del choque (`choque` o `caida`)'), ('reaccion', 'la reacción del mundo (grieta, mancha, onda, polvo, rotura o lámina de marca)')) if not en(s, n)]
                if falta: malas.append(f"NO PASA · {cab}: falta en el guion en el tramo {tr(n)}: no está " + ' ni '.join(falta))
            if len(malas) == antes: buenas.append(f"PASA · {cab}: " + '; '.join(ve(s, n) for n in tramos for s in ('marca_de_choque', 'reaccion')))
        elif p == 'A7':
            marcas = sorted(e['cuadro'] for e in ev.get('eventos', []) if e.get('nombre') in MARCAS_DE_GOLPE); ks = sorted(j['k'] for j in ev.get('medidas', {}).get('jugadas', []) if 'k' in j)
            for n in tramos:
                f0, f1 = rango[n]; aqui_k = [k for k in ks if f0 <= k < f1]
                if not aqui_k: malas.append(f"NO PASA · {cab}: falta en el guion en el tramo {tr(n)}: la partitura lo declara ahí y no hay ningún golpe con contacto"); continue
                sueltos = [k for k in aqui_k if not any(k - 1 <= x <= k for x in marcas)]
                if sueltos: malas.append(f"NO PASA · {cab}: falta en el guion en el tramo {tr(n)}: golpes sin marca de sonido pegada a su fotograma (contacto en f{', f'.join(map(str, sueltos))})")
            if len(malas) == antes: buenas.append(f"PASA · {cab}: {sum(1 for k in ks if any(rango[n][0] <= k < rango[n][1] for n in tramos))} golpes en los tramos declarados, cada uno con su marca en el fotograma del contacto o el anterior")
        elif p == 'A8':
            for n in tramos:
                if not en('dano', n): malas.append(f"NO PASA · {cab}: falta en el guion en el tramo {tr(n)}: la partitura lo declara ahí y no hay daño a la vista (calcomanía del suelo ni lámina de marca, grieta, pliegue o rotura)")
            ult = max(rango, key=lambda n: rango[n][0])          # el último tramo del video
            if S['dano'] and max(S['dano']) < rango[ult][0]: malas.append(f"NO PASA · {cab}: falta en el guion al final: el daño no se queda hasta el último tramo {tr(ult)}; el último fotograma con daño a la vista es f{max(S['dano'])}")
            if len(malas) == antes: buenas.append(f"PASA · {cab}: " + '; '.join(ve('dano', n) for n in tramos) + f"; se queda hasta f{max(S['dano'])}, dentro del último tramo")
    for l in buenas + malas: print(l)
    print('CONTROL DE PEDIDOS: ' + ('NO PASA' if malas else 'PASA')); return 1 if malas else 0


if __name__ == '__main__':
    sys.exit(main())
