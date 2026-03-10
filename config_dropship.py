#!/usr/bin/env python3
"""
DROPSHIP AI - CONFIGURACIÓN CENTRAL
Carga todas las variables de .env.dropship y las indexa
"""

import os
from pathlib import Path
from typing import Optional, Dict, List
from dotenv import load_dotenv

# Cargar .env.dropship
ENV_FILE = Path(__file__).parent / ".env.dropship"
load_dotenv(ENV_FILE)


class DropshipConfig:
    """
    Configuración centralizada para Dropshipping AI
    Acceso: Config.SHOPIFY_API_KEY, Config.META_ACCESS_TOKEN, etc.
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
    SHOPIFY_ACCESS_TOKEN = os.getenv("SHOPIFY_ACCESS_TOKEN")
    SHOPIFY_API_VERSION = os.getenv("SHOPIFY_API_VERSION", "2024-01")

    # Tiendas múltiples
    SHOPIFY_STORE_2_URL = os.getenv("SHOPIFY_STORE_2_URL")
    SHOPIFY_STORE_2_TOKEN = os.getenv("SHOPIFY_STORE_2_TOKEN")
    SHOPIFY_STORE_3_URL = os.getenv("SHOPIFY_STORE_3_URL")
    SHOPIFY_STORE_3_TOKEN = os.getenv("SHOPIFY_STORE_3_TOKEN")

    # ======================== FULFILLMENT ========================
    ZENDROP_API_KEY = os.getenv("ZENDROP_API_KEY")
    ZENDROP_STORE_ID = os.getenv("ZENDROP_STORE_ID")

    CJDROPSHIPPING_API_KEY = os.getenv("CJDROPSHIPPING_API_KEY")
    AUTODS_API_KEY = os.getenv("AUTODS_API_KEY")

    # ======================== PRODUCT RESEARCH ========================
    HELIUM10_API_KEY = os.getenv("HELIUM10_API_KEY")
    HELIUM10_API_URL = os.getenv("HELIUM10_API_URL")

    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4")

    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")

    # ======================== IMAGE GENERATION ========================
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
        """Retorna lista de Meta Ad Accounts configurados"""
        accounts = []
        for i in range(1, 11):  # Soporta hasta 10 ad accounts
            account = os.getenv(f"META_AD_ACCOUNT_{i}")
            if account:
                accounts.append(account)
        return accounts

    # ======================== TIKTOK ADS ========================
    TIKTOK_ACCESS_TOKEN = os.getenv("TIKTOK_ACCESS_TOKEN")
    TIKTOK_BUSINESS_ACCOUNT_ID = os.getenv("TIKTOK_BUSINESS_ACCOUNT_ID")
    TIKTOK_ADVERTISER_ID = os.getenv("TIKTOK_ADVERTISER_ID")

    TIKTOK_ADVERTISER_ID_2 = os.getenv("TIKTOK_ADVERTISER_ID_2")
    TIKTOK_ADVERTISER_ID_3 = os.getenv("TIKTOK_ADVERTISER_ID_3")

    @classmethod
    def get_tiktok_advertiser_ids(cls) -> List[str]:
        """Retorna lista de TikTok Advertiser IDs"""
        ids = []
        for i in range(1, 11):
            advertiser_id = os.getenv(f"TIKTOK_ADVERTISER_ID_{i}" if i > 1 else "TIKTOK_ADVERTISER_ID")
            if advertiser_id:
                ids.append(advertiser_id)
        return ids

    # ======================== PAYMENTS ========================
    STRIPE_API_KEY = os.getenv("STRIPE_API_KEY")
    STRIPE_WEBHOOK_SECRET = os.getenv("STRIPE_WEBHOOK_SECRET")

    PAYPAL_CLIENT_ID = os.getenv("PAYPAL_CLIENT_ID")
    PAYPAL_CLIENT_SECRET = os.getenv("PAYPAL_CLIENT_SECRET")

    # ======================== EMAIL/SMS ========================
    KLAVIYO_API_KEY = os.getenv("KLAVIYO_API_KEY")
    OMNISEND_API_KEY = os.getenv("OMNISEND_API_KEY")

    # ======================== DATABASE ========================
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./dropship.db")

    # ======================== AWS S3 ========================
    AWS_ACCESS_KEY_ID = os.getenv("AWS_ACCESS_KEY_ID")
    AWS_SECRET_ACCESS_KEY = os.getenv("AWS_SECRET_ACCESS_KEY")
    AWS_S3_BUCKET = os.getenv("AWS_S3_BUCKET")
    AWS_S3_REGION = os.getenv("AWS_S3_REGION", "us-east-1")

    # ======================== ANALYTICS ========================
    GOOGLE_SHEETS_API_KEY = os.getenv("GOOGLE_SHEETS_API_KEY")
    AIRTABLE_API_KEY = os.getenv("AIRTABLE_API_KEY")
    AIRTABLE_BASE_ID = os.getenv("AIRTABLE_BASE_ID")

    # ======================== SERVICE ========================
    SERVICE_PORT = int(os.getenv("SERVICE_PORT", 5000))
    FLASK_ENV = os.getenv("FLASK_ENV", "production")
    FLASK_DEBUG = os.getenv("FLASK_DEBUG", "False").lower() == "true"
    WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET")

    # ======================== SCHEDULER ========================
    SCHEDULER_PRODUCT_RESEARCH = os.getenv("SCHEDULER_PRODUCT_RESEARCH", "0 2 * * *")
    SCHEDULER_ADS_OPTIMIZATION = os.getenv("SCHEDULER_ADS_OPTIMIZATION", "*/6 * * * *")
    SCHEDULER_DAILY_REPORT = os.getenv("SCHEDULER_DAILY_REPORT", "0 23 * * *")
    SCHEDULER_MONTHLY_ANALYSIS = os.getenv("SCHEDULER_MONTHLY_ANALYSIS", "0 0 1 * *")

    # ======================== BUSINESS PARAMETERS ========================
    MIN_MARGIN_PERCENT = float(os.getenv("MIN_MARGIN_PERCENT", 40))
    MAX_CPA_PERCENT_OF_MARGIN = float(os.getenv("MAX_CPA_PERCENT_OF_MARGIN", 30))

    INITIAL_AD_BUDGET_PER_PRODUCT = float(os.getenv("INITIAL_AD_BUDGET_PER_PRODUCT", 100))
    MAX_DAILY_SPEND = float(os.getenv("MAX_DAILY_SPEND", 500))

    MIN_ROAS_THRESHOLD = float(os.getenv("MIN_ROAS_THRESHOLD", 2.0))
    SCALE_ROAS_THRESHOLD = float(os.getenv("SCALE_ROAS_THRESHOLD", 4.0))

    DAYS_TO_EVALUATE = int(os.getenv("DAYS_TO_EVALUATE", 3))
    MIN_SALES_TO_CONTINUE = int(os.getenv("MIN_SALES_TO_CONTINUE", 5))

    # ======================== ÍNDICES AVANZADOS ========================
    # Search Index para Helium10
    HELIUM10_SEARCH_INDEX = os.getenv(
        "HELIUM10_SEARCH_INDEX",
        "bsr_rank_avg,monthly_revenue,reviews_count,competition_density"
    ).split(",")

    # Product Filter Index
    PRODUCT_FILTER_INDEX = os.getenv(
        "PRODUCT_FILTER_INDEX",
        "demand_8000+,competence_300-,price_29-89,margin_60+"
    ).split(",")

    # Índice de nichos activos
    ACTIVE_NICHES = os.getenv("ACTIVE_NICHES", "kitchen_gadgets,pet_care,beauty").split(",")

    # Índices de cantidad
    MIN_PRODUCT_IMAGES = int(os.getenv("MIN_PRODUCT_IMAGES", 15))
    MIN_PRODUCT_VIDEOS = int(os.getenv("MIN_PRODUCT_VIDEOS", 3))
    MIN_CREATIVE_VARIANTS = int(os.getenv("MIN_CREATIVE_VARIANTS", 10))
    MIN_AB_TEST_VARIANTS = int(os.getenv("MIN_AB_TEST_VARIANTS", 3))

    # Account farming index
    MIN_AD_ACCOUNTS_META = int(os.getenv("MIN_AD_ACCOUNTS_META", 5))
    MIN_AD_ACCOUNTS_TIKTOK = int(os.getenv("MIN_AD_ACCOUNTS_TIKTOK", 5))

    # Shopify stores index
    ACTIVE_SHOPIFY_STORES = int(os.getenv("ACTIVE_SHOPIFY_STORES", 1))
    MAX_SHOPIFY_STORES = int(os.getenv("MAX_SHOPIFY_STORES", 10))

    # ======================== LOGGING ========================
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE = os.getenv("LOG_FILE", "logs/dropship.log")
    ENABLE_SQL_LOGGING = os.getenv("ENABLE_SQL_LOGGING", "False").lower() == "true"

    # ======================== AUTO PILOT ========================
    AUTO_PILOT_ENABLED = os.getenv("AUTO_PILOT_ENABLED", "True").lower() == "true"
    ORCHESTRATOR_MODE = os.getenv("ORCHESTRATOR_MODE", "auto")
    REPORT_INTERVAL_HOURS = int(os.getenv("REPORT_INTERVAL_HOURS", 24))

    # ======================== ALERTS ========================
    ALERT_EMAIL = os.getenv("ALERT_EMAIL")
    ALERT_PHONE = os.getenv("ALERT_PHONE")

    @classmethod
    def validate(cls) -> Dict[str, bool]:
        """Valida que todas las claves críticas estén configuradas"""
        required_keys = [
            "ZAPIER_API_KEY",
            "SHOPIFY_API_KEY",
            "SHOPIFY_ACCESS_TOKEN",
            "META_ACCESS_TOKEN",
            "TIKTOK_ACCESS_TOKEN",
            "ANTHROPIC_API_KEY",
        ]

        status = {}
        for key in required_keys:
            value = getattr(cls, key, None)
            status[key] = bool(value and value != f"your-{key.lower()}")

        return status

    @classmethod
    def print_status(cls):
        """Imprime status de configuración"""
        print("\n" + "="*80)
        print("🔧 DROPSHIP AI - CONFIGURATION STATUS")
        print("="*80)
        
        validation = cls.validate()
        for key, is_configured in validation.items():
            status = "✅ CONFIGURED" if is_configured else "❌ MISSING"
            print(f"{key:<30} {status}")
        
        print("\n📊 ÍNDICES ACTIVOS:")
        print(f"  - Nichos: {', '.join(cls.ACTIVE_NICHES)}")
        print(f"  - Meta Ad Accounts: {len(cls.get_meta_ad_accounts())}")
        print(f"  - TikTok Advertiser IDs: {len(cls.get_tiktok_advertiser_ids())}")
        print(f"  - Shopify Stores: {cls.ACTIVE_SHOPIFY_STORES}")
        print(f"  - Min Product Images: {cls.MIN_PRODUCT_IMAGES}")
        print(f"  - Min ROAS Threshold: {cls.MIN_ROAS_THRESHOLD}x")
        print(f"  - Min Margin: {cls.MIN_MARGIN_PERCENT}%")
        print("\n" + "="*80 + "\n")


# Alias para facilitar importación
Config = DropshipConfig


if __name__ == "__main__":
    Config.print_status()
