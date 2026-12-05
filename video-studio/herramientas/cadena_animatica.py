#!/usr/bin/env python3
"""Cadena de la animática en un solo comando: revisa el guion, lo corre en seco, lo mide y, solo si pasa, saca las hojas.

Uso:
  python herramientas/cadena_animatica.py <proyecto> <guion> <entorno> [--paleta b_noche_de_tinta] [--cuadros 930]
         [--salida <carpeta>] [--hojas] [--cada 6] [--tramo 596-730] [--etiqueta v5]

  <proyecto>  carpeta de video-studio/proyectos/ (ahí están codigo/video.py, lo propio del video, y 07_revision/)
  <guion>     nombre del guion de motor_de_accion/guiones/ sin .js
  --hojas     además graba 1 de cada --cada fotogramas y arma las hojas de contacto (≈ 1,5 s por fotograma)
  --tramo     graba hojas solo de ese tramo (para comprobar un arreglo sin volver a grabar todo)
  --etiqueta  con --hojas, copia el informe y las hojas a 07_revision/ con ese nombre (control_encuadre_animatica_<etiqueta>.md)

Pasos (se detiene en el primero que falla; cada uno cuesta menos que el siguiente):
  0. revisión del guion sin abrir el navegador (sintaxis; código tragado por un comentario)      ≈ 1 s
  1. pasada en seco del motor (sin grabar fotogramas)                                            ≈ 30 s
  2. control de encuadre y movimiento                                                            ≈ 5 s
  3. hojas de contacto, solo con el control en PASA (o con --forzar)                             ≈ 1,5 s por fotograma

Sale con 0 si el control dice PASA. No gasta créditos: todo corre en esta máquina.
"""
import argparse, os, re, shutil, subprocess, sys, tempfile, time

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MOTOR = os.path.join(RAIZ, 'motor_de_accion')
HOJAS = os.path.join(RAIZ, 'herramientas', 'hojas_de_contacto.py')
CONTROL = os.path.join(RAIZ, 'herramientas', 'control_encuadre.py')

# Código que quedó detrás de un «//» en la misma línea: una llamada con punto o una asignación seguida de «;».
TRAGADO = re.compile(r'//[^\n]*?(\b[a-zA-Z_]\w*\.\w+\s*\([^)]*\)\s*;|\b[a-zA-Z_][\w.]*\s*=\s*(true|false|[\w.\[\]]+)\s*;)')


def revisar_guion(ruta):
    fallos = []
    texto = open(ruta, encoding='utf-8').read()
    for n, linea in enumerate(texto.split('\n'), 1):
        if linea.lstrip().startswith('//') or 'ok-comentario' in linea:
            continue
        m = TRAGADO.search(linea)
        if m:
            fallos.append(f'G0: línea {n}: hay código detrás de un comentario («{m.group(1).strip()}»); no se ejecuta')
    with tempfile.TemporaryDirectory() as d:
        copia = os.path.join(d, 'guion.mjs'); shutil.copy(ruta, copia)
        r = subprocess.run(['node', '--check', copia], capture_output=True, text=True, encoding='utf-8', errors='replace')
        if r.returncode:
            fallos.append('G0: sintaxis: ' + (r.stderr.strip().split('\n') or ['?'])[-1])
    return fallos


def correr(cmd, cwd, env=None, limite=1800):
    e = dict(os.environ, PYTHONUTF8='1', **(env or {}))
    r = subprocess.run(cmd, cwd=cwd, env=e, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=limite)
    return r.returncode, (r.stdout or '') + (r.stderr or '')


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('proyecto'); a.add_argument('guion'); a.add_argument('entorno')
    a.add_argument('--paleta', default='b_noche_de_tinta'); a.add_argument('--cuadros', type=int, default=930)
    a.add_argument('--salida'); a.add_argument('--hojas', action='store_true'); a.add_argument('--cada', type=int, default=6)
    a.add_argument('--tramo'); a.add_argument('--etiqueta'); a.add_argument('--forzar', action='store_true')
    a.add_argument('--navegador', default=os.environ.get('NAVEGADOR', 'chrome'))
    o = a.parse_args()

    proyecto = o.proyecto if os.path.isdir(o.proyecto) else os.path.join(RAIZ, 'proyectos', o.proyecto)
    control = CONTROL
    guion = os.path.join(MOTOR, 'guiones', o.guion + '.js')
    for f in (control, guion, os.path.join(MOTOR, 'entornos', o.entorno + '.js')):
        if not os.path.exists(f):
            sys.exit(f'No existe: {f}')
    salida = os.path.abspath(o.salida or os.path.join(tempfile.gettempdir(), 'cadena_animatica', o.guion))
    os.makedirs(salida, exist_ok=True)
    t0 = time.time()

    print('0 · guion', end=' ', flush=True)
    fallos = revisar_guion(guion)
    if fallos:
        print('NO PASA'); print('\n'.join('  ' + f for f in fallos)); return 1
    print('bien')

    print('1 · pasada en seco', end=' ', flush=True)
    seco = os.path.join(salida, 'seco')
    base = ['node', 'render.js', None, str(o.cuadros), o.paleta, o.entorno, '1', o.guion]
    cod, txt = correr(base[:2] + [seco] + base[3:], MOTOR, {'SECO': '1', 'NAVEGADOR': o.navegador})
    errores = [l for l in txt.split('\n') if l.startswith('error de página') or ('consola:' in l and '404' not in l)]
    if cod or errores or not os.path.exists(os.path.join(seco, 'eventos.json')):
        print('NO PASA'); print(txt[-1500:]); return 1
    print('bien')

    print('2 · control', end=' ', flush=True)
    informe = os.path.join(salida, 'control.md')
    correr([sys.executable, control, seco, '--proyecto', proyecto, '--md', informe], RAIZ)
    cabeza = open(informe, encoding='utf-8').read() if os.path.exists(informe) else ''
    m = re.search(r'\*\*Resultado: (.+?)\*\* · (.+)', cabeza)
    pasa = bool(m) and m.group(1).strip() == 'PASA'
    print((m.group(1) + ' · ' + m.group(2)) if m else 'sin informe')
    corte = cabeza.split('## G1')[0].split('\n')[5:]
    print('\n'.join('  ' + l for l in corte if l.strip()))
    print(f'  informe: {informe}')

    if o.hojas and (pasa or o.forzar):
        ini, fin = (map(int, o.tramo.split('-')) if o.tramo else (0, o.cuadros - 1))
        lista = sorted(set(range(ini, fin + 1, o.cada)))
        print(f'3 · hojas ({len(lista)} fotogramas)', end=' ', flush=True)
        carpeta = os.path.join(salida, 'hojas'); shutil.rmtree(carpeta, ignore_errors=True)
        cod, txt = correr(base[:2] + [carpeta] + [str(fin + 1)] + base[4:], MOTOR,
                          {'SOLO': ','.join(map(str, lista)), 'NAVEGADOR': o.navegador}, limite=3600)
        if cod:
            print('NO PASA'); print(txt[-800:]); return 1
        nombre = 'hoja_animatica_' + (o.etiqueta or 'prueba')
        dest = os.path.join(salida, 'hojas_de_contacto'); shutil.rmtree(dest, ignore_errors=True); os.makedirs(dest)
        correr([sys.executable, HOJAS, os.path.join(carpeta, 'fotogramas'), 'f_', os.path.join(dest, nombre), '7', '270'], RAIZ)
        hechas = sorted(os.listdir(dest))
        print(f'{len(hechas)} hojas en {dest}')
        if o.etiqueta and not o.tramo:
            rev = os.path.join(proyecto, '07_revision'); os.makedirs(rev, exist_ok=True)
            shutil.copy(informe, os.path.join(rev, f'control_encuadre_animatica_{o.etiqueta}.md'))
            for h in hechas:
                shutil.copy(os.path.join(dest, h), os.path.join(rev, h))
            print(f'  copiado a {rev}')
    elif o.hojas:
        print('3 · hojas: no se sacan con el control en NO PASA (use --forzar si hace falta verlas)')

    print(f'Total: {time.time() - t0:.0f} s')
    return 0 if pasa else 1


if __name__ == '__main__':
    sys.exit(main())
