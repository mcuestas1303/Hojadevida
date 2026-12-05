# Firmas del banco — molde, escenas, entornos y objetos

Lo lee `herramientas/puerta_de_presentacion.py` (vía 2, aprobada por el dueño el 2026-12-05). Cada parte del banco se firma
**una vez**: una fila por oficio sobre el sha256 (12 primeros) del archivo. Si el archivo cambia, cambia el sha y se firma de
nuevo. Una parte solo entra aquí después de haber pasado en un video real (método 4, S3). Los informes van en `informes/`.

Qué mira cada oficio al firmar una parte: la escena en movimiento en las hojas de un video real, con su cámara, sus tiempos
y su sonido; y con qué parámetros (quién, dónde, hacia qué lado) vale la firma.

| Parte (ruta desde video-studio/) | sha256 (12) | Oficio | Veredicto | Informe | Fecha |
|---|---|---|---|---|---|
