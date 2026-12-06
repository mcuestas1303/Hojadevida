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
    print(f"PRUEBA DE CONTROLES: {'PASA' if ok else 'NO PASA'} ({n} casos)"); sys.exit(0 if ok else 1)

if __name__ == '__main__':
    main()
