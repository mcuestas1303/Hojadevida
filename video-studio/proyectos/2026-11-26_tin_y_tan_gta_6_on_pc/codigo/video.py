"""Lo propio de este video (TIN-EN-S-005) para las herramientas comunes. Único archivo de código que se escribe por video."""
NOMBRE = "tin_y_tan_short05"
VERSION = "animatica"
FECHA_SELLO = ""                      # se pone el día de publicar

# Control de encuadre (herramientas/control_encuadre.py)
CONTROL = dict(titulo="short 5, animática muda", contactos=7,                 # seis golpes y el bloqueo
               detalle=("P05", "P10", "P12", "P14", "P20", "P21"))            # detalle, impacto y héroe: el encuadre corta a propósito

# Falta llenar, cuando exista la voz (plantilla: video-studio/plantillas/video_de_accion.py):
#   línea de tiempo: TITULO_CORTO, GUION, TEMPO, RESPIRO, DURACION_F, LINEAS, plan(), PORTADA, post(), decisiones()
#   composición:     PORTADA_GEO, IMPACTOS_PX, portada(), datos()
#   sonido:          sonido()
