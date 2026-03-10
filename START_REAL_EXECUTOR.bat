@echo off
REM 🚀 LAUNCH REAL EXECUTOR - Windows Batch Launcher
REM Inicia el modo ejecutor real sin terminal extra

REM Set title
title Autonomous Dropshipping - Real Executor Mode

REM Clear screen
cls

REM Show banner
echo.
echo ╔════════════════════════════════════════════════════════════════════════════╗
echo ║                                                                            ║
echo ║  🚀 AUTONOMOUS DROPSHIPPING AI - REAL EXECUTOR v3.0                       ║
echo ║                                                                            ║
echo ║  STATUS: 🟢 READY TO LAUNCH                                              ║
echo ║  MODE: Modo Ejecutor en Tiempo Real                                       ║
echo ║                                                                            ║
echo ║  ANTES DE CONTINUAR:                                                      ║
echo ║  1. ✅ Tengo credenciales de Shopify                                      ║
echo ║  2. ✅ Tengo API key de Anthropic                                         ║
echo ║  3. ✅ He editado .env.dropship                                           ║
echo ║  4. ✅ He revisado GUIA_ACTIVACION_REAL_EXECUTOR.md                       ║
echo ║                                                                            ║
echo ╚════════════════════════════════════════════════════════════════════════════╝
echo.
echo Presiona cualquier tecla para continuar...
pause > nul

REM Launch Python executor
python RUN_REAL_EXECUTOR.py

pause
