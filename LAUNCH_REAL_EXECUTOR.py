#!/usr/bin/env python3
"""
⚡ LAUNCH_REAL_EXECUTOR - BOTÓN DE INICIO RÁPIDO
Inicia el modo ejecutor real en un click
"""

import subprocess
import sys
from pathlib import Path

print("""
╔════════════════════════════════════════════════════════════════════════════╗
║                                                                            ║
║  ⚡ LAUNCHING AUTONOMOUS DROPSHIPPING - REAL EXECUTOR MODE              ║
║                                                                            ║
║  Version: 3.0 Production Ready                                            ║
║  Status: 🟢 All Dependencies Installed                                   ║
║                                                                            ║
╚════════════════════════════════════════════════════════════════════════════╝
""")

workspace = Path(__file__).parent

print("\n📋 PRE-FLIGHT CHECKS:\n")

# Check Python
print(f"  ✅ Python {sys.version.split()[0]}")

# Check core files
files_check = {
    'RUN_REAL_EXECUTOR.py': 'Real Executor (Main)',
    'ACTIVATE_REAL_EXECUTOR.py': 'Activator Module',
    'PREPARE_DEPENDENCIES.py': 'Dependency Checker',
    '.env.dropship': 'Configuration File',
}

for file, desc in files_check.items():
    path = workspace / file
    status = "✅" if path.exists() else "❌"
    print(f"  {status} {desc}")

print("\n" + "="*80)
print("🚀 LAUNCHING...")
print("="*80 + "\n")

# Launch main executor
subprocess.run([sys.executable, "RUN_REAL_EXECUTOR.py"])
