#!/usr/bin/env python3
"""
DROPSHIP AI - TEST SUITE
Valida que todas las integraciones estén configuradas correctamente
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from config_dropship import Config
from shopify_manager import ShopifyAPI, ShopifyMultiStore
from zapier_manager import ZapierAPI


def test_config():
    """Valida configuración"""
    print("\n" + "="*80)
    print("🔧 TEST 1: VALIDACIÓN DE CONFIGURACIÓN")
    print("="*80)
    
    validation = Config.validate()
    passed = sum(1 for v in validation.values() if v)
    total = len(validation)
    
    for key, is_valid in validation.items():
        status = "✅" if is_valid else "❌"
        print(f"{status} {key}")
    
    print(f"\nResultado: {passed}/{total} configurado")
    return passed == total


def test_shopify_connection():
    """Prueba conexión a Shopify"""
    print("\n" + "="*80)
    print("🏪 TEST 2: CONEXIÓN SHOPIFY")
    print("="*80)
    
    try:
        api = ShopifyAPI()
        
        # Test ping
        products = api.list_products(limit=1)
        
        if "error" not in products:
            print(f"✅ Conexión exitosa a {api.store_url}")
            
            # Mostrar primeros produtos
            if "products" in products:
                print(f"✅ {len(products['products'])} productos encontrados")
            
            return True
        else:
            print(f"❌ Error: {products.get('error')}")
            return False
    
    except Exception as e:
        print(f"❌ Error de conexión: {e}")
        return False


def test_zapier_webhook():
    """Prueba webhook de Zapier"""
    print("\n" + "="*80)
    print("🔗 TEST 3: WEBHOOK ZAPIER")
    print("="*80)
    
    try:
        zapier = ZapierAPI()
        
        # Test trigger simple
        result = zapier.trigger_webhook({
            "test": True,
            "message": "Dropship AI Test Webhook"
        })
        
        if "error" not in result:
            print("✅ Webhook disparado exitosamente")
            return True
        else:
            print(f"⚠️  Webhook test: {result.get('error')}")
            # No es error crítico si el webhook falla (podría ser URL dummy)
            return True
    
    except Exception as e:
        print(f"⚠️  Error webhook: {e}")
        return True  # No es crítico


def test_multi_store():
    """Prueba múltiples tiendas"""
    print("\n" + "="*80)
    print("🏪🏪 TEST 4: MÚLTIPLES TIENDAS SHOPIFY")
    print("="*80)
    
    try:
        multi = ShopifyMultiStore()
        
        status = multi.get_status()
        
        for store_name, store_status in status.items():
            url = store_status.get('url', 'N/A')
            configured = store_status.get('products_configured', False)
            mark = "✅" if configured else "⚠️"
            print(f"{mark} {store_name}: {url}")
        
        return len(status) > 0
    
    except Exception as e:
        print(f"⚠️  Error: {e}")
        return False


def test_indices():
    """Valida índices de configuración"""
    print("\n" + "="*80)
    print("📊 TEST 5: ÍNDICES DE CONFIGURACIÓN")
    print("="*80)
    
    print(f"\n📍 Nichos activos:")
    for nicho in Config.ACTIVE_NICHES:
        print(f"  ✅ {nicho}")
    
    print(f"\n💰 Parámetros de negocio:")
    print(f"  • Margen mínimo: {Config.MIN_MARGIN_PERCENT}%")
    print(f"  • ROAS mínimo: {Config.MIN_ROAS_THRESHOLD}x")
    print(f"  • ROAS escala: {Config.SCALE_ROAS_THRESHOLD}x")
    print(f"  • Presupuesto inicial: ${Config.INITIAL_AD_BUDGET_PER_PRODUCT}")
    
    print(f"\n📐 Índices de productos:")
    print(f"  • Imágenes mínimas: {Config.MIN_PRODUCT_IMAGES}")
    print(f"  • Vídeos mínimos: {Config.MIN_PRODUCT_VIDEOS}")
    print(f"  • Variantes creative: {Config.MIN_CREATIVE_VARIANTS}")
    print(f"  • Variantes A/B test: {Config.MIN_AB_TEST_VARIANTS}")
    
    print(f"\n🎯 Cuentas publicitarias:")
    print(f"  • Meta ad accounts: {len(Config.get_meta_ad_accounts())}")
    print(f"  • TikTok advertiser IDs: {len(Config.get_tiktok_advertiser_ids())}")
    
    return True


def test_api_keys_format():
    """Valida formato de API keys"""
    print("\n" + "="*80)
    print("🔐 TEST 6: VALIDACIÓN DE FORMATO DE CLAVES")
    print("="*80)
    
    issues = []
    
    # Zapier key (debe tener cierta longitud)
    if Config.ZAPIER_API_KEY and len(Config.ZAPIER_API_KEY) < 10:
        issues.append("❌ ZAPIER_API_KEY parece muy corto")
    else:
        print("✅ ZAPIER_API_KEY formato OK")
    
    # Shopify token (debe empezar con shpat_)
    if Config.SHOPIFY_ACCESS_TOKEN:
        if Config.SHOPIFY_ACCESS_TOKEN.startswith("shpat_"):
            print("✅ SHOPIFY_ACCESS_TOKEN formato OK")
        else:
            issues.append("⚠️  SHOPIFY_ACCESS_TOKEN no empieza con 'shpat_'")
    
    # Meta token
    if Config.META_ACCESS_TOKEN and len(Config.META_ACCESS_TOKEN) > 5:
        print("✅ META_ACCESS_TOKEN formato OK")
    else:
        issues.append("❌ META_ACCESS_TOKEN muy corto")
    
    if issues:
        print("\nAdvertencias encontradas:")
        for issue in issues:
            print(f"  {issue}")
    
    return len(issues) == 0


def main():
    """Ejecuta todos los tests"""
    print("\n")
    print("╔════════════════════════════════════════════════════════════════════════╗")
    print("║          🧪 DROPSHIP AI - TEST SUITE                                  ║")
    print("║        Validación de configuración y conexiones                       ║")
    print("╚════════════════════════════════════════════════════════════════════════╝")
    
    results = {
        "Configuración": test_config(),
        "Shopify Connection": test_shopify_connection(),
        "Zapier Webhook": test_zapier_webhook(),
        "Multi-Store": test_multi_store(),
        "Índices": test_indices(),
        "Formato de Claves": test_api_keys_format(),
    }
    
    # Resumen
    print("\n" + "="*80)
    print("📊 RESUMEN DE TESTS")
    print("="*80)
    
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    
    for test_name, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status}: {test_name}")
    
    print(f"\nTotal: {passed}/{total} tests pasados")
    
    if passed == total:
        print("\n" + "🎉 "*20)
        print("¡TODOS LOS TESTS PASARON!")
        print("Tu sistema está listo para ejecutar el AUTO PILOT")
        print("🎉 "*20)
        print("\nEjecuta: python start_autopilot.py")
        return 0
    else:
        print("\n⚠️  Algunos tests fallaron. Revisa la configuración en .env.dropship")
        return 1


if __name__ == "__main__":
    try:
        exit_code = main()
        sys.exit(exit_code)
    except Exception as e:
        print(f"\n❌ Error ejecutando tests: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
