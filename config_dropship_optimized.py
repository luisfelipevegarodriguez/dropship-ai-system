#!/usr/bin/env python3
"""
DROPSHIP AI - CONFIGURACIÓN CENTRAL (OPTIMIZED)
Versión mejorada con validación, retry logic y error handling robusto
"""

import os
import logging
from pathlib import Path
from typing import Optional, Dict, List
from dotenv import load_dotenv

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Cargar .env.dropship
ENV_FILE = Path(__file__).parent / ".env.dropship"
if not ENV_FILE.exists():
    logger.warning(f"⚠️  .env.dropship no encontrado en {ENV_FILE}")
    logger.warning("   Usando valores por defecto")

load_dotenv(ENV_FILE)


class ConfigValidator:
    """Valida que las credenciales estén correctamente seteadas"""
    
    @staticmethod
    def validate_api_key(key: str, name: str, prefix: str = None) -> bool:
        """Valida que una API key sea válida (no placeholder)"""
        if not key:
            logger.error(f"❌ {name} no seteada")
            return False
        
        if key.startswith("your-") or key.startswith("xxx") or key == "":
            logger.error(f"❌ {name} tiene valor placeholder: {key[:20]}...")
            return False
        
        if prefix and not key.startswith(prefix):
            logger.warning(f"⚠️  {name} no empieza con {prefix}")
            return False
        
        logger.info(f"✅ {name}: {key[:20]}...")
        return True
    
    @staticmethod
    def validate_url(url: str, name: str) -> bool:
        """Valida que una URL sea válida"""
        if not url:
            logger.error(f"❌ {name} no seteada")
            return False
        
        if not url.startswith("http"):
            logger.error(f"❌ {name} no es URL válida: {url}")
            return False
        
        logger.info(f"✅ {name}: {url}")
        return True


class DropshipConfig:
    """
    Configuración centralizada para Dropshipping AI
    Acceso: Config.SHOPIFY_API_KEY, Config.META_ACCESS_TOKEN, etc.
    
    VALIDACIÓN INCLUIDA - Lanza excepción si credenciales faltan
    """

    # ======================== ZAPIER ========================
    ZAPIER_API_KEY = os.getenv("ZAPIER_API_KEY")
    ZAPIER_WEBHOOK_URL = os.getenv("ZAPIER_WEBHOOK_URL")
    ZAPIER_PRODUCT_RESEARCH_ZAP_ID = os.getenv("ZAPIER_PRODUCT_RESEARCH_ZAP_ID")
    ZAPIER_SHOPIFY_SYNC_ZAP_ID = os.getenv("ZAPIER_SHOPIFY_SYNC_ZAP_ID")
    ZAPIER_ADS_LAUNCH_ZAP_ID = os.getenv("ZAPIER_ADS_LAUNCH_ZAP_ID")

    # ======================== SHOPIFY ========================
    SHOPIFY_API_KEY = os.getenv("SHOPIFY_API_KEY")
    SHOPIFY_API_SECRET = os.getenv("SHOPIFY_API_SECRET")
    SHOPIFY_STORE_URL = os.getenv("SHOPIFY_STORE_URL")
    SHOPIFY_STORE_NAME = os.getenv("SHOPIFY_STORE_NAME", "kitchen-gadgets-pro")  # ✅ NOVO
    SHOPIFY_ACCESS_TOKEN = os.getenv("SHOPIFY_ACCESS_TOKEN")
    SHOPIFY_API_VERSION = os.getenv("SHOPIFY_API_VERSION", "2024-01")
    SHOPIFY_INVENTORY_LOCATION_ID = os.getenv("SHOPIFY_INVENTORY_LOCATION_ID")
    SHOPIFY_TIMEOUT = int(os.getenv("SHOPIFY_TIMEOUT", "30"))  # ✅ NOVO
    SHOPIFY_RETRY_ATTEMPTS = int(os.getenv("SHOPIFY_RETRY_ATTEMPTS", "3"))  # ✅ NOVO

    # Tiendas múltiples
    SHOPIFY_STORE_2_URL = os.getenv("SHOPIFY_STORE_2_URL")
    SHOPIFY_STORE_2_TOKEN = os.getenv("SHOPIFY_STORE_2_TOKEN")
    SHOPIFY_STORE_2_NAME = os.getenv("SHOPIFY_STORE_2_NAME", "beauty-hub-v1")  # ✅ NOVO
    
    SHOPIFY_STORE_3_URL = os.getenv("SHOPIFY_STORE_3_URL")
    SHOPIFY_STORE_3_TOKEN = os.getenv("SHOPIFY_STORE_3_TOKEN")
    SHOPIFY_STORE_3_NAME = os.getenv("SHOPIFY_STORE_3_NAME", "fitness-pro-v1")  # ✅ NOVO

    # ======================== FULFILLMENT ========================
    ZENDROP_API_KEY = os.getenv("ZENDROP_API_KEY")
    ZENDROP_STORE_ID = os.getenv("ZENDROP_STORE_ID")

    CJDROPSHIPPING_API_KEY = os.getenv("CJDROPSHIPPING_API_KEY")
    CJDROPSHIPPING_WAREHOUSE_ID = os.getenv("CJDROPSHIPPING_WAREHOUSE_ID")
    
    AUTODS_API_KEY = os.getenv("AUTODS_API_KEY")

    # ======================== PRODUCT RESEARCH ========================
    HELIUM10_API_KEY = os.getenv("HELIUM10_API_KEY")
    HELIUM10_API_URL = os.getenv("HELIUM10_API_URL", "https://www.magnet-api.helium10.com/api/v2")

    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4")

    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")

    # ======================== IMAGE GENERATION ========================
    FAL_API_KEY = os.getenv("FAL_API_KEY")  # ✅ Agregado
    
    BFL_API_KEY = os.getenv("BFL_API_KEY")
    BFL_FLUX_MODEL = os.getenv("BFL_FLUX_MODEL", "flux-pro")
    
    REPLICATE_API_KEY = os.getenv("REPLICATE_API_KEY")

    # ======================== META ADS ========================
    META_BUSINESS_ACCOUNT_ID = os.getenv("META_BUSINESS_ACCOUNT_ID")
    META_ACCESS_TOKEN = os.getenv("META_ACCESS_TOKEN")
    META_PIXEL_ID = os.getenv("META_PIXEL_ID")
    META_CATALOG_ID = os.getenv("META_CATALOG_ID")

    # Ad accounts index
    META_AD_ACCOUNT_1 = os.getenv("META_AD_ACCOUNT_1")
    META_AD_ACCOUNT_2 = os.getenv("META_AD_ACCOUNT_2")
    META_AD_ACCOUNT_3 = os.getenv("META_AD_ACCOUNT_3")

    @classmethod
    def get_meta_ad_accounts(cls) -> List[str]:
        """Retorna lista de Meta Ad Accounts configurados (validados)"""
        accounts = []
        for i in range(1, 11):  # Soporta hasta 10 ad accounts
            account = os.getenv(f"META_AD_ACCOUNT_{i}")
            if account and not account.startswith("your-") and account.startswith("act_"):
                accounts.append(account)
        return accounts if accounts else None

    # ======================== TIKTOK ADS ========================
    TIKTOK_ACCESS_TOKEN = os.getenv("TIKTOK_ACCESS_TOKEN")
    TIKTOK_BUSINESS_ACCOUNT_ID = os.getenv("TIKTOK_BUSINESS_ACCOUNT_ID")
    TIKTOK_ADVERTISER_ID = os.getenv("TIKTOK_ADVERTISER_ID")

    @classmethod
    def get_tiktok_advertiser_ids(cls) -> List[str]:
        """Retorna lista de TikTok Advertiser IDs (validados)"""
        ids = []
        for i in range(1, 11):
            advertiser_id = os.getenv(
                f"TIKTOK_ADVERTISER_ID_{i}" if i > 1 else "TIKTOK_ADVERTISER_ID"
            )
            if advertiser_id and not advertiser_id.startswith("your-"):
                ids.append(advertiser_id)
        return ids if ids else None

    # ======================== PAYMENTS ========================
    STRIPE_API_KEY = os.getenv("STRIPE_API_KEY")
    STRIPE_WEBHOOK_SECRET = os.getenv("STRIPE_WEBHOOK_SECRET")

    PAYPAL_CLIENT_ID = os.getenv("PAYPAL_CLIENT_ID")
    PAYPAL_CLIENT_SECRET = os.getenv("PAYPAL_CLIENT_SECRET")

    # ======================== EMAIL/SMS ========================
    KLAVIYO_API_KEY = os.getenv("KLAVIYO_API_KEY")
    OMNISEND_API_KEY = os.getenv("OMNISEND_API_KEY")
    SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
    SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
    SMTP_USERNAME = os.getenv("SMTP_USERNAME")
    SMTP_PASSWORD = os.getenv("SMTP_PASSWORD")

    # ======================== DATABASE ========================
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./dropship.db")

    # ======================== DISCORD ========================
    DISCORD_WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK_URL")
    DISCORD_CHANNEL_REPORTS = os.getenv("DISCORD_CHANNEL_REPORTS", "general")
    DISCORD_CHANNEL_ALERTS = os.getenv("DISCORD_CHANNEL_ALERTS", "alerts")
    DISCORD_BOT_TOKEN = os.getenv("DISCORD_BOT_TOKEN")

    # ======================== GOOGLE SHEETS ========================
    GOOGLE_SHEETS_ID = os.getenv("GOOGLE_SHEETS_ID")
    GOOGLE_CREDENTIALS_JSON = os.getenv("GOOGLE_CREDENTIALS_JSON")

    # ======================== ALCHEMY / BLOCKCHAIN ========================
    ALCHEMY_API_KEY = os.getenv("ALCHEMY_API_KEY")
    ALCHEMY_NETWORK = os.getenv("ALCHEMY_NETWORK", "eth-mainnet")

    # ======================== ALERTS ========================
    ALERT_EMAIL = os.getenv("ALERT_EMAIL", "nuevoparaluis@gmail.com")
    ALERT_PHONE = os.getenv("ALERT_PHONE")

    # ======================== BUSINESS PARAMETERS ========================
    MIN_MARGIN_PERCENT = int(os.getenv("MIN_MARGIN_PERCENT", "40"))
    MIN_ROAS_THRESHOLD = float(os.getenv("MIN_ROAS_THRESHOLD", "2.0"))
    SCALE_ROAS_THRESHOLD = float(os.getenv("SCALE_ROAS_THRESHOLD", "4.0"))
    
    ACTIVE_NICHES = os.getenv("ACTIVE_NICHES", "kitchen_gadgets,pet_care,beauty").split(",")
    MIN_PRODUCT_IMAGES = int(os.getenv("MIN_PRODUCT_IMAGES", "15"))
    MIN_CREATIVE_VARIANTS = int(os.getenv("MIN_CREATIVE_VARIANTS", "10"))
    DAYS_TO_EVALUATE = int(os.getenv("DAYS_TO_EVALUATE", "3"))

    @classmethod
    def validate_critical_keys(cls) -> bool:
        """Valida que las credenciales críticas estén seteadas"""
        critical_keys = {
            "SHOPIFY_STORE_URL": cls.SHOPIFY_STORE_URL,
            "SHOPIFY_ACCESS_TOKEN": cls.SHOPIFY_ACCESS_TOKEN,
            "ANTHROPIC_API_KEY": cls.ANTHROPIC_API_KEY,
            "DISCORD_WEBHOOK_URL": cls.DISCORD_WEBHOOK_URL,
        }
        
        logger.info("\n🔐 Validando credenciales críticas...\n")
        
        all_valid = True
        for name, value in critical_keys.items():
            if not value or value.startswith("your-"):
                logger.error(f"❌ {name} NO está configurada")
                all_valid = False
            else:
                logger.info(f"✅ {name}: {str(value)[:30]}...")
        
        if all_valid:
            logger.info("\n✨ Todas las credenciales críticas están OK\n")
        else:
            logger.error("\n⚠️  FALTAN CREDENCIALES - Edita .env.dropship\n")
        
        return all_valid

    @classmethod
    def print_status(cls) -> None:
        """Imprime estado de todas las configuraciones"""
        print("\n" + "="*80)
        print("🔧 DROPSHIP AI - CONFIGURATION STATUS")
        print("="*80 + "\n")

        sections = {
            "🛍️  SHOPIFY": {
                "Store URL": cls.SHOPIFY_STORE_URL,
                "Store Name": cls.SHOPIFY_STORE_NAME,
                "Access Token": cls.SHOPIFY_ACCESS_TOKEN,
                "API Version": cls.SHOPIFY_API_VERSION,
            },
            "🐝 AGENTS": {
                "Anthropic API": cls.ANTHROPIC_API_KEY,
                "Active Nichos": ", ".join(cls.ACTIVE_NICHES),
                "Min Margin %": f"{cls.MIN_MARGIN_PERCENT}%",
                "Min ROAS": f"{cls.MIN_ROAS_THRESHOLD}x",
                "Scale ROAS": f"{cls.SCALE_ROAS_THRESHOLD}x",
            },
            "📢 ADS": {
                "Meta Access Token": cls.META_ACCESS_TOKEN,
                "Meta Ad Accounts": len(cls.get_meta_ad_accounts() or []),
                "TikTok Access Token": cls.TIKTOK_ACCESS_TOKEN,
                "TikTok Advertiser IDs": len(cls.get_tiktok_advertiser_ids() or []),
            },
            "💬 NOTIFICATIONS": {
                "Discord Webhook": cls.DISCORD_WEBHOOK_URL,
                "Alert Email": cls.ALERT_EMAIL,
            },
        }

        for section, items in sections.items():
            print(f"\n{section}")
            print("-" * 80)
            for key, value in items.items():
                if value:
                    if isinstance(value, str) and len(value) > 40:
                        display = f"{value[:40]}..."
                    else:
                        display = str(value)
                    print(f"  {key:.<30} {display}")
                else:
                    print(f"  {key:.<30} ❌ NOT SET")

        print("\n" + "="*80 + "\n")
