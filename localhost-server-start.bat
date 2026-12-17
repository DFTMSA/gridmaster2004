@echo off
setlocal
set "REPO_DIR=%~dp0"

where bun >nul 2>nul
if errorlevel 1 (
	echo Bun was not found. Install Bun and make sure it is available on PATH.
	exit /b 1
)

set "ENV_FILE=%REPO_DIR%Engine-TS\.env"
if not exist "%ENV_FILE%" set "ENV_FILE=%REPO_DIR%Engine-TS\.env.example"
if not exist "%ENV_FILE%" (
	echo Server configuration is missing. Run localhost-server-update.bat and complete setup first.
	exit /b 1
)

if not exist "%REPO_DIR%Engine-TS\.env" echo Using default configuration from Engine-TS\.env.example.
bun --env-file="%ENV_FILE%" --cwd="%REPO_DIR%Engine-TS" run "%REPO_DIR%Engine-TS\src\app.ts"
exit /b %errorlevel%
