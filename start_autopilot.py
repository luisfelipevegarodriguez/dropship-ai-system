#!/usr/bin/env python3
"""
DROPSHIP AI - QUICK START
Ejecuta el auto pilot de dropshipping de forma fácil
"""

import asyncio
import sys
from pathlib import Path

# Agregar directorio actual al path
sys.path.insert(0, str(Path(__file__).parent))

from config_dropship import Config
from orchestrator import DropshipAIOrchestratorV2


def print_banner():
    """Imprime banner de inicio"""
    print("""
╔════════════════════════════════════════════════════════════════════════╗
║                   🚀 DROPSHIP AI AUTO PILOT v2.0                       ║
║          Dropshipping Autónomo con Zapier + Shopify + Ads             ║
╚════════════════════════════════════════════════════════════════════════╝

Este sistema ejecuta 100% automáticamente:
  1️⃣  Product Research (Helium10 + GPT via Zapier)
  2️⃣  Creación de productos (Shopify)
  3️⃣  Lanzamiento de Ads (Meta + TikTok)
  4️⃣  Optimización diaria (KILL + SCALE)
  5️⃣  Reportes automáticos

📊 ÍNDICES ACTIVOS:
""")
    
    print(f"  • Nichos: {', '.join(Config.ACTIVE_NICHES)}")
    print(f"  • Ad Accounts Meta: {len(Config.get_meta_ad_accounts())}")
    print(f"  • Advertiser IDs TikTok: {len(Config.get_tiktok_advertiser_ids())}")
    print(f"  • Tiendas Shopify: {Config.ACTIVE_SHOPIFY_STORES}")
    print(f"  • Margen mínimo: {Config.MIN_MARGIN_PERCENT}%")
    print(f"  • ROAS mínimo: {Config.MIN_ROAS_THRESHOLD}x")
    print(f"  • ROAS escalado: {Config.SCALE_ROAS_THRESHOLD}x")
    print("")


def get_user_input():
    """Obtiene parámetros del usuario"""
    print("⚙️  CONFIGURACIÓN DEL AUTO PILOT:\n")
    
    # Validar config
    validation = Config.validate()
    missing_keys = [k for k, v in validation.items() if not v]
    
    if missing_keys:
        print("⚠️  ADVERTENCIA: Estas claves no están configuradas en .env.dropship:")
        for key in missing_keys:
            print(f"    ❌ {key}")
        print("\n📝 Edita .env.dropship antes de ejecutar el auto pilot.\n")
        return None
    
    print("✅ Todas las claves necesarias están configuradas.\n")
    
    # Parámetros del usuario
    print("1️⃣  NICHOS A EJECUTAR:")
    print(f"   Configurados en .env: {', '.join(Config.ACTIVE_NICHES)}")
    nichos_input = input("   Ingresa nichos (separados por comas, o Enter para usar default): ").strip()
    
    if nichos_input:
        nichos = [n.strip() for n in nichos_input.split(",")]
    else:
        nichos = Config.ACTIVE_NICHES[:3]  # Max 3 para demo
    
    print(f"   ✅ Nichos a ejecutar: {nichos}\n")
    
    # Duración
    print("2️⃣  DURACIÓN DEL AUTO PILOT:")
    days_input = input("   Número de días a ejecutar (default: 7): ").strip()
    days = int(days_input) if days_input.isdigit() else 7
    print(f"   ✅ Duración: {days} días\n")
    
    # Presupuesto
    print("3️⃣  PRESUPUESTO DIARIO:")
    budget_input = input(f"   Ingresa presupuesto diario USD (default: ${Config.INITIAL_AD_BUDGET_PER_PRODUCT * 2}): ").strip()
    
    if budget_input.replace(".", "").isdigit():
        budget = float(budget_input)
    else:
        budget = Config.INITIAL_AD_BUDGET_PER_PRODUCT * 2
    
    print(f"   ✅ Presupuesto diario: ${budget}\n")
    
    return {
        "nichos": nichos,
        "days": days,
        "budget": budget
    }


async def run_auto_pilot(config):
    """Ejecuta el auto pilot"""
    orchestrator = DropshipAIOrchestratorV2()
    
    print(f"\n{'='*80}")
    print("🚀 INICIANDO AUTO PILOT")
    print(f"{'='*80}\n")
    
    try:
        report = await orchestrator.run_auto_pilot(
            nichos=config["nichos"],
            days=config["days"],
            daily_budget=config["budget"]
        )
        
        print(f"\n{'='*80}")
        print("✅ AUTO PILOT COMPLETADO")
        print(f"{'='*80}\n")
        
        # Mostrar resumen
        print("📊 RESUMEN FINAL:")
        print(f"  • Total productos: {report['total_products']}")
        print(f"  • Revenue total: ${report['total_revenue']:,.2f}")
        print(f"  • Spend total: ${report['total_spend']:,.2f}")
        print(f"  • ROAS global: {report['global_roas']:.2f}x")
        print("")
        
        return report
    
    except KeyboardInterrupt:
        print("\n⏸️  Auto pilot pausado por el usuario.")
        return None
    
    except Exception as e:
        print(f"\n❌ Error durante ejecución: {e}")
        import traceback
        traceback.print_exc()
        return None


async def main():
    """Función principal"""
    print_banner()
    
    # Obtener input del usuario
    config = get_user_input()
    
    if not config:
        print("❌ No se pudo iniciar auto pilot. Verifica .env.dropship")
        sys.exit(1)
    
    # Confirmar antes de ejecutar
    print("\n⚠️  CONFIRMAR EJECUCIÓN:")
    print(f"  • Nichos: {', '.join(config['nichos'])}")
    print(f"  • Días: {config['days']}")
    print(f"  • Presupuesto diario: ${config['budget']}")
    print(f"  • Gasto total estimado: ${config['budget'] * config['days']:,.2f}")
    
    confirm = input("\n¿Deseas continuar? (si/no): ").strip().lower()
    
    if confirm != "si":
        print("❌ Auto pilot cancelado.")
        sys.exit(0)
    
    # Ejecutar auto pilot
    await run_auto_pilot(config)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n⏸️  Programa interrumpido por el usuario.")
        sys.exit(0)
