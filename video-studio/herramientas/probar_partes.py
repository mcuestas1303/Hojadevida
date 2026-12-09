"""Prueba del motor por partes: una parte pintada sola sale byte a byte igual que dentro de la pieza.

Pinta tres veces un guion (0 créditos, ≈ 15 min): A = los primeros 300 fotogramas seguidos; B y C = fotogramas sueltos con
`SOLO=` y vecinos distintos. Pasa si los comunes son idénticos. Cubre los dos defectos del 2026-12-09: los calcos (copian el
dibujo de 2, 4 y 6 fotogramas atrás) y el sprite de la cabeza (el navegador lo guardaba según el reloj).
Uso: python herramientas/probar_partes.py [carpeta de salida] [guion]      (se corre al tocar escena.html, render.js o esqueleto2.js)
"""
import filecmp, os, subprocess, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
MOTOR = os.path.join(AQUI, '..', 'motor_de_accion')
PASADAS = {'A': (300, None), 'B': (1129, [150, 151, 266, 267, 268, 269, 270, 271, 272, 290] + list(range(1120, 1129))), 'C': (1129, [151, 270, 290, 1127, 1128])}
COMUNES = {('A', 'B'): [150, 151, 266, 267, 268, 269, 270, 271, 272, 290], ('B', 'C'): [151, 270, 290, 1127, 1128]}


def main():
    salida = sys.argv[1] if len(sys.argv) > 1 else tempfile.mkdtemp(prefix='partes_')
    guion = sys.argv[2] if len(sys.argv) > 2 else 'tin_en_l_001_v2'
    for nombre, (cuadros, solo) in PASADAS.items():
        entorno = dict(os.environ, FORMATO='16x9')
        if solo:
            entorno['SOLO'] = ','.join(map(str, solo))
        subprocess.run(['node', 'render.js', os.path.join(salida, nombre), str(cuadros), 'b_noche_de_tinta', 'patio_tienda_de_computadoras', '1', guion], cwd=MOTOR, env=entorno, check=True, stdout=subprocess.DEVNULL)
    fallos = []
    for (x, y), cuadros in COMUNES.items():
        for n in cuadros:
            a, b = (os.path.join(salida, z, 'fotogramas', f'f_{n:04d}.jpg') for z in (x, y))
            if not filecmp.cmp(a, b, shallow=False):
                fallos.append(f'f{n} difiere entre {x} y {y}')
    for f in fallos:
        print('NO PASA ·', f)
    print('PRUEBA DE PARTES:', 'NO PASA' if fallos else f'PASA ({sum(map(len, COMUNES.values()))} fotogramas idénticos byte a byte)')
    sys.exit(1 if fallos else 0)


if __name__ == '__main__':
    main()
