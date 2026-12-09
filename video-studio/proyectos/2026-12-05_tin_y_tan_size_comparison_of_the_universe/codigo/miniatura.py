"""Miniatura propia de TIN-EN-L-001 v2 (receta.json, bloque «miniatura»): 1280x720, 0 créditos, sin render.

Se arma con capas que ya existen: Tin y Tan sobre la Tierra (fotograma del motor sin subtítulos, tramo 1), el rival del
tramo 2 agrandado detrás, la galaxia-moneda sobre la palma abierta de Tan y el texto de la portada, letra por letra.
Uso: python miniatura.py <carpeta fotogramas del motor> <salida.png>
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parents[3]
FUENTE = RAIZ / "herramientas" / "fuentes" / "InterDisplay-Medium.otf"
GALAXIA = RAIZ / "motor_de_accion" / "_externos" / "vialactea.jpg"          # la ilustración de la Vía Láctea ya integrada (crédito en la descripción)
CREMA = (243, 234, 214)


def recorte(im, caja, umbral=14):
    """Recorta una zona del fotograma y vuelve transparente el negro del espacio."""
    r = im.crop(caja).convert("RGBA"); a = np.asarray(r).copy()
    a[..., 3] = np.where(a[..., :3].max(2) > umbral, 255, 0).astype(np.uint8)
    return Image.fromarray(a)


def main(fotogramas, salida):
    f = Path(fotogramas)
    lienzo = Image.new("RGBA", (1280, 720), (0, 0, 0, 255))
    rival = recorte(Image.open(f / "f_0180.jpg").convert("RGB"), (930, 60, 1240, 650))
    rival = rival.resize((int(rival.width * 600 / rival.height), 600), Image.LANCZOS)
    lienzo.alpha_composite(rival, (1000, 14))                                          # detrás y grande, a la derecha
    duo = recorte(Image.open(f / "f_0150.jpg").convert("RGB"), (700, 240, 1920, 1080))  # Tin, Tan y la Tierra hasta el borde
    duo = duo.resize((int(duo.width * 0.6), int(duo.height * 0.6)), Image.LANCZOS)
    OX, OY = 548, 720 - duo.height                                                       # la Tierra apoya en el borde de abajo
    lienzo.alpha_composite(duo, (OX, OY), (0, 0, min(duo.width, 1280 - OX), duo.height))
    g = Image.open(GALAXIA).convert("RGB"); lado = min(g.size); g = g.crop(((g.width - lado) // 2, (g.height - lado) // 2, (g.width + lado) // 2, (g.height + lado) // 2)).resize((92, 92), Image.LANCZOS)
    yy, xx = np.mgrid[0:92, 0:92]; r = np.hypot(xx - 45.5, yy - 45.5) / 46
    alfa = (np.clip((1 - r) / 0.25, 0, 1) * 255).astype(np.uint8)                        # disco con el borde difuminado: del tamaño de una moneda
    g = g.convert("RGBA"); g.putalpha(Image.fromarray(alfa))
    lienzo.alpha_composite(g, (OX + 566 - 46, OY + 150 - 46))                            # sobre la palma abierta de Tan
    d = ImageDraw.Draw(lienzo); fu = ImageFont.truetype(str(FUENTE), 64)
    for i, renglon in enumerate(("Size Comparison", "of the Universe")):
        d.text((48, 250 + i * 82), renglon, font=fu, fill=CREMA)
    lienzo.convert("RGB").save(salida, optimize=True)
    print(salida, Image.open(salida).size, Path(salida).stat().st_size, "bytes", "· texto hasta x", 48 + int(max(d.textlength(r, font=fu) for r in ("Size Comparison", "of the Universe"))))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
