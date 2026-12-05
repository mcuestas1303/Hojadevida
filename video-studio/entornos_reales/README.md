# Fondos reales: bancos gratuitos y reglas de uso

> **Versión 0.1 · 2026-12-05.** Pedido del dueño: «busca bancos de fotos y videos que sean gratis de lugares turisticos,
> de fotos y videos panoramicas, fotos y videos del universo etc y mezcles nuestro cartoon».
> Licencias leídas el 2026-12-05 en resúmenes de buscador; **antes de publicar un video se abre la página de cada
> archivo y se confirma su licencia.** Esto no es asesoría legal.

## Bancos, de más seguro a menos

| Banco | Qué tiene | Licencia | Hay que dar crédito | Cuidado |
|---|---|---|---|---|
| [NASA Image and Video Library](https://images.nasa.gov) | Universo, Tierra desde el espacio, Luna, Marte; fotos y video | En general sin derechos de autor en EE. UU. | Se pide «NASA»; no obligatorio | Sin insignias ni logos de NASA; nada que sugiera que NASA avala el canal; personas reconocibles piden permiso; lo de terceros no es libre ([guía](https://www.nasa.gov/nasa-brand-center/images-and-media/)) |
| [Wikimedia Commons](https://commons.wikimedia.org) | Lugares turísticos, panorámicas, monumentos; fotos y algo de video | Cada archivo la suya. **Usar solo CC0 y dominio público** (búsqueda `haslicense:unrestricted`) | No en CC0 ni dominio público | CC BY pide crédito visible; **CC BY-SA obliga a licenciar igual lo derivado: no usar** ([guía](https://commons.wikimedia.org/wiki/Commons:Reusing_content_outside_Wikimedia)) |
| [ESA/Hubble](https://esahubble.org/copyright/) y [ESO](https://elt.eso.org/public/copyright/) | Galaxias, nebulosas, telescopios; fotos y video | CC BY 4.0 | **Sí, visible y con su texto exacto** | No sugerir aval; ESO pide avisar si se modificó con IA; la música de sus videos no es libre |
| [Pexels](https://www.pexels.com) | Lugares turísticos, panorámicas, video con dron | Licencia Pexels: uso comercial gratis | No | Marcas y personas reconocibles; no revender sin cambios. La API pide cuenta: **crear cuenta necesita el sí del dueño** |
| [Pixabay](https://pixabay.com/service/license-summary/) | Lo mismo, más ilustraciones | Licencia de contenido Pixabay: uso comercial gratis | No | Lo mismo; su música puede disparar reclamos de Content ID |
| Mixkit, Coverr | Video | Licencia propia, **por clip** | Según el clip | Revisar cada clip; algunos son restringidos o hechos con IA |
| Videezy | Video | Gratis con crédito obligatorio | Sí | — |

Lo que se usó hoy salió de los dos primeros, que se consultan sin cuenta.

## Reglas

1. **Sin fila en `fondos.json` no se usa.** Cada foto o clip lleva título, autor, licencia, enlace a su página y fecha de bajada.
   Al usarse en un video, esa fila se copia al `licencias.md` del proyecto.
2. **Solo CC0, dominio público o licencia que permita uso comercial sin compartir igual.** Nada «solo editorial».
3. **Sin personas reconocibles, marcas ni logos** en el cuadro.
4. **La foto es el lugar, no la prueba.** Si el video afirma un hecho sobre ese lugar, el hecho lleva su fuente aparte.
5. El fondo se recorta a 9:16 y se guarda a 1920 px de alto como máximo. Los videos de fondo no se suben al repositorio.
6. Política de YouTube: el fondo real va siempre con Tin y Tan encima, voz y guion propios. Un fondo de banco sin
   transformar es contenido reutilizado.

## Cómo se mezcla (0 créditos)

```
python herramientas/fabrica.py real <carpeta> entornos_reales/fondos.json personajes/universos/universos.json [id del fondo…]
```

Recorta la foto a 1080 × 1920, pone a Tin, Tan y el rival del universo de esa foto como recortes de collage, a la escala
de la fila (`alto`), pisando donde dice `suelo`, con la sombra tendida hacia donde dice `sol`. Es una imagen fija.

## Límites de hoy

- **Imagen fija.** Sobre video de fondo la mezcla es de Producción (cámara que se mueve, que pasen detrás de un objeto).
- **`suelo`, `alto` y `sol` se ponen a ojo** mirando la foto. No hay detección automática del piso ni de la luz.
- **Ninguna figura pasa detrás de nada:** para eso hace falta recortar a mano el objeto de la foto.
- La figura no toma el color de la luz del lugar: de noche o en un atardecer se ve pegada.
- No hay estadística del canal que diga que esto retiene más: es hipótesis (solicitud `cambios/2026-12-05_tin_y_tan_en_escenarios_reales.md`).
