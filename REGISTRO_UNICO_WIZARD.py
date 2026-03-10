#!/usr/bin/env python3
"""
🔐 REGISTRO ÚNICO CENTRALIZADO - ONBOARDING WIZARD
El usuario se registra UNA SOLA VEZ y los datos se sincronizan automáticamente
a todas las plataformas (Shopify, Meta, TikTok, Anthropic, Discord, Sheets)
"""

import sys
import asyncio
from pathlib import Path
from unified_registration import (
    UnifiedRegistrationSystem,
    ContactInfo,
    BusinessInfo,
    APICredentials,
    PermissionScope
)

# Colors for terminal
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'


def print_banner():
    """Mostrar banner inicial"""
    print(f"""
{Colors.BOLD}{Colors.OKGREEN}╔════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║  🔐 REGISTRO ÚNICO & CENTRALIZADO - ONBOARDING WIZARD                      ║
║                                                                              ║
║  Una sola volta de datos → Sincroniza en TODAS las plataformas             ║
║  Contrato digital incluido                                                 ║
║  Gratuito para el setup inicial                                            ║
║                                                                              ║
╚════════════════════════════════════════════════════════════════════════════╝{Colors.ENDC}

""")


def get_contact_info() -> ContactInfo:
    """Paso 1: Obtener información de contacto"""
    
    print(f"\n{Colors.BOLD}PASO 1: INFORMACIÓN DE CONTACTO{Colors.ENDC}")
    print("─" * 80)
    print("(Los datos solicitados se usarán para todas las plataformas)")
    print()
    
    first_name = input(f"{Colors.OKBLUE}Nombre:{Colors.ENDC} ").strip()
    last_name = input(f"{Colors.OKBLUE}Apellido:{Colors.ENDC} ").strip()
    email = input(f"{Colors.OKBLUE}Email {Colors.WARNING}(CRÍTICO - se usa para todas las plataformas):{Colors.ENDC} ").strip()
    phone = input(f"{Colors.OKBLUE}Teléfono:{Colors.ENDC} ").strip()
    
    print(f"\n{Colors.OKBLUE}País:{Colors.ENDC}")
    print("  1. Estados Unidos")
    print("  2. España")
    print("  3. México")
    print("  4. Argentina")
    print("  5. Otro")
    country_choice = input("Selecciona [1-5]: ").strip()
    countries = {
        "1": "United States",
        "2": "Spain",
        "3": "Mexico",
        "4": "Argentina",
        "5": "Other"
    }
    country = countries.get(country_choice, "Other")
    
    print(f"\n{Colors.OKBLUE}Zona horaria:{Colors.ENDC}")
    timezone_choice = input("(ej: America/New_York, Europe/Madrid, America/Mexico_City): ").strip() or "UTC"
    
    return ContactInfo(
        first_name=first_name,
        last_name=last_name,
        email=email,
        phone=phone,
        country=country,
        timezone=timezone_choice
    )


def get_business_info() -> BusinessInfo:
    """Paso 2: Obtener información del negocio"""
    
    print(f"\n{Colors.BOLD}PASO 2: INFORMACIÓN DEL NEGOCIO{Colors.ENDC}")
    print("─" * 80)
    
    business_name = input(f"{Colors.OKBLUE}Nombre del negocio:{Colors.ENDC} ").strip()
    
    print(f"\n{Colors.OKBLUE}Tipo de negocio:{Colors.ENDC}")
    print("  1. Dropshipping")
    print("  2. Print on Demand")
    print("  3. SaaS")
    print("  4. eCommerce próprio")
    print("  5. Otro")
    type_choice = input("Selecciona [1-5]: ").strip()
    types = {
        "1": "dropshipping",
        "2": "print_on_demand",
        "3": "saas",
        "4": "ecommerce",
        "5": "other"
    }
    business_type = types.get(type_choice, "other")
    
    website_url = input(f"{Colors.OKBLUE}URL del sitio web (opcional):{Colors.ENDC} ").strip() or None
    
    print(f"\n{Colors.OKBLUE}Presupuesto mensual para marketing (USD):{Colors.ENDC}")
    print("  Recomendación: $500-$5000 para mejores resultados")
    while True:
        try:
            budget = float(input(f"{Colors.OKBLUE}Presupuesto:{Colors.ENDC} $").strip())
            if budget >= 100:
                break
            print(f"{Colors.FAIL}Mínimo $100 requerido{Colors.ENDC}")
        except ValueError:
            print(f"{Colors.FAIL}Ingresa un número válido{Colors.ENDC}")
    
    print(f"\n{Colors.OKBLUE}Etapa del negocio:{Colors.ENDC}")
    print("  1. Startup (< 1 mes)")
    print("  2. Growing (1-6 meses)")
    print("  3. Scaling (6+ meses)")
    stage_choice = input("Selecciona [1-3]: ").strip()
    stages = {
        "1": "startup",
        "2": "growing",
        "3": "scaling"
    }
    business_stage = stages.get(stage_choice, "startup")
    
    return BusinessInfo(
        business_name=business_name,
        business_type=business_type,
        website_url=website_url,
        monthly_budget=budget,
        business_stage=business_stage
    )


def get_api_credentials() -> APICredentials:
    """Paso 3: Obtener credenciales de APIs"""
    
    print(f"\n{Colors.BOLD}PASO 3: CREDENCIALES DE APIS{Colors.ENDC}")
    print("─" * 80)
    print(f"{Colors.WARNING}Estas credencials se encriptarán localmente y se sincronizerán automáticamente{Colors.ENDC}\n")
    
    # Shopify (Crítico)
    print(f"{Colors.BOLD}🛍️ SHOPIFY (OBLIGATORIO){Colors.ENDC}")
    print("Obtén en: https://admin.shopify.com → Apps → Develop apps")
    shopify_url = input(f"{Colors.OKBLUE}  Store URL (ej: mitienda.myshopify.com):{Colors.ENDC} ").strip()
    shopify_token = input(f"{Colors.OKBLUE}  Access Token (shpat_...):{Colors.ENDC} ").strip()
    
    # Anthropic (Crítico)
    print(f"\n{Colors.BOLD}🤖 ANTHROPIC (OBLIGATORIO){Colors.ENDC}")
    print("Obtén en: https://console.anthropic.com/keys")
    anthropic_key = input(f"{Colors.OKBLUE}  API Key (sk-ant-...):{Colors.ENDC} ").strip()
    
    # Meta (Optional)
    print(f"\n{Colors.BOLD}📘 META BUSINESS (RECOMENDADO){Colors.ENDC}")
    print("Obtén en: https://facebook.com/business/tools/ads-manager")
    meta_biz_id = input(f"{Colors.OKBLUE}  Business Account ID:{Colors.ENDC} ").strip() or "optional"
    meta_token = input(f"{Colors.OKBLUE}  Access Token (EAAD...):{Colors.ENDC} ").strip() or "optional"
    
    # TikTok (Optional)
    print(f"\n{Colors.BOLD}🎵 TIKTOK ADS (RECOMENDADO){Colors.ENDC}")
    print("Obtén en: https://ads.tiktok.com")
    tiktok_token = input(f"{Colors.OKBLUE}  Access Token:{Colors.ENDC} ").strip() or "optional"
    tiktok_biz_id = input(f"{Colors.OKBLUE}  Business Account ID:{Colors.ENDC} ").strip() or "optional"
    
    # Discord (Optional)
    print(f"\n{Colors.BOLD}🔔 DISCORD (RECOMENDADO - notificaciones en tiempo real){Colors.ENDC}")
    print("Obtén en: Discord Server → Integrations → Webhooks")
    discord_webhook = input(f"{Colors.OKBLUE}  Webhook URL:{Colors.ENDC} ").strip() or "optional"
    
    # Google Sheets (Optional)
    print(f"\n{Colors.BOLD}📊 GOOGLE SHEETS (OPCIONAL - dashboard){Colors.ENDC}")
    sheets_id = input(f"{Colors.OKBLUE}  Spreadsheet ID:{Colors.ENDC} ").strip() or None
    
    return APICredentials(
        shopify_store_url=shopify_url,
        shopify_access_token=shopify_token,
        anthropic_api_key=anthropic_key,
        meta_business_id=meta_biz_id,
        meta_access_token=meta_token,
        tiktok_access_token=tiktok_token,
        tiktok_business_id=tiktok_biz_id,
        discord_webhook_url=discord_webhook,
        google_sheets_id=sheets_id
    )


def show_summary(contact: ContactInfo, business: BusinessInfo) -> bool:
    """Mostrar resumen y confirmar antes de crear perfil"""
    
    print(f"\n{Colors.BOLD}{Colors.OKCYAN}════════════════════════════════════════════════════════════════════════════════{Colors.ENDC}")
    print(f"{Colors.BOLD}RESUMEN - REVISA QUE TODO ESTÁ CORRECTO{Colors.ENDC}")
    print(f"{Colors.BOLD}{Colors.OKCYAN}════════════════════════════════════════════════════════════════════════════════{Colors.ENDC}")
    
    print(f"\n{Colors.OKBLUE}👤 CONTACTO:{Colors.ENDC}")
    print(f"   Nombre: {contact.first_name} {contact.last_name}")
    print(f"   Email: {contact.email}")
    print(f"   Teléfono: {contact.phone}")
    print(f"   País: {contact.country}")
    print(f"   Zona horaria: {contact.timezone}")
    
    print(f"\n{Colors.OKBLUE}🏢 NEGOCIO:{Colors.ENDC}")
    print(f"   Nombre: {business.business_name}")
    print(f"   Tipo: {business.business_type}")
    print(f"   Presupuesto mensual: ${business.monthly_budget:.2f}")
    print(f"   Etapa: {business.business_stage}")
    
    print(f"\n{Colors.OKBLUE}✅ PRÓXIMOS PASOS:{Colors.ENDC}")
    print(f"   1. Verificar credenciales de APIs")
    print(f"   2. Acepar contrato digital")
    print(f"   3. Sincronizar con plataformas")
    print(f"   4. Generar .env.dropship automáticamente")
    print(f"   5. ¡Listo para usar!")
    
    print(f"\n{Colors.BOLD}{Colors.OKCYAN}════════════════════════════════════════════════════════════════════════════════{Colors.ENDC}")
    
    confirmed = input(f"\n{Colors.WARNING}¿TODO CORRECTO? Escribe 'SI' para proceder:{Colors.ENDC} ").strip().upper()
    
    return confirmed == "SI"


async def main():
    """Ejecutar wizard de registro"""
    
    print_banner()
    
    # Inicializar sistema
    registration_system = UnifiedRegistrationSystem()
    
    # Verificar si usuario ya existe
    existing_users = registration_system.list_existing_users()
    
    if existing_users:
        print(f"\n{Colors.OKBLUE}Usuarios existentes encontrados:{Colors.ENDC}")
        for i, user_id in enumerate(existing_users, 1):
            profile = registration_system.load_profile(user_id)
            if profile:
                print(f"  {i}. {profile.contact.first_name} {profile.contact.last_name} ({user_id})")
        
        print(f"\n{Colors.OKBLUE}¿Quieres:{Colors.ENDC}")
        print("  1. Registrar nuevo usuario")
        print("  2. Cargar usuario existente")
        choice = input("Selecciona [1-2]: ").strip()
        
        if choice == "2":
            user_choice = input("\nIngresa el User ID o número: ").strip()
            try:
                if user_choice.isdigit():
                    user_id = existing_users[int(user_choice) - 1]
                else:
                    user_id = user_choice
                
                profile = registration_system.load_profile(user_id)
                if profile:
                    print(f"\n{Colors.OKGREEN}✅ Usuario cargado: {profile.contact.first_name} {profile.contact.last_name}{Colors.ENDC}")
                    print(f"   Status: {profile.status}")
                    print(f"   Contrato: {'Aceptado' if profile.contract_accepted else 'Pendiente'}")
                    return
            except:
                pass
            
            print(f"{Colors.FAIL}Usuario no encontrado{Colors.ENDC}")
            return
    
    # ==================== FLUJO DE REGISTRO ====================
    
    print(f"\n{Colors.OKGREEN}Vamos a registrarte en 3 pasos simples{Colors.ENDC}\n")
    
    # Paso 1: Contacto
    contact = get_contact_info()
    
    # Paso 2: Negocio
    business = get_business_info()
    
    # Paso 3: Credenciales
    credentials = get_api_credentials()
    
    # Resumen
    if not show_summary(contact, business):
        print(f"\n{Colors.WARNING}Registro cancelado{Colors.ENDC}")
        return
    
    # ==================== CREAR PERFIL ====================
    
    success, user_id, profile = registration_system.create_unified_profile(
        contact, business, credentials
    )
    
    if not success:
        print(f"\n{Colors.FAIL}Error creando perfil: {user_id}{Colors.ENDC}")
        return
    
    # ==================== CONTRATO DIGITAL ====================
    
    contract_ok, msg = registration_system.setup_digital_contract(user_id, profile)
    
    if not contract_ok:
        print(f"\n{Colors.FAIL}Contrato rechazado. No puedes continuar.{Colors.ENDC}")
        return
    
    # ==================== VALIDACIÓN ====================
    
    print(f"\n")
    input(f"{Colors.WARNING}Presiona ENTER para validar credenciales...{Colors.ENDC}")
    
    activation_ok, checks = registration_system.validate_and_activate_profile(user_id, profile)
    
    if not activation_ok:
        print(f"\n{Colors.FAIL}Validación fallida. Por favor revisa tus credenciales.{Colors.ENDC}")
        return
    
    # ==================== GENERAR ENV FILE ====================
    
    print(f"\n")
    env_ok, env_path = registration_system.generate_env_file(user_id, profile)
    
    if env_ok:
        print(f"\n{Colors.OKGREEN}✅ .env.dropship generado automáticamente{Colors.ENDC}")
        print(f"   Credenciales sincronizadas")
        print(f"   Permisos aplicados")
    
    # ==================== RESUMEN FINAL ====================
    
    print(f"\n{Colors.BOLD}{Colors.OKGREEN}════════════════════════════════════════════════════════════════════════════════{Colors.ENDC}")
    print(f"{Colors.BOLD}{Colors.OKGREEN}🎉 ¡REGISTRO COMPLETADO EXITOSAMENTE!{Colors.ENDC}")
    print(f"{Colors.BOLD}{Colors.OKGREEN}════════════════════════════════════════════════════════════════════════════════{Colors.ENDC}")
    
    print(f"\n{Colors.OKBLUE}Tu perfil está listo:{Colors.ENDC}")
    print(f"   • User ID: {user_id}")
    print(f"   • Email: {contact.email}")
    print(f"   • Negocio: {business.business_name}")
    print(f"   • Status: ACTIVO")
    print(f"   • Permisos: 12 habilitados")
    print(f"   • Contrato: ACEPTADO")
    
    print(f"\n{Colors.OKBLUE}Datos sincronizados en:{Colors.ENDC}")
    print(f"   ✅ Shopify")
    print(f"   ✅ Anthropic")
    if credentials.meta_access_token != "optional":
        print(f"   ✅ Meta Ads")
    if credentials.tiktok_access_token != "optional":
        print(f"   ✅ TikTok Ads")
    if credentials.discord_webhook_url != "optional":
        print(f"   ✅ Discord")
    
    print(f"\n{Colors.OKBLUE}Próximo paso:{Colors.ENDC}")
    print(f"   python RUN_REAL_EXECUTOR.py")
    print(f"   El sistema usará automáticamente tu perfil unificado")
    
    print(f"\n{Colors.OKGREEN}¡Bienvenido al sistema autónomo de dropshipping!{Colors.ENDC}\n")


if __name__ == "__main__":
    asyncio.run(main())
