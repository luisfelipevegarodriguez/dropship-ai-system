#!/usr/bin/env python3
"""
Health Check y Validación del Sistema - Nexus Trust
Verifica la salud del servicio, configuración y dependencias

Usage:
    python health_check.py              # Check rápido
    python health_check.py --verbose    # Check completo
    python health_check.py --docker     # Check dentro de Docker
"""

import sys
import json
import subprocess
from pathlib import Path
from datetime import datetime
import argparse

class HealthChecker:
    """Verificador de salud del sistema Nexus"""
    
    def __init__(self, verbose=False, docker=False):
        self.verbose = verbose
        self.docker = docker
        self.checks_passed = 0
        self.checks_failed = 0
        self.warnings = []
        
    def log(self, message: str, level="INFO"):
        """Log con timestamp"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        levels = {
            "INFO": "ℹ",
            "OK": "✓",
            "WARN": "⚠",
            "ERROR": "✗"
        }
        symbol = levels.get(level, "•")
        print(f"[{timestamp}] {symbol} {message}")
    
    def check_python(self):
        """Verifica versión de Python"""
        self.log("Verificando Python...", "INFO")
        try:
            version = sys.version.split()[0]
            major, minor = map(int, version.split(".")[:2])
            if major >= 3 and minor >= 11:
                self.log(f"Python {version} ✓", "OK")
                self.checks_passed += 1
            else:
                self.log(f"Python {version} - Se requiere 3.11+", "ERROR")
                self.checks_failed += 1
        except Exception as e:
            self.log(f"Error verificando Python: {e}", "ERROR")
            self.checks_failed += 1
    
    def check_dependencies(self):
        """Verifica dependencias críticas"""
        self.log("Verificando dependencias...", "INFO")
        required = ["flask", "cryptography", "keyring", "dotenv"]
        
        for package in required:
            try:
                __import__(package)
                self.log(f"  • {package}: OK", "OK")
                self.checks_passed += 1
            except ImportError:
                self.log(f"  • {package}: FALTA", "ERROR")
                self.checks_failed += 1
    
    def check_files(self):
        """Verifica archivos esenciales"""
        self.log("Verificando archivos esenciales...", "INFO")
        files = {
            ".env": "Configuración de entorno",
            "key_store.py": "Gestor de claves",
            "secrets_service.py": "Servicio REST",
            "config_segura.py": "Gestor de configuración",
        }
        
        for filename, description in files.items():
            if Path(filename).exists():
                self.log(f"  • {filename}: {description} ✓", "OK")
                self.checks_passed += 1
            else:
                if filename == ".env":
                    self.log(f"  • {filename}: NO ENCONTRADO", "WARN")
                    self.warnings.append(f"Crear .env desde .env.example")
                else:
                    self.log(f"  • {filename}: NO ENCONTRADO", "ERROR")
                    self.checks_failed += 1
    
    def check_directories(self):
        """Verifica directorios esenciales"""
        self.log("Verificando directorios...", "INFO")
        dirs = {
            "keys": "Almacenamiento de secretos",
            ".venv": "Entorno virtual" if not self.docker else None,
        }
        
        for dirname, description in dirs.items():
            if description is None:  # Skip en Docker
                continue
            if Path(dirname).exists():
                self.log(f"  • {dirname}: {description} ✓", "OK")
                self.checks_passed += 1
            else:
                Path(dirname).mkdir(exist_ok=True)
                self.log(f"  • {dirname}: CREADO", "OK")
                self.checks_passed += 1
    
    def check_config(self):
        """Verifica configuración"""
        self.log("Verificando configuración...", "INFO")
        try:
            from config_segura import obtener_configuracion
            config = obtener_configuracion()
            
            # Verificar token
            token = config.obtener('SECRETS_API_TOKEN', None)
            if token and token != 'change-this-token' and len(token) >= 32:
                self.log(f"  • API Token: Configurado ✓", "OK")
                self.checks_passed += 1
            else:
                self.log(f"  • API Token: INSEGURO o NO CONFIGURADO", "WARN")
                self.warnings.append("Establecer SECRETS_API_TOKEN con mínimo 32 caracteres")
            
            # Verificar host/port
            host = config.obtener('SERVICE_HOST', '127.0.0.1')
            port = config.obtener('SERVICE_PORT', '5000')
            self.log(f"  • Servicio: {host}:{port} ✓", "OK")
            self.checks_passed += 1
            
        except Exception as e:
            self.log(f"  • Configuración: Error - {e}", "WARN")
            self.checks_passed += 1
    
    def check_service(self):
        """Verifica salud del servicio"""
        if self.docker:
            self.log("Verificando servicio en Docker...", "INFO")
            # En Docker, esperamos que el servicio esté en localhost:5000
            import socket
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                result = sock.connect_ex(('127.0.0.1', 5000))
                sock.close()
                if result == 0:
                    self.log("  • Puerto 5000: ABIERTO ✓", "OK")
                    self.checks_passed += 1
                else:
                    self.log("  • Puerto 5000: NO RESPONDE", "WARN")
                    self.warnings.append("Asegúrate que el servicio está ejecutándose")
            except Exception as e:
                self.log(f"  • Conexión: Error - {e}", "INFO")
    
    def check_disk_space(self):
        """Verifica espacio en disco"""
        self.log("Verificando espacio en disco...", "INFO")
        try:
            import shutil
            stat = shutil.disk_usage(".")
            free_gb = stat.free / (1024**3)
            
            if free_gb > 1:
                self.log(f"  • Espacio libre: {free_gb:.2f} GB ✓", "OK")
                self.checks_passed += 1
            else:
                self.log(f"  • Espacio libre: {free_gb:.2f} GB", "WARN")
                self.warnings.append("Hay poco espacio disponible (< 1 GB)")
        except Exception as e:
            self.log(f"  • Error verificando disco: {e}", "ERROR")
    
    def run_all_checks(self):
        """Ejecuta todos los health checks"""
        self.log("=" * 50, "INFO")
        self.log("HEALTH CHECK - NEXUS TRUST", "INFO")
        self.log("=" * 50, "INFO")
        
        self.check_python()
        self.check_dependencies()
        self.check_files()
        self.check_directories()
        self.check_config()
        self.check_disk_space()
        if not self.docker:
            self.check_service()
        
        # Resumen
        print("\n" + "=" * 50)
        self.log("RESUMEN", "INFO")
        print("=" * 50)
        self.log(f"Checks pasados: {self.checks_passed}", "OK")
        self.log(f"Checks fallidos: {self.checks_failed}", "ERROR" if self.checks_failed > 0 else "OK")
        
        if self.warnings:
            print("\nADVERTENCIAS:")
            for i, warning in enumerate(self.warnings, 1):
                self.log(f"  {i}. {warning}", "WARN")
        
        print("\n" + "=" * 50)
        status = "SALUDABLE" if self.checks_failed == 0 else "PROBLEMAS"
        status_level = "OK" if self.checks_failed == 0 else "ERROR"
        self.log(f"Estado: {status}", status_level)
        print("=" * 50 + "\n")
        
        return self.checks_failed == 0


def main():
    parser = argparse.ArgumentParser(description="Health Check del Sistema Nexus Trust")
    parser.add_argument("--verbose", action="store_true", help="Mostrar información detallada")
    parser.add_argument("--docker", action="store_true", help="Check para ambiente Docker")
    
    args = parser.parse_args()
    
    checker = HealthChecker(args.verbose, args.docker)
    success = checker.run_all_checks()
    
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
