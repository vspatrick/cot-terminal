@echo off
setlocal

set "APP_DIR=%~dp0"
set "PS_SCRIPT=%APP_DIR%Start-COT-Terminal.ps1"

powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%PS_SCRIPT%"

endlocal
