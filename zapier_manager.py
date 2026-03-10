#!/usr/bin/env python3
"""
ZAPIER INTEGRATION - Automación de workflows
Integra Product Research -> Product Creation -> Ads Launch
"""

import requests
import json
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from datetime import datetime
from config_dropship import Config


@dataclass
class ZapierAction:
    """Modelo para ejecutar acciones en Zapier"""
    zap_id: str
    data: Dict[str, Any]
    timestamp: str = None

    def __post_init__(self):
        if not self.timestamp:
            self.timestamp = datetime.now().isoformat()


class ZapierAPI:
    """
    Cliente para Zapier API
    Ejecuta automáticamente workflows definidos en Zapier
    """

    def __init__(self, api_key: str = None, webhook_url: str = None):
        """
        Inicializa Zapier API
        
        Args:
            api_key: API key de Zapier
            webhook_url: URL del webhook para webhooks catch
        """
        self.api_key = api_key or Config.ZAPIER_API_KEY
        self.webhook_url = webhook_url or Config.ZAPIER_WEBHOOK_URL
        self.headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}",
        }

    def _request(self, method: str, endpoint: str, data: Dict = None) -> Dict:
        """Realiza request a Zapier API"""
        url = f"https://api.zapier.com/v1{endpoint}"
        
        try:
            if method == "GET":
                response = requests.get(url, headers=self.headers)
            elif method == "POST":
                response = requests.post(url, headers=self.headers, json=data)
            
            response.raise_for_status()
            return response.json()
        
        except requests.exceptions.RequestException as e:
            print(f"❌ Zapier API Error: {e}")
            return {"error": str(e)}

    # ==================== WEBHOOK TRIGGERS ====================

    def trigger_webhook(self, data: Dict[str, Any]) -> Dict:
        """
        Dispara un webhook Zapier (para automatización en tiempo real)
        
        Ejemplo:
        ```python
        zapier.trigger_webhook({
            "product_title": "Smart Water Bottle",
            "price": 49.99,
            "nicho": "fitness"
        })
        ```
        """
        try:
            response = requests.post(self.webhook_url, json=data)
            response.raise_for_status()
            print(f"✅ Webhook disparado: {data}")
            return {"status": "success", "data": data}
        
        except requests.exceptions.RequestException as e:
            print(f"❌ Error webhook: {e}")
            return {"error": str(e)}

    # ==================== PRODUCT RESEARCH AUTOMATION ====================

    def trigger_product_research(
        self,
        nicho: str,
        demand_min: int = 8000,
        price_min: int = 29,
        price_max: int = 89,
        margin_min: int = 60
    ) -> Dict:
        """
        Dispara automatización de investigación de productos
        
        Zapier ejecutará:
        1. Búsqueda en Helium10
        2. Análisis con ChatGPT
        3. Filtrado por criterios
        
        Args:
            nicho: Categoría de producto (ej: "kitchen_gadgets")
            demand_min: Ventas mínimas por mes esperadas
            price_min/max: Rango de precio
            margin_min: Margen mínimo deseado (%)
        """
        payload = {
            "action": "PRODUCT_RESEARCH",
            "nicho": nicho,
            "filters": {
                "demand_min": demand_min,
                "price_range": f"${price_min}-${price_max}",
                "margin_min": f"{margin_min}%",
                "competition_max": 300,
                "bsr_min": 5000
            },
            "timestamp": datetime.now().isoformat(),
            "auto_execute": True
        }
        
        return self.trigger_webhook(payload)

    # ==================== SHOPIFY SYNC AUTOMATION ====================

    def trigger_shopify_sync(
        self,
        products: List[Dict],
        store_url: str = None,
        action: str = "CREATE"
    ) -> Dict:
        """
        Dispara sincronización automática de productos a Shopify
        
        Zapier ejecutará:
        1. Crear/actualizar productos en Shopify
        2. Configurar precios
        3. Subir imágenes
        4. Crear colecciones
        
        Args:
            products: Lista de productos a sincronizar
            store_url: URL de tienda Shopify
            action: "CREATE" o "UPDATE"
        """
        payload = {
            "action": f"SHOPIFY_{action}",
            "store_url": store_url or Config.SHOPIFY_STORE_URL,
            "products": products,
            "image_count": Config.MIN_PRODUCT_IMAGES,
            "video_count": Config.MIN_PRODUCT_VIDEOS,
            "timestamp": datetime.now().isoformat(),
            "auto_fulfill": True,
            "zendrop_integration": Config.ZENDROP_API_KEY is not None
        }
        
        return self.trigger_webhook(payload)

    # ==================== ADS LAUNCH AUTOMATION ====================

    def trigger_ads_launch(
        self,
        product_id: str,
        product_title: str,
        budget: float = None,
        platforms: List[str] = None,
        target_roas: float = None
    ) -> Dict:
        """
        Dispara lanzamiento automático de ads
        
        Zapier ejecutará:
        1. Crear campaña en Meta
        2. Crear campaña en TikTok
        3. Configurar lookalikes
        4. Lanzar con presupuesto inicial
        
        Args:
            product_id: ID del producto en Shopify
            product_title: Título para mostrar en ads
            budget: Presupuesto inicial (USD)
            platforms: ["meta", "tiktok"] o ambas
            target_roas: ROAS objetivo (ej: 4.0)
        """
        budget = budget or Config.INITIAL_AD_BUDGET_PER_PRODUCT
        platforms = platforms or ["meta", "tiktok"]
        target_roas = target_roas or Config.SCALE_ROAS_THRESHOLD

        payload = {
            "action": "ADS_LAUNCH",
            "product_id": product_id,
            "product_title": product_title,
            "budget_daily": budget,
            "platforms": platforms,
            "creative_variants": Config.MIN_CREATIVE_VARIANTS,
            "ab_test_variants": Config.MIN_AB_TEST_VARIANTS,
            "target_roas": target_roas,
            "min_roas_kill": Config.MIN_ROAS_THRESHOLD,
            "timeout_hours": Config.DAYS_TO_EVALUATE * 24,
            "timestamp": datetime.now().isoformat(),
            "auto_scale": True
        }
        
        return self.trigger_webhook(payload)

    # ==================== MULTI-NICHO ORCHESTRATION ====================

    def trigger_full_automation_pipeline(
        self,
        nicho: str,
        budget_total: float = None,
        stores_target: int = None
    ) -> Dict:
        """
        Dispara el pipeline completo de automatización:
        Research -> Create -> Ads -> Optimize
        
        Este es el equivalente al "AUTO PILOTO" descrito en el prompt
        """
        budget_total = budget_total or (Config.INITIAL_AD_BUDGET_PER_PRODUCT * 5)
        stores_target = stores_target or Config.ACTIVE_SHOPIFY_STORES

        payload = {
            "action": "FULL_AUTOMATION_PIPELINE",
            "nicho": nicho,
            "total_budget": budget_total,
            "stages": [
                "PRODUCT_RESEARCH",
                "ASSET_GENERATION",  # Imágenes + Copy
                "SHOPIFY_CREATION",
                "ADS_LAUNCH",
                "DAILY_OPTIMIZATION",
                "SCALING"
            ],
            "stores_target": stores_target,
            "products_target_per_day": 10,
            "kill_rate_threshold": 0.80,  # Kill el 80% de productos malos
            "scale_winners": True,
            "timestamp": datetime.now().isoformat(),
            "orchestrator_mode": Config.ORCHESTRATOR_MODE
        }
        
        return self.trigger_webhook(payload)

    # ==================== ZAPIER UTILITY ====================

    def get_zap_status(self, zap_id: str) -> Dict:
        """Obtiene el status de un Zap específico"""
        return self._request("GET", f"/zaps/{zap_id}")

    def list_zaps(self) -> Dict:
        """Lista todos los Zaps configurados"""
        return self._request("GET", "/zaps")

    def pause_zap(self, zap_id: str) -> Dict:
        """Pausa un Zap"""
        return self._request("POST", f"/zaps/{zap_id}/pause")

    def resume_zap(self, zap_id: str) -> Dict:
        """Reanuda un Zap"""
        return self._request("POST", f"/zaps/{zap_id}/resume")

    # ==================== DAILY SCHEDULER ====================

    def schedule_daily_automation(self) -> Dict:
        """
        Configura automaciones diarias
        Se ejecutan según SCHEDULER_PRODUCT_RESEARCH, etc. en config
        """
        schedule = {
            "02:00": "product_research",      # 2 AM
            "06:00": "ads_optimization",      # 6 AM  
            "12:00": "ads_optimization",      # 12 PM
            "18:00": "ads_optimization",      # 6 PM
            "23:00": "daily_report"           # 11 PM
        }
        
        payload = {
            "action": "SCHEDULE_DAILY_TASKS",
            "schedule": schedule,
            "timezone": "UTC",
            "timestamp": datetime.now().isoformat()
        }
        
        return self.trigger_webhook(payload)


class ZapierWorkflow:
    """
    Orquesta múltiples triggers de Zapier en un workflow completo
    Simula el orchestrador autónomo del prompt
    """

    def __init__(self):
        self.zapier = ZapierAPI()
        self.execution_log = []

    def execute_full_pipeline(
        self,
        nichos: List[str],
        total_budget: float = 1000,
        days: int = 30
    ) -> Dict:
        """
        Ejecuta el pipeline completo para múltiples nichos
        
        Ejemplo:
        ```python
        pipeline = ZapierWorkflow()
        results = pipeline.execute_full_pipeline(
            nichos=["kitchen_gadgets", "pet_care", "beauty"],
            total_budget=3000,
            days=30
        )
        ```
        """
        results = {
            "status": "executing",
            "nichos": nichos,
            "budget_total": total_budget,
            "stages_completed": [],
            "products_created": 0,
            "data": []
        }

        # Stage 1: Research para cada nicho
        print(f"\n🔍 STAGE 1: Investigación de productos ({len(nichos)} nichos)")
        for nicho in nichos:
            result = self.zapier.trigger_product_research(nicho)
            self.execution_log.append(result)
            results["data"].append({"stage": "research", "nicho": nicho, "result": result})
            print(f"  ✅ Research iniciado para {nicho}")

        results["stages_completed"].append("PRODUCT_RESEARCH")

        # Stage 2: Crear productos en Shopify
        print(f"🏪 STAGE 2: Creación de tiendas Shopify")
        for nicho in nichos:
            result = self.zapier.trigger_shopify_sync(
                products=[{"nicho": nicho}],
                action="CREATE"
            )
            self.execution_log.append(result)
            results["data"].append({"stage": "shopify", "nicho": nicho, "result": result})

        results["stages_completed"].append("SHOPIFY_CREATION")

        # Stage 3: Lanzar ads
        print(f"📢 STAGE 3: Lanzamiento de campañas publicitarias")
        budget_per_nicho = total_budget / len(nichos)
        
        for nicho in nichos:
            result = self.zapier.trigger_full_automation_pipeline(
                nicho=nicho,
                budget_total=budget_per_nicho
            )
            self.execution_log.append(result)
            results["data"].append({"stage": "ads", "nicho": nicho, "result": result})

        results["stages_completed"].append("ADS_LAUNCH")

        # Schedule daily optimization
        print(f"⏰ Configurando optimizaciones diarias...")
        self.zapier.schedule_daily_automation()

        return results


if __name__ == "__main__":
    # Test de conexión
    print("🔗 Testeando Zapier Integration...\n")
    
    zapier = ZapierAPI()
    
    # Trigger de ejemplo
    result = zapier.trigger_product_research(
        nicho="kitchen_gadgets",
        demand_min=8000,
        price_min=29,
        price_max=89
    )
    
    print(f"Resultado: {result}\n")

    # Test workflow completo
    print("🚀 Ejecutando pipeline completo...\n")
    workflow = ZapierWorkflow()
    results = workflow.execute_full_pipeline(
        nichos=["kitchen_gadgets", "pet_care"],
        total_budget=500,
        days=7
    )
    
    print(f"✅ Pipeline iniciado:")
    print(f"  - Stages: {results['stages_completed']}")
    print(f"  - Total presupuesto: ${results['budget_total']}")
