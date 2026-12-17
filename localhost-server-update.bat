@echo off
setlocal
set "REPO_DIR=%~dp0"

where bun >nul 2>nul
if errorlevel 1 (
	echo Bun was not found. Install Bun and make sure it is available on PATH.
	exit /b 1
)

if not exist "%REPO_DIR%Engine-TS\package.json" (
	echo Engine-TS is missing or its submodule has not been initialized.
	echo Run: git submodule update --init Engine-TS content
	exit /b 1
)


bun --cwd="%REPO_DIR%Engine-TS" install
if errorlevel 1 exit /b %errorlevel%

bun --cwd="%REPO_DIR%Engine-TS" run "%REPO_DIR%Engine-TS\tools\pack\Clean.ts"
if errorlevel 1 exit /b %errorlevel%

bun --cwd="%REPO_DIR%Engine-TS" run "%REPO_DIR%Engine-TS\tools\server\setup.ts"
exit /b %errorlevel%
