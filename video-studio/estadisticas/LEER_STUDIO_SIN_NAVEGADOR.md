# Leer las estadísticas del canal sin navegador

> Pedido del dueño (2026-12-04), textual: «Busca solucionar o alternativas para que podás leer la página […] la idea es
> que creés sistemas para que podás hacer todo esto de forma automática, no que dependás de mí».
>
> Por qué hizo falta: leer Studio con un navegador falló tres veces en una semana. En el navegador de la app la sesión de
> Google caduca; en Chrome con la extensión, la página de Studio queda en blanco en la pestaña que abre Claude.

## Las dos herramientas

| Herramienta | Qué lee | Qué necesita | Estado |
|---|---|---|---|
| `herramientas/leer_canal_publico.py` | Suscriptores, número de videos y vistas públicas de cada Short | Nada: ni sesión ni permisos | **Funciona** (probada el 2026-12-04, 23:00) |
| `herramientas/leer_studio_api.py` | Por la API oficial de YouTube, solo lectura: vistas, vistas interesadas, minutos, duración y porcentaje medio visto, suscriptores ganados, me gusta, compartidos, comentarios; curva de retención por video; tráfico por fuente y términos de búsqueda; edad, género, países y dispositivos | El permiso del dueño | **Funciona** (probada el 2026-12-04, 23:49: canal, por video, retención en 100 puntos, tráfico, búsquedas, edad, países y dispositivos; solo falló la consulta de suscritos frente a no suscritos, con error 500 de Google) |

Las dos guardan con fecha y hora en `estadisticas/datos/` (que no se sube) y no cambian nada en el canal.

**Lo que ninguna da:** «se quedó a mirar» frente a «descartado» del feed de Shorts y las impresiones de Shorts. Eso solo
está en la pantalla de Studio. Lo más cercano por la API son las vistas interesadas y la curva de retención.

## El paso único que solo puede dar el dueño

El publicador del canal (`Canal YouTube/publicador/publicar.py`) ya pide el permiso de solo lectura de Analytics; el
dueño lo aprobó el 2026-11-21. Nunca se autorizó: la carpeta `Canal YouTube/publicador/credenciales/` está vacía.

1. **Crear el cliente en Google Cloud** (consola de Google Cloud, con una cuenta del dueño): un proyecto, activar
   «YouTube Data API v3» y «YouTube Analytics API», configurar la pantalla de consentimiento y crear una credencial de
   tipo «App de escritorio». Descargar el archivo y guardarlo como
   `Canal YouTube/publicador/credenciales/client_secret.json`. Ese archivo es una llave: no se sube a ningún lado.
2. **Publicar la pantalla de consentimiento («En producción»).** Si se deja en modo de prueba, Google suele vencer el
   permiso a los 7 días y habría que repetir el paso 3 cada semana (comportamiento documentado por Google para apps en
   prueba; conviene confirmarlo en la consola al hacerlo).
3. **Autorizar una vez:** `"Canal YouTube/.venv/Scripts/python.exe" "Canal YouTube/publicador/publicar.py" autorizar --canal en`.
   Se abre el navegador; el dueño elige la cuenta que administra Tin y Tan y acepta. Queda `token_en.json`, que se renueva
   solo.

Atención: ese mismo permiso también deja **subir y editar** videos (es el que usa el publicador). Los dos lectores no
suben ni cambian nada, pero el permiso es más amplio que leer. Si el dueño prefiere un permiso que solo lea, se crea un
segundo cliente con el alcance `yt-analytics.readonly` y `youtube.readonly`, y se cambia una línea de `leer_studio_api.py`.

## Uso diario

```
python video-studio/herramientas/leer_canal_publico.py
"C:/Users/HP/Desktop/Proyectos Claude/Canal YouTube/.venv/Scripts/python.exe" video-studio/herramientas/leer_studio_api.py
```

En Windows, con `PYTHONUTF8=1`. Cualquier conversación del estudio puede correrlas antes de escribir un brief. Pendiente,
con el sí del dueño: una tarea programada que las corra todos los días a la misma hora.

## Estado al 2026-12-04

- Proyecto de Google Cloud «Tin y Tan estudio» (en la cuenta personal del dueño), con las dos API activadas, pantalla de
  consentimiento y cliente de escritorio «Publicador PC». Lo configuró el Generador en el navegador de la app con el sí
  del dueño; el dueño aceptó los permisos con la cuenta que administra el canal.
- `client_secret.json`, `token_en.json` y `canales.json` están en `Canal YouTube/publicador/` (fuera de este repositorio).
- **La app está en modo «Prueba»:** Google no dejó publicarla (pide completar la página de marca). En ese modo el permiso
  suele vencer a los 7 días: si `leer_studio_api.py` dice que el permiso venció, el dueño repite solo
  `publicar.py autorizar --canal en` (un clic). Pendiente: publicar la app para que no venza.
- La cuenta del canal está en la lista de usuarios de prueba; sin eso Google responde «Acceso bloqueado» (403).

## Lectura diaria automática (activada el 2026-12-05 con el sí del dueño)

- **Qué es:** una tarea programada de Windows, «TinYTan - lectura diaria de estadisticas», que corre
  `video-studio/herramientas/lectura_diaria.bat` todos los días a las 7:00 (si la computadora estaba apagada, al encenderla).
  Lanza `leer_canal_publico.py` y `leer_studio_api.py`. Solo lee. No gasta tokens ni créditos.
- **Dónde deja los datos:** `video-studio/estadisticas/datos/` del árbol «Generador de prompts» (no se sube). Una línea por
  corrida en `lectura_diaria.log`.
- **Probada** el 2026-12-05 a las 10:48: las dos lecturas guardaron su archivo.
- **Si deja de leer:** el permiso de Google está en modo de prueba y puede vencer a los 7 días; el `.log` lo dice. El dueño
  vuelve a autorizar con `publicar.py autorizar --canal en`.
- **Verla o quitarla** (PowerShell): `Get-ScheduledTaskInfo -TaskName 'TinYTan - lectura diaria de estadisticas'` y
  `Unregister-ScheduledTask -TaskName 'TinYTan - lectura diaria de estadisticas'`.
- **Volver a crearla en otro equipo:** acción `cmd.exe /c "<ruta>\lectura_diaria.bat"`, diaria a las 7:00, con «iniciar en
  cuanto se pueda si se perdió la hora».
