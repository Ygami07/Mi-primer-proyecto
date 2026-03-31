@echo off
setlocal

set "PROJECT_DIR=%~dp0"
set "PYTHON_EXE=%PROJECT_DIR%.venv\Scripts\python.exe"
set "SCRIPT_PATH=%PROJECT_DIR%ejecutor_diario.py"
set "TASK_NAME=MiPrimerProyecto-RastreadorDiario"
set "TASK_TIME=09:00"

if not exist "%PYTHON_EXE%" (
  echo No se encontro Python en .venv\Scripts\python.exe
  echo Activa o crea tu entorno virtual antes de programar la tarea.
  pause
  exit /b 1
)

if not exist "%SCRIPT_PATH%" (
  echo No se encontro el archivo ejecutor_diario.py
  pause
  exit /b 1
)

schtasks /Create /F /SC DAILY /ST %TASK_TIME% /TN "%TASK_NAME%" /TR "\"%PYTHON_EXE%\" \"%SCRIPT_PATH%\""

if %errorlevel% neq 0 (
  echo Error al crear la tarea programada.
  pause
  exit /b 1
)

echo.
echo Tarea creada correctamente:
echo Nombre: %TASK_NAME%
echo Hora: %TASK_TIME%
echo.
echo Para cambiar la hora, edita TASK_TIME en este .bat y ejecútalo otra vez.
pause
