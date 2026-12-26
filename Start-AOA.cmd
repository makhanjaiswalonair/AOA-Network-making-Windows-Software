@echo off
setlocal
cd /d "%~dp0"
set "PY=.aoa312\Scripts\python.exe"
where uv >nul 2>&1
if errorlevel 1 goto standard
if not exist "%PY%" uv venv --python 3.12 .aoa312
if not exist "%PY%" goto failed
uv pip install --python "%PY%" -r requirements.txt
if errorlevel 1 goto failed
goto launch
:standard
if not exist "%PY%" py -3.12 -m venv .aoa312
if not exist "%PY%" goto failed
"%PY%" -m pip install -r requirements.txt
if errorlevel 1 goto failed
:launch
if /i "%~1"=="--smoke-test" (
    "%PY%" smoke_windows.py
) else (
    "%PY%" dash.py
)
if not errorlevel 1 exit /b 0
:failed
echo Setup or launch failed. Install Python 3.12 with the Windows py launcher or install uv.
pause
exit /b 1
