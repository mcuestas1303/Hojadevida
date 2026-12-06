#!/usr/bin/env python3
"""Control de destellos sobre los fotogramas del motor, ANTES de componer (fotosensibilidad: `efectos.comprobar_destellos`).

    python herramientas/control_de_destellos.py <carpeta con fotogramas/>

Nació el 2026-12-06 (piloto del universo): un fundido de apertura acortado para cumplir el contraste dio un salto de luz a
pantalla completa, y eso solo lo decía `componer_canal.py`, al final de todo. Ahora lo corre `control_previo.py` junto a los
demás controles de imagen: dos controles que tiran en sentidos opuestos se ven en la misma pasada.
La composición vuelve a medirlo con sus propios efectos (tarjetas, impactos)."""
import pathlib, sys
from PIL import Image
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import efectos as fx


def main():
    carpeta = pathlib.Path(sys.argv[1]); fs = sorted((carpeta / 'fotogramas').glob('f_*.jpg'))
    lum = []
    for f in fs:
        im = Image.open(f).convert('RGB'); lum.append(fx.luminosidad(im.resize((480, 270))))
    r = fx.comprobar_destellos(lum, estricto=False)
    print(('PASA' if r['pasa'] else 'NO PASA') + f" · destellos: mayor salto de luz {r['mayor_salto_de_luminosidad']} de 255 en el segundo {r['segundo_del_mayor_salto']} (tope {r['limites']['salto_max']}); "
          f"máximo de cambios bruscos en 1 s: {r['max_cambios_en_1_s']} (tope {r['limites']['max_por_segundo']})" + (f"; saltos a pantalla completa en {r['saltos_a_pantalla_completa'][:6]}" if r['saltos_a_pantalla_completa'] else ''))
    sys.exit(0 if r['pasa'] else 1)


if __name__ == '__main__':
    main()
