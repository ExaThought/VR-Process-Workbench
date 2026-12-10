@echo off
setlocal
cd /d "%~dp0"
if exist "%LocalAppData%\Programs\Python\Python313\python.exe" (
  "%LocalAppData%\Programs\Python\Python313\python.exe" -B -m igris --open
) else (
  where py >nul 2>nul
  if errorlevel 1 (python -B -m igris --open) else (py -3 -B -m igris --open)
)
if errorlevel 1 pause
