@echo off
REM Activador de Entorno Virtual - Nexus Trust
REM Inicializa el entorno de desarrollo con validaciones completas

setlocal enabledelayedexpansion
chcp 65001 >nul

echo.
echo ==========================================
echo    NEXUS TRUST - ACTIVADOR DE ENTORNO
echo ==========================================
echo.

REM Verificar venv existe
if not exist "%~dp0.venv" (
    echo [✗] Error: Entorno virtual no encontrado en %~dp0.venv
    echo.
    echo [*] Creando entorno virtual...
    python -m venv ".venv"
    if !errorlevel! neq 0 (
        echo [✗] Error al crear entorno virtual
        echo [*] Intente: python -m venv .venv
        pause
        exit /b 1
    )
    echo [✓] Entorno virtual creado
)

REM Activar entorno virtual
echo [*] Activando entorno virtual...
call "%~dp0.venv\Scripts\activate.bat"
if !errorlevel! neq 0 (
    echo [✗] Error al activar entorno virtual
    pause
    exit /b 1
)
echo [✓] Entorno virtual activado

REM Verificar Python
echo [*] Verificando Python...
python --version
if !errorlevel! neq 0 (
    echo [✗] Error: Python no encontrado
    pause
    exit /b 1
)

REM Instalar dependencias si faltan
echo [*] Verificando dependencias...
pip show flask >nul 2>&1
if !errorlevel! neq 0 (
    echo [!] Instalando dependencias minimalistas...
    pip install -r requirements.txt --quiet
    if !errorlevel! neq 0 (
        echo [✗] Error al instalar dependencias
        pause
        exit /b 1
    )
    echo [✓] Dependencias instaladas
) else (
    echo [✓] Dependencias verifi cadas
)

REM Validar configuración
echo [*] Validando configuración...
python config_segura.py >nul 2>&1
if !errorlevel! neq 0 (
    echo [!] Advertencia: Configuración incompleta
    echo [*] Por favor complete su archivo .env
    echo.
    echo    1. Copiar plantilla:  copy .env.example .env
    echo    2. Editar archivo:    notepad .env
    echo    3. Reintentar:        python config_segura.py
) else (
    echo [✓] Configuración validada
)

echo.
echo ==========================================
echo    ✓ ENTORNO LISTO - NEXUS TRUST
echo ==========================================
echo.
echo Comandos rápidos:
echo.
echo   [Iniciar servicio]
echo   python secrets_service.py
echo.
echo   [Validar configuración]
echo   python config_segura.py
echo.
echo   [Demostración de key_store]
echo   python key_store.py
echo.
echo   [Limpiar/Optimizar espacio]
echo   .\optimizar_sistema.bat
echo.
echo   [Instalar paquetes desarrollo]
echo   pip install -r requirements-dev.txt
echo.
echo ==========================================
echo.
pause
