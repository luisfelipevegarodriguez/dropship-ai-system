#!/usr/bin/env python3
"""
🔍 COMPREHENSIVE ERROR DETECTION & VALIDATION
Detecta y reporta TODOS los errores en la configuración e integraciones
"""

import os
import sys
import json
import logging
from pathlib import Path
from typing import Dict, List, Tuple
from dotenv import load_dotenv

logging.basicConfig(
    level=logging.INFO,
    format='%(levelname)s | %(message)s'
)
logger = logging.getLogger(__name__)

# Load config
ENV_FILE = Path(__file__).parent / ".env.dropship"
load_dotenv(ENV_FILE)


class ErrorDetector:
    """Detecta y categoriza errores en el sistema"""

    def __init__(self):
        self.errors: Dict[str, List[str]] = {
            "CRITICAL": [],
            "HIGH": [],
            "MEDIUM": [],
            "LOW": [],
            "INFO": []
        }
        self.warnings: List[str] = []
        self.passed_checks: List[str] = []

    def add_error(self, severity: str, message: str):
        """Agrega un error encontrado"""
        if severity not in self.errors:
            severity = "MEDIUM"
        self.errors[severity].append(message)
        logger.error(f"❌ {severity}: {message}")

    def add_warning(self, message: str):
        """Agrega una advertencia"""
        self.warnings.append(message)
        logger.warning(f"⚠️  {message}")

    def add_pass(self, message: str):
        """Agrega un check pasado"""
        self.passed_checks.append(message)
        logger.info(f"✅ {message}")

    def check_env_file_exists(self):
        """Verifica que .env.dropship exista"""
        if not ENV_FILE.exists():
            self.add_error("CRITICAL", f".env.dropship no encontrado en {ENV_FILE}")
            return False
        else:
            self.add_pass(".env.dropship existe")
            return True

    def check_critical_variables(self):
        """Valida variables críticas"""
        critical_vars = {
            "SHOPIFY_STORE_URL": "Shopify store URL",
            "SHOPIFY_ACCESS_TOKEN": "Shopify access token",
            "ANTHROPIC_API_KEY": "Anthropic API key",
            "DISCORD_WEBHOOK_URL": "Discord webhook",
        }

        for var_name, description in critical_vars.items():
            value = os.getenv(var_name)

            if not value:
                self.add_error("CRITICAL", f"{description} ({var_name}) no seteada")
            elif value.startswith("your-") or value.startswith("xxx"):
                self.add_error("CRITICAL", f"{description} ({var_name}) tiene valor placeholder: {value[:30]}")
            else:
                self.add_pass(f"{description}: seteada")

    def check_shopify_integration(self):
        """Valida integración Shopify"""
        store_url = os.getenv("SHOPIFY_STORE_URL")
        token = os.getenv("SHOPIFY_ACCESS_TOKEN")
        store_name = os.getenv("SHOPIFY_STORE_NAME")

        # Check store name
        if not store_name:
            self.add_error("HIGH", "SHOPIFY_STORE_NAME no definida")
        elif store_name == "kitchen-gadgets-pro":
            self.add_pass(f"Shopify store name: {store_name} (default) - ✅ CONFIGURE CORRECTAMENTE")
        else:
            self.add_pass(f"Shopify store name: {store_name}")

        # Check URL format
        if store_url:
            if not store_url.endswith(".myshopify.com"):
                self.add_error("HIGH", f"Shopify URL inválida: {store_url} (debe terminar en .myshopify.com)")
            else:
                self.add_pass(f"Shopify URL format válido: {store_url}")

        # Check token format
        if token:
            if not token.startswith("shpat_"):
                self.add_error("HIGH", f"Shopify token inválido: {token[:20]}... (debe empezar con shpat_)")
            else:
                self.add_pass(f"Shopify token format válido: {token[:20]}...")

        # Check multiple stores
        store_2_url = os.getenv("SHOPIFY_STORE_2_URL")
        store_3_url = os.getenv("SHOPIFY_STORE_3_URL")

        if not store_2_url and not store_3_url:
            self.add_warning("Solo una tienda Shopify configurada - considera multi-store para scaling")
        else:
            stores_count = sum(1 for url in [store_url, store_2_url, store_3_url] if url and not url.startswith("your-"))
            self.add_pass(f"Múltiples tiendas Shopify: {stores_count}/3")

    def check_api_keys(self):
        """Valida que los API keys estén en formato correcto"""
        api_keys = {
            "ANTHROPIC_API_KEY": ("sk-ant-", "Anthropic"),
            "META_ACCESS_TOKEN": ("EAA", "Meta Ads"),
            "TIKTOK_ACCESS_TOKEN": ("open_", "TikTok"),
            "HELIUM10_API_KEY": ("HeliumID", "Helium10"),
            "FAL_API_KEY": ("fal-", "FAL.AI"),
        }

        for key_name, (prefix, service) in api_keys.items():
            value = os.getenv(key_name)

            if not value:
                self.add_warning(f"{service} API key ({key_name}) no seteada - Features deshabilitadas")
            elif value.startswith("your-") or value.startswith("xxx"):
                self.add_error("HIGH", f"{service} API key es placeholder: {value[:30]}")
            elif prefix and not value.startswith(prefix):
                self.add_warning(f"{service} API key puede tener formato incorrecto: {value[:30]}...")
            else:
                self.add_pass(f"{service} API key seteada")

    def check_discord_webhook(self):
        """Valida Discord webhook"""
        webhook_url = os.getenv("DISCORD_WEBHOOK_URL")

        if not webhook_url:
            self.add_error("HIGH", "DISCORD_WEBHOOK_URL no seteada - sin notificaciones")
        elif not webhook_url.startswith("https://discord.com/api/webhooks/"):
            self.add_error("HIGH", f"Discord webhook URL inválida: {webhook_url[:50]}")
        elif webhook_url.startswith("https://discord.com/api/webhooks/your/"):
            self.add_error("HIGH", "Discord webhook URL es placeholder")
        else:
            self.add_pass("Discord webhook URL válida")

    def check_google_sheets(self):
        """Valida Google Sheets integration"""
        sheet_id = os.getenv("GOOGLE_SHEETS_ID")
        creds = os.getenv("GOOGLE_CREDENTIALS_JSON")

        if not sheet_id:
            self.add_warning("GOOGLE_SHEETS_ID no seteada - dashboard deshabilitado")
        elif sheet_id.startswith("your-"):
            self.add_error("MEDIUM", "GOOGLE_SHEETS_ID es placeholder")
        else:
            self.add_pass(f"Google Sheets ID seteada")

        if creds and not creds.startswith("your-"):
            creds_file = Path(creds)
            if creds_file.exists():
                self.add_pass(f"Google credentials JSON existe")
            else:
                self.add_warning(f"Google credentials JSON no encontrado: {creds}")

    def check_business_parameters(self):
        """Valida parámetros de negocio"""
        params = {
            "MIN_MARGIN_PERCENT": (int, 0, 100),
            "MIN_ROAS_THRESHOLD": (float, 0.1, 10),
            "SCALE_ROAS_THRESHOLD": (float, 0.1, 10),
            "MAX_DAILY_SPEND": (int, 0, 10000),
        }

        for param_name, (type_, min_val, max_val) in params.items():
            value_str = os.getenv(param_name)

            if not value_str:
                self.add_warning(f"{param_name} no seteada, usando default")
            else:
                try:
                    value = type_(value_str)
                    if not (min_val <= value <= max_val):
                        self.add_warning(f"{param_name}={value} fuera de rango ({min_val}-{max_val})")
                    else:
                        self.add_pass(f"{param_name}={value} ✓")
                except ValueError:
                    self.add_error("MEDIUM", f"{param_name} tiene valor inválido: {value_str}")

    def check_nicho_configuration(self):
        """Valida configuración de nichos"""
        niches_str = os.getenv("ACTIVE_NICHES")

        if not niches_str:
            self.add_error("MEDIUM", "ACTIVE_NICHES no definida")
        else:
            niches = [n.strip() for n in niches_str.split(",")]
            if len(niches) < 1:
                self.add_error("MEDIUM", "ACTIVE_NICHES vacía")
            elif len(niches) > 20:
                self.add_warning(f"Muchos nichos ({len(niches)}) - considera empezar con 3-5")
            else:
                self.add_pass(f"ACTIVE_NICHES: {len(niches)} nichos configurados")

    def check_file_permissions(self):
        """Valida que el archivo .env.dropship sea legible"""
        if ENV_FILE.exists():
            try:
                with open(ENV_FILE, "r") as f:
                    f.read(100)
                self.add_pass(".env.dropship es legible")
            except PermissionError:
                self.add_error("HIGH", ".env.dropship no tiene permisos de lectura")

    def check_python_imports(self):
        """Valida que todos los imports requeridos estén disponibles"""
        required_imports = {
            "requests": "HTTP requests",
            "anthropic": "Anthropic API",
            "dotenv": "Environment variables",
            "aiohttp": "Async HTTP",
        }

        for module_name, description in required_imports.items():
            try:
                __import__(module_name)
                self.add_pass(f"Python module '{module_name}' disponible")
            except ImportError:
                self.add_error("HIGH", f"Python module '{module_name}' ({description}) no instalado")

    def check_code_quality(self):
        """Verifica problemas comunes en el código"""
        code_files = [
            "config_dropship.py",
            "shopify_manager.py",
            "agents_swarm.py",
        ]

        for filename in code_files:
            filepath = Path(__file__).parent / filename

            if not filepath.exists():
                self.add_warning(f"Archivo {filename} no encontrado")
                continue

            try:
                with open(filepath, "r") as f:
                    content = f.read()

                # Check for common errors
                if "except:" in content and "except Exception" not in content:
                    self.add_warning(f"{filename} contiene bare except clauses")

                # Check for TODOs
                todos = content.count("TODO")
                if todos > 0:
                    self.add_info(f"{filename} contiene {todos} TODOs")

                # Check for hardcoded values
                if "your-" in content:
                    self.add_warning(f"{filename} contiene placeholder values")

                self.add_pass(f"{filename} análisis completado")

            except Exception as e:
                self.add_error("MEDIUM", f"Error leyendo {filename}: {e}")

    def add_info(self, message: str):
        """Agrega información (level INFO)"""
        self.errors["INFO"].append(message)
        logger.info(f"ℹ️  {message}")

    def print_report(self):
        """Imprime reporte completo"""
        print("\n" + "="*80)
        print("🔍 COMPREHENSIVE ERROR DETECTION REPORT")
        print("="*80 + "\n")

        # Errors by severity
        total_errors = sum(len(v) for v in self.errors.values())

        if self.errors["CRITICAL"]:
            print("🔴 CRITICAL ERRORS:")
            for error in self.errors["CRITICAL"]:
                print(f"   ❌ {error}")
            print()

        if self.errors["HIGH"]:
            print("🟠 HIGH PRIORITY ERRORS:")
            for error in self.errors["HIGH"]:
                print(f"   ❌ {error}")
            print()

        if self.errors["MEDIUM"]:
            print("🟡 MEDIUM PRIORITY ERRORS:")
            for error in self.errors["MEDIUM"]:
                print(f"   ⚠️  {error}")
            print()

        if self.warnings:
            print("🟢 WARNINGS:")
            for warning in self.warnings:
                print(f"   ⚠️  {warning}")
            print()

        if self.passed_checks:
            print(f"✅ PASSED CHECKS: {len(self.passed_checks)}")
            # Show first 5
            for check in self.passed_checks[:5]:
                print(f"   ✓ {check}")
            if len(self.passed_checks) > 5:
                print(f"   ... y {len(self.passed_checks) - 5} más")
            print()

        # Summary
        print("="*80)
        print("📊 SUMMARY")
        print("="*80)
        print(f"Total errors by severity:")
        print(f"  CRITICAL: {len(self.errors['CRITICAL'])}")
        print(f"  HIGH:     {len(self.errors['HIGH'])}")
        print(f"  MEDIUM:   {len(self.errors['MEDIUM'])}")
        print(f"  LOW:      {len(self.errors['LOW'])}")
        print(f"  INFO:     {len(self.errors['INFO'])}")
        print(f"\nTotal checks passed: {len(self.passed_checks)}")
        print(f"Total warnings: {len(self.warnings)}")
        print("\n" + "="*80 + "\n")

        # Recommendations
        if self.errors["CRITICAL"]:
            print("🚨 ACTION REQUIRED:")
            print("   Fix all CRITICAL errors before running the system\n")

        if self.errors["HIGH"]:
            print("⚠️  RECOMMENDED:")
            print("   Fix HIGH priority errors for full functionality\n")

        if not self.errors["CRITICAL"] and not self.errors["HIGH"]:
            print("✨ Sistema listo para ejecutar\n")

        return total_errors

    def run_all_checks(self):
        """Ejecuta todos los checks"""
        logger.info("Starting comprehensive error detection...\n")

        self.check_env_file_exists()
        self.check_critical_variables()
        self.check_shopify_integration()
        self.check_api_keys()
        self.check_discord_webhook()
        self.check_google_sheets()
        self.check_business_parameters()
        self.check_nicho_configuration()
        self.check_file_permissions()
        self.check_python_imports()
        self.check_code_quality()

        return self.print_report()


if __name__ == "__main__":
    detector = ErrorDetector()
    total_errors = detector.run_all_checks()

    # Exit with error code if critical errors found
    if detector.errors["CRITICAL"]:
        sys.exit(1)
    else:
        sys.exit(0)
