@echo off
REM Script de Optimización del Sistema - Nexus Trust
REM Limpia archivos temporales, cachés y optimiza el espacio

setlocal enabledelayedexpansion

echo.
echo =====================================
echo   OPTIMIZADOR DEL SISTEMA - NEXUS
echo =====================================
echo.

set total_liberated=0

REM Función para mostrar tamaño
REM Limpiar __pycache__ recursivamente
echo [1/5] Limpiando archivos en caché de Python (__pycache__)...
for /d /r . %%d in (__pycache__) do (
    if exist "%%d" (
        echo   Removiendo: %%d
        rmdir /s /q "%%d" >nul 2>&1
    )
)
echo [✓] __pycache__ limpiado

REM Limpiar .pyc y .pyo
echo.
echo [2/5] Buscando archivos .pyc/.pyo...
for /r . %%f in (*.pyc *.pyo) do (
    if exist "%%f" (
        del /q "%%f" >nul 2>&1
    )
)
echo [✓] Archivos .pyc/.pyo removidos

REM Limpiar archivos de compilación
echo.
echo [3/5] Limpiando directorios de compilación...
for /d /r . %%d in (build dist *.egg-info) do (
    if exist "%%d" (
        echo   Removiendo: %%d
        rmdir /s /q "%%d" >nul 2>&1
    )
)
echo [✓] Directorios de compilación removidos

REM Limpiar archivos temporales de Python
echo.
echo [4/5] Limpiando directorios temporales...
if exist ".pytest_cache" rmdir /s /q ".pytest_cache" >nul 2>&1
if exist ".tox" rmdir /s /q ".tox" >nul 2>&1
if exist ".coverage" del /q ".coverage" >nul 2>&1
if exist "htmlcov" rmdir /s /q "htmlcov" >nul 2>&1
echo [✓] Archivos temporales removidos

REM Optimizar tamaño de venv (eliminar archivos de prueba)
echo.
echo [5/5] Optimizando entorno virtual...
if exist ".venv" (
    REM Remover archivos de test en paquetes
    for /d /r .venv %%d in (__pycache__ tests test *.egg-info) do (
        if exist "%%d" (
            rmdir /s /q "%%d" >nul 2>&1
        )
    )
    echo [✓] Entorno virtual optimizado
)

REM Información de archivos para remover manualmente
echo.
echo =====================================
echo   RECOMENDACIONES ADICIONALES
echo =====================================
echo.
echo Para liberar más espacio:
echo.
echo 1. Limpiar archivos temporales de Windows:
echo    del %%TEMP%%\* /q
echo.
echo 2. Ejecutar limpieza de disco:
echo    cleanmgr
echo.
echo 3. Limpiar cache de pip:
echo    pip cache purge
echo.
echo 4. Desinstalar paquetes innecesarios:
echo    pip list
echo    pip uninstall &lt;package-name&gt;
echo.
echo 5. Usar requirements minimalista:
echo    pip install -r requirements.txt
echo.

echo.
echo =====================================
echo   ✓ OPTIMIZACIÓN COMPLETADA
echo =====================================
echo.
echo Espacio liberado en la carpeta del proyecto
echo.
pause
