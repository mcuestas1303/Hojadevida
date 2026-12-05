@echo off
rem Lectura diaria de las estadisticas del canal (solo lectura). La lanza la tarea programada de Windows
rem "TinYTan - lectura diaria de estadisticas". No sube, no publica y no cambia nada en el canal.
rem Deja los archivos en video-studio\estadisticas\datos\ (carpeta que no se sube) y una linea por corrida en
rem lectura_diaria.log. Si el permiso de Google vencio, el .log lo dice: el dueno vuelve a autorizar.
setlocal
set PYTHONUTF8=1
set "AQUI=%~dp0"
set "DATOS=%AQUI%..\estadisticas\datos"
set "PY=C:\Users\HP\Desktop\Proyectos Claude\Canal YouTube\.venv\Scripts\python.exe"
if not exist "%DATOS%" mkdir "%DATOS%"
echo ==== %DATE% %TIME% >> "%DATOS%\lectura_diaria.log"
"%PY%" "%AQUI%leer_canal_publico.py" >> "%DATOS%\lectura_diaria.log" 2>&1
"%PY%" "%AQUI%leer_studio_api.py" >> "%DATOS%\lectura_diaria.log" 2>&1
endlocal
