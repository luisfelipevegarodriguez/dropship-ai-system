#!/usr/bin/env python3
"""
DROPSHIP AI ORCHESTRATOR - Sistema autónomo principal
Controla: Research → Shopify → Ads → Optimize en 100% automático
"""

import asyncio
import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, field
from enum import Enum

from config_dropship import Config
from shopify_manager import ShopifyAPI, ShopifyProduct, ShopifyMultiStore
from zapier_manager import ZapierAPI, ZapierWorkflow


# ==================== LOGGING ====================
logging.basicConfig(
    level=Config.LOG_LEVEL,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(Config.LOG_FILE),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class ProductStatus(Enum):
    """Estados de un producto"""
    RESEARCHING = "researching"
    CREATED = "created"
    LAUNCHING_ADS = "launching_ads"
    ACTIVE = "active"
    OPTIMIZING = "optimizing"
    SCALING = "scaling"
    KILLED = "killed"
    ARCHIVED = "archived"


@dataclass
class ProductInstance:
    """Instancia de un producto en el sistema"""
    id: str
    title: str
    nicho: str
    shopify_id: str = None
    price: float = 0.0
    cost: float = 0.0
    margin_percent: float = 0.0
    status: ProductStatus = ProductStatus.RESEARCHING
    revenue: float = 0.0
    spend: float = 0.0
    roas: float = 0.0
    unit_sales: int = 0
    created_at: datetime = field(default_factory=datetime.now)
    
    def calculate_metrics(self):
        """Recalcula ROAS y margen"""
        if self.spend > 0:
            self.roas = self.revenue / self.spend
        
        if self.price > 0:
            self.margin_percent = ((self.price - self.cost) / self.price) * 100

    def should_kill(self) -> bool:
        """Determina si el producto debe ser eliminado"""
        # Matar si ROAS < umbral después de tiempo definido
        age = datetime.now() - self.created_at
        if age.days >= Config.DAYS_TO_EVALUATE:
            if self.roas < Config.MIN_ROAS_THRESHOLD:
                return True
            if self.unit_sales < Config.MIN_SALES_TO_CONTINUE:
                return True
            if self.margin_percent < Config.MIN_MARGIN_PERCENT:
                return True
        
        return False

    def should_scale(self) -> bool:
        """Determina si el producto debe escalar presupuesto"""
        # Escalar si ROAS > threshold y es estable
        return (
            self.roas >= Config.SCALE_ROAS_THRESHOLD and
            self.unit_sales >= Config.MIN_SALES_TO_CONTINUE and
            self.margin_percent >= Config.MIN_MARGIN_PERCENT
        )


@dataclass
class NichoInstance:
    """Instancia de automatización para un nicho"""
    nicho: str
    store_url: str
    products: List[ProductInstance] = field(default_factory=list)
    total_revenue: float = 0.0
    total_spend: float = 0.0
    avg_roas: float = 0.0
    created_at: datetime = field(default_factory=datetime.now)

    def calculate_metrics(self):
        """Calcula métricas agregadas del nicho"""
        if not self.products:
            return

        self.total_revenue = sum(p.revenue for p in self.products)
        self.total_spend = sum(p.spend for p in self.products)
        
        active_products = [p for p in self.products if p.status != ProductStatus.KILLED]
        if active_products:
            self.avg_roas = sum(p.roas for p in active_products) / len(active_products)

    def get_performance(self) -> Dict[str, Any]:
        """Retorna reporte de performance"""
        self.calculate_metrics()
        
        killed = sum(1 for p in self.products if p.status == ProductStatus.KILLED)
        active = sum(1 for p in self.products if p.status != ProductStatus.KILLED)
        
        return {
            "nicho": self.nicho,
            "total_products": len(self.products),
            "active_products": active,
            "killed_products": killed,
            "kill_rate": (killed / len(self.products) * 100) if self.products else 0,
            "total_revenue": f"${self.total_revenue:,.2f}",
            "total_spend": f"${self.total_spend:,.2f}",
            "avg_roas": f"{self.avg_roas:.2f}x",
        }


class DropshipAIOrchestratorV2:
    """
    🤖 ORCHESTRATOR AUTÓNOMO - DROPSHIP AI v2.0
    
    Ejecuta 100% automáticamente:
    1. Product Research (Helium10 + ChatGPT via Zapier)
    2. Asset Generation (Flux images + copy)
    3. Shopify Store Creation
    4. Ads Launch (Meta + TikTok)
    5. Daily Optimization
    6. Scaling de Ganadores
    """

    def __init__(self):
        self.zapier = ZapierAPI()
        self.workflow = ZapierWorkflow()
        self.shopify_multi = ShopifyMultiStore()
        
        self.nichos_instances: Dict[str, NichoInstance] = {}
        self.all_products: List[ProductInstance] = []
        
        self.execution_log = []
        self.start_time = datetime.now()
        
        logger.info("🚀 DROPSHIP AI ORCHESTRATOR V2.0 INICIADO")

    async def initialize_nicho(self, nicho: str) -> bool:
        """Inicializa una nueva instancia de nicho"""
        try:
            # Obtener store URL del config o crear una nueva
            if nicho not in self.nichos_instances:
                store_url = Config.SHOPIFY_STORE_URL  # O crear dinámicamente
                
                instance = NichoInstance(
                    nicho=nicho,
                    store_url=store_url
                )
                
                self.nichos_instances[nicho] = instance
                logger.info(f"✅ Nicho inicializado: {nicho}")
                
                return True
        
        except Exception as e:
            logger.error(f"❌ Error inicializando nicho {nicho}: {e}")
            return False

    async def stage_1_product_research(self, nicho: str, products_to_find: int = 20) -> List[Dict]:
        """
        STAGE 1: Investigación de productos
        Utiliza Zapier → Helium10 + ChatGPT
        """
        logger.info(f"\n🔍 STAGE 1: Product Research para '{nicho}'")
        
        try:
            # Dispara Zapier webhook para research
            result = self.zapier.trigger_product_research(
                nicho=nicho,
                demand_min=8000,
                price_min=29,
                price_max=89,
                margin_min=60
            )
            
            # Simular respuesta de Zapier (en producción, esto vendría de Zapier)
            # Por ahora retornamos estructura de ejemplo
            products = [
                {
                    "title": f"Product {i} - {nicho}",
                    "vendor": "AliExpress",
                    "price": 49.99,
                    "cost": 15.99,
                    "tags": [nicho, "trending"],
                    "images": [f"https://example.com/image{i}.jpg"] * 15
                }
                for i in range(1, min(products_to_find + 1, 6))  # Demo: máx 5
            ]
            
            logger.info(f"✅ {len(products)} productos encontrados para {nicho}")
            self.execution_log.append({"stage": "research", "nicho": nicho, "count": len(products)})
            
            return products
        
        except Exception as e:
            logger.error(f"❌ Error en research: {e}")
            return []

    async def stage_2_create_shopify_products(
        self,
        nicho: str,
        products: List[Dict]
    ) -> Dict[str, Any]:
        """
        STAGE 2: Crear productos en Shopify
        Dispara Zapier → Shopify API
        """
        logger.info(f"🏪 STAGE 2: Creando {len(products)} productos en Shopify")
        
        results = {"created": 0, "failed": 0, "products": []}
        
        try:
            for product_data in products:
                try:
                    # Crear instancia de ProductInstance
                    product_instance = ProductInstance(
                        id=f"{nicho}_{product_data['title'][:20]}",
                        title=product_data['title'],
                        nicho=nicho,
                        price=product_data['price'],
                        cost=product_data['cost']
                    )
                    
                    product_instance.calculate_metrics()
                    
                    # Crear en Shopify via API
                    shopify_api = self.shopify_multi.stores.get("store_1")
                    if shopify_api:
                        shopify_product = ShopifyProduct(
                            title=product_data['title'],
                            handle=product_data['title'].lower().replace(" ", "-"),
                            body_html=f"<p>Premium {nicho} product</p>",
                            vendor=product_data.get('vendor', 'Dropship'),
                            product_type=nicho,
                            price=product_data['price'],
                            cost=product_data['cost'],
                            images=product_data.get('images', []),
                            tags=product_data.get('tags', [nicho])
                        )
                        
                        # Aquí iría la llamada real a Shopify
                        # result = shopify_api.create_product(shopify_product)
                        
                        product_instance.status = ProductStatus.CREATED
                        product_instance.shopify_id = "gid://shopify/Product/dummy"
                        
                        self.all_products.append(product_instance)
                        self.nichos_instances[nicho].products.append(product_instance)
                        
                        results["created"] += 1
                        results["products"].append(product_instance.id)
                        
                        logger.info(f"  ✅ Producto creado: {product_data['title']}")
                
                except Exception as e:
                    logger.error(f"  ❌ Error creando producto: {e}")
                    results["failed"] += 1
            
            self.execution_log.append({
                "stage": "shopify_creation",
                "nicho": nicho,
                "created": results["created"],
                "failed": results["failed"]
            })
            
            return results
        
        except Exception as e:
            logger.error(f"❌ Error en Shopify creation: {e}")
            return results

    async def stage_3_launch_ads(
        self,
        nicho: str,
        products: List[ProductInstance],
        budget_daily: float = None
    ) -> Dict[str, Any]:
        """
        STAGE 3: Lanzar campañas publicitarias
        Meta Advantage+ Sales + TikTok Smart+
        """
        budget_daily = budget_daily or Config.INITIAL_AD_BUDGET_PER_PRODUCT
        
        logger.info(f"📢 STAGE 3: Lanzando ads para {len(products)} productos")
        
        results = {"launched": 0, "failed": 0}
        
        try:
            for product in products:
                try:
                    # Trigger Zapier para lanzar ads
                    result = self.zapier.trigger_ads_launch(
                        product_id=product.shopify_id,
                        product_title=product.title,
                        budget=budget_daily,
                        platforms=["meta", "tiktok"],
                        target_roas=Config.SCALE_ROAS_THRESHOLD
                    )
                    
                    product.status = ProductStatus.LAUNCHING_ADS
                    results["launched"] += 1
                    logger.info(f"  ✅ Ads lanzados: {product.title}")
                
                except Exception as e:
                    logger.error(f"  ❌ Error lanzando ads para {product.title}: {e}")
                    results["failed"] += 1
            
            self.execution_log.append({
                "stage": "ads_launch",
                "nicho": nicho,
                "launched": results["launched"],
                "failed": results["failed"],
                "budget_daily": budget_daily
            })
            
            return results
        
        except Exception as e:
            logger.error(f"❌ Error en ads launch: {e}")
            return results

    async def stage_4_daily_optimization(self) -> Dict[str, Any]:
        """
        STAGE 4: Optimización diaria
        Mata productos malos, escala ganadores
        """
        logger.info("\n⚡ STAGE 4: Optimización diaria")
        
        results = {
            "killed": [],
            "scaled": [],
            "optimized": len(self.all_products)
        }
        
        try:
            for product in self.all_products:
                product.calculate_metrics()
                
                # Kill si no cumple criterios
                if product.should_kill() and product.status != ProductStatus.KILLED:
                    product.status = ProductStatus.KILLED
                    results["killed"].append(product.id)
                    logger.info(f"  ❌ KILLED (ROAS {product.roas:.2f}x): {product.title}")
                
                # Scale si es ganador
                elif product.should_scale() and product.status != ProductStatus.SCALING:
                    product.status = ProductStatus.SCALING
                    results["scaled"].append(product.id)
                    logger.info(f"  📈 SCALING (ROAS {product.roas:.2f}x): {product.title}")
            
            self.execution_log.append({
                "stage": "optimization",
                "killed": len(results["killed"]),
                "scaled": len(results["scaled"])
            })
            
            return results
        
        except Exception as e:
            logger.error(f"❌ Error en optimization: {e}")
            return results

    async def generate_report(self) -> Dict[str, Any]:
        """Genera reporte de status"""
        logger.info("\n" + "="*80)
        logger.info("📊 DROPSHIP AI ORCHESTRATOR - REPORTE DIARIO")
        logger.info("="*80)
        
        report = {
            "timestamp": datetime.now().isoformat(),
            "uptime": str(datetime.now() - self.start_time),
            "nichos": {},
            "total_products": len(self.all_products),
            "total_revenue": 0.0,
            "total_spend": 0.0,
            "global_roas": 0.0,
            "execution_stages": []
        }
        
        # Nicho reports
        for nicho, instance in self.nichos_instances.items():
            report["nichos"][nicho] = instance.get_performance()
            report["total_revenue"] += instance.total_revenue
            report["total_spend"] += instance.total_spend
        
        # Global metrics
        if report["total_spend"] > 0:
            report["global_roas"] = report["total_revenue"] / report["total_spend"]
        
        report["execution_stages"] = self.execution_log

        # Print report
        logger.info(f"\n📈 RESUMEN GENERAL:")
        logger.info(f"  - Total nichos: {len(self.nichos_instances)}")
        logger.info(f"  - Total productos: {report['total_products']}")
        logger.info(f"  - Revenue total: ${report['total_revenue']:,.2f}")
        logger.info(f"  - Spend total: ${report['total_spend']:,.2f}")
        logger.info(f"  - ROAS global: {report['global_roas']:.2f}x")
        
        logger.info(f"\n📍 POR NICHO:")
        for nicho, metrics in report["nichos"].items():
            logger.info(f"  {nicho}:")
            for key, value in metrics.items():
                if key != "nicho":
                    logger.info(f"    - {key}: {value}")
        
        logger.info("="*80 + "\n")
        
        return report

    async def run_auto_pilot(self, nichos: List[str], days: int = 30, daily_budget: float = None):
        """
        🚀 AUTO PILOT - Ejecuta el loop completo
        
        Ejemplo:
        ```python
        orchestrator = DropshipAIOrchestratorV2()
        await orchestrator.run_auto_pilot(
            nichos=["kitchen_gadgets", "pet_care"],
            days=30,
            daily_budget=300
        )
        ```
        """
        daily_budget = daily_budget or (Config.INITIAL_AD_BUDGET_PER_PRODUCT * 5)
        
        logger.info(f"\n🚀 AUTO PILOT INICIADO")
        logger.info(f"   Nichos: {', '.join(nichos)}")
        logger.info(f"   Duración: {days} días")
        logger.info(f"   Presupuesto diario: ${daily_budget}\n")
        
        for nicho in nichos:
            # Initialize nicho
            await self.initialize_nicho(nicho)
            
            # Stage 1: Research
            products_data = await self.stage_1_product_research(nicho, products_to_find=10)
            
            if products_data:
                # Stage 2: Create Shopify
                await self.stage_2_create_shopify_products(nicho, products_data)
                
                # Stage 3: Launch Ads
                if self.nichos_instances[nicho].products:
                    await self.stage_3_launch_ads(
                        nicho,
                        self.nichos_instances[nicho].products,
                        budget_daily=daily_budget / len(nichos)
                    )
        
        # Stage 4: Daily optimization loop
        logger.info("\n⏰ Iniciando loop de optimización diaria...\n")
        for day in range(1, days + 1):
            logger.info(f"📆 DÍA {day}/{days}")
            
            # Simular cambios en métricas (en producción sería datos reales)
            for product in self.all_products:
                if product.status != ProductStatus.KILLED:
                    # Simular revenue y spend
                    product.revenue += 50.0 * (day / 10)  # Aumenta cada día
                    product.spend += 20.0
                    product.unit_sales += 2
                    product.calculate_metrics()
            
            # Optimize
            await self.stage_4_daily_optimization()
            
            # Report diario
            if day % 7 == 0:  # Reporte semanal
                await self.generate_report()
            
            await asyncio.sleep(1)  # Simular delay
        
        # Final report
        logger.info("\n✅ AUTO PILOT COMPLETADO")
        return await self.generate_report()


async def main():
    """Punto de entrada principal"""
    
    # Validar configuración
    Config.print_status()
    
    # Iniciar orchestrator
    orchestrator = DropshipAIOrchestratorV2()
    
    # Ejecutar auto pilot
    report = await orchestrator.run_auto_pilot(
        nichos=Config.ACTIVE_NICHES[:2],  # Primeros 2 nichos para demo
        days=7,  # Demo: 7 días
        daily_budget=100
    )
    
    print("\n✅ Sistema completado. Reporte final guardado.")


if __name__ == "__main__":
    import sys
    
    print("\n" + "="*80)
    print("🤖 DROPSHIP AI ORCHESTRATOR V2.0")
    print("   Auto-Pilot Ready")
    print("="*80 + "\n")
    
    # Ejecutar
    asyncio.run(main())
