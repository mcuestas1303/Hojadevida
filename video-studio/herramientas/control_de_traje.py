"""Control de traje: Tin y Tan van siempre con su aspecto de base (dueño, 2026-12-11: «evita que tengan trajes especiales»).
Dice NO PASA si una pieza del motor de acción enciende el contorno blanco («borde de tijera», `espacio: true`) sin
`traje_autorizado` (quién y fecha), en la fuente (.pieza.json) o en el guion compilado (.js). 0 créditos, sin render.
Uso: python herramientas/control_de_traje.py
La cabecera de una pieza no se copia de otra: así se coló el contorno del piloto en tres pruebas y en L-002."""
import json, pathlib, re, sys
# piezas del piloto, pintadas y publicadas antes de la regla: no se tocan y no se vuelven a compilar con contorno
ANTERIORES = {'prueba_e2_piloto_t01_t02', 'prueba_e2_piloto_t01_t02_v2'}
def main():
    g = pathlib.Path(__file__).resolve().parent.parent / 'motor_de_accion' / 'guiones'; malas = []
    for p in sorted((g / 'acciones').glob('*.pieza.json')):
        d = json.loads(p.read_text(encoding='utf-8')); ta = d.get('traje_autorizado') or {}
        if d.get('espacio') and not (ta.get('quien') and ta.get('fecha')) and p.name.split('.')[0] not in ANTERIORES: malas.append(f'{p.name}: «espacio: true» sin traje_autorizado')
    for p in sorted(g.glob('*.js')):
        s = p.read_text(encoding='utf-8')
        if re.search(r'"?espacio"?:\s*true', s) and 'traje_autorizado' not in s and p.stem not in ANTERIORES and (g / 'acciones' / (p.stem + '.pieza.json')).exists(): malas.append(f'{p.name}: compilado con contorno; volver a compilar')
    for m in malas: print('NO PASA · ' + m)
    print(('PASA    ' if not malas else 'NO PASA ') + 'Tin y Tan sin traje ni contorno en las piezas del motor de acción'); sys.exit(1 if malas else 0)
if __name__ == '__main__': main()
