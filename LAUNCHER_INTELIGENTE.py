#!/usr/bin/env python3
"""
🚀 LAUNCHER INTELIGENTE - REGISTRO PRIMERO
Detecta si el usuario ya está registrado
Si no, lo guía por registro único
Si sí, carga su perfil automáticamente
"""

import sys
import subprocess
from pathlib import Path
from unified_registration import UnifiedRegistrationSystem


def main():
    """Launcher principal con inteligencia de registro"""
    
    print("""
╔════════════════════════════════════════════════════════════════════════════╗
║                                                                            ║
║  🔐 SISTEMA AUTÓNOMO DE DROPSHIPPING - LAUNCHER INTELIGENTE              ║
║                                                                            ║
║  Status: DETECTANDO REGISTRO...                                           ║
║                                                                            ║
╚════════════════════════════════════════════════════════════════════════════╝
""")
    
    registration_system = UnifiedRegistrationSystem()
    existing_users = registration_system.list_existing_users()
    
    if not existing_users:
        print("\n📝 No hay usuarios registrados.\n")
        print("Necesitamos crear tu perfil único.\n")
        
        print("Abriendo Registro Único Wizard...\n")
        subprocess.run([sys.executable, "REGISTRO_UNICO_WIZARD.py"])
        
        # Check if registration was successful
        existing_users = registration_system.list_existing_users()
        if not existing_users:
            print("\n❌ Registro cancelado o fallido.")
            return
    
    # Load the most recent user
    if len(existing_users) == 1:
        user_id = existing_users[0]
        print(f"\n✅ Usuario encontrado: {user_id}")
    else:
        print(f"\n📋 Múltiples usuarios encontrados:")
        for i, uid in enumerate(existing_users, 1):
            print(f"   {i}. {uid}")
        
        choice = input("\nSelecciona usuario [1-{}]: ".format(len(existing_users))).strip()
        try:
            user_id = existing_users[int(choice) - 1]
        except (ValueError, IndexError):
            print("Selección inválida")
            return
    
    # Load profile
    profile = registration_system.load_profile(user_id)
    if not profile:
        print("\n❌ No se pudo cargar el perfil")
        return
    
    print(f"\n✅ Perfil cargado: {profile.contact.first_name} {profile.contact.last_name}")
    print(f"   Status: {profile.status}")
    print(f"   Contrato: {'Aceptado' if profile.contract_accepted else 'PENDIENTE'}")
    
    if profile.status != "ACTIVE":
        print(f"\n⚠️ Perfil no está activo (estado: {profile.status})")
        print("   Ejecuta REGISTRO_UNICO_WIZARD.py para completar la activación")
        return
    
    print(f"\n🚀 Iniciando ejecutor real...")
    print(f"   Perfil: {user_id}")
    print(f"   Negocio: {profile.business.business_name}")
    print(f"   Presupuesto: ${profile.business.monthly_budget}/mes\n")
    
    # Launch real executor
    subprocess.run([sys.executable, "RUN_REAL_EXECUTOR.py"])


if __name__ == "__main__":
    main()
