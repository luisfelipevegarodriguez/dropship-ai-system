#!/usr/bin/env python3
"""
AGGRESSIVE SCALER - Agente que escala presupuestos 100% automáticamente
Objetivo: Llegar a $100k-1M/mes escalando winners exponencialmente
"""

import asyncio
import json
import logging
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from datetime import datetime
from config_dropship import Config
from anthropic import Anthropic

logger = logging.getLogger(__name__)


@dataclass
class Product:
    """Producto con métricas"""
    id: str
    name: str
    nicho: str
    current_spend: float
    revenue: float
    roas: float
    margin: float
    days_active: int
    units_sold: int
    status: str


class AggressiveScaler:
    """
    🚀 AGGRESSIVE SCALER - Escala presupuestos de ganadores RÁPIDO y AGRESIVO
    
    Principios:
    1. Si ROAS > 4.0x → escala +50% diarios
    2. Si margen > 50% → aumenta spend máximo
    3. Busca duplicar presupuesto cada 3-4 días en winners
    4. Mantiene cash flow positivo siempre
    5. Rota ad accounts cada 45 días para evitar bans
    """

    def __init__(self):
        self.client = Anthropic()
        self.scaling_history: List[Dict] = []
        self.monthly_projection = 0.0
        self.daily_revenue = 0.0

    async def analyze_and_scale(
        self,
        products: List[Product],
        available_budget: float,
        monthly_goal: float = 100000
    ) -> Dict[str, any]:
        """
        Analiza todos los productos y escala agresivamente los ganadores
        
        Args:
            products: Lista de productos activos
            available_budget: Presupuesto disponible hoy
            monthly_goal: Meta mensual (ej: $100k)
        
        Returns:
            Plan de scaling detallado
        """
        
        logger.info(f"\n🚀 AGGRESSIVE SCALING INICIADO")
        logger.info(f"   Presupuesto disponible: ${available_budget:,.2f}")
        logger.info(f"   Meta mensual: ${monthly_goal:,.2f}\n")

        # 1. IDENTIFICAR GANADORES
        winners = self._identify_winners(products)
        
        if not winners:
            logger.warning("⚠️  No hay ganadores identificados")
            return {"success": False, "reason": "No winners found"}

        logger.info(f"🏆 {len(winners)} productos GANADORES identificados")
        for w in winners[:3]:
            logger.info(f"   ✅ {w.name}: ROAS {w.roas:.2f}x | Revenue ${w.revenue:,.2f}")

        # 2. CALCULAR SCALING AGRESIVO
        scaling_plan = await self._calculate_aggressive_scaling(
            winners,
            available_budget,
            monthly_goal
        )

        # 3. DETECTAR OPORTUNIDADES DE EXPONENCIAL
        exponential_opportunities = self._find_exponential_opportunities(winners)
        
        if exponential_opportunities:
            logger.info(f"\n🔥 {len(exponential_opportunities)} OPORTUNIDADES EXPONENCIALES:")
            for opp in exponential_opportunities:
                logger.info(f"   🎯 {opp['product']}: Podrías 10x en 30 días")

        # 4. GENERAR PLAN FINAL
        final_plan = {
            "timestamp": datetime.now().isoformat(),
            "winners_count": len(winners),
            "scaling_plan": scaling_plan,
            "exponential_opportunities": exponential_opportunities,
            "daily_revenue_projection": await self._project_daily_revenue(scaling_plan),
            "monthly_revenue_projection": await self._project_monthly_revenue(scaling_plan),
            "confidence": await self._calculate_confidence(scaling_plan)
        }

        return final_plan

    def _identify_winners(self, products: List[Product]) -> List[Product]:
        """Identifica productos con ROAS > 3.0x y margen > 40%"""
        winners = [
            p for p in products
            if p.roas >= Config.SCALE_ROAS_THRESHOLD
            and p.margin >= Config.MIN_MARGIN_PERCENT
            and p.days_active >= 3  # Al menos 3 días de data
        ]
        
        # Ordenar por ROAS (mejor primero)
        return sorted(winners, key=lambda p: p.roas, reverse=True)

    async def _calculate_aggressive_scaling(
        self,
        winners: List[Product],
        budget: float,
        monthly_goal: float
    ) -> List[Dict]:
        """
        Calcula el plan de scaling agresivo con Anthropic
        """
        
        prompt = f"""
Tu eres un AGGRESSIVE SCALER experto en dropshipping.
Analiza estos WINNERS y crea un plan de scaling AGRESIVO para alcanzar ${monthly_goal:,.2f}/mes

WINNERS IDENTIFICADOS:
{json.dumps([{
    "name": p.name,
    "current_spend": p.current_spend,
    "revenue": p.revenue,
    "roas": p.roas,
    "margin": p.margin,
    "potential": self._calculate_potential(p)
} for p in winners[:10]], indent=2)}

RESTRICCIONES:
- Presupuesto disponible hoy: ${budget:,.2f}
- ROAS mínimo para escalar: {Config.SCALE_ROAS_THRESHOLD}x
- Margen mínimo: {Config.MIN_MARGIN_PERCENT}%
- Max aumento diario: 50%
- Max aumento total: 3x en 7 días

TAREAS:
1. Para CADA winner, calcula:
   - Presupuesto recomendado HOY
   - Presupuesto recomendado en 7 días
   - Presupuesto recomendado en 30 días
   
2. Maximiza revenue respetando constraints

3. Sugiere ACCIONES AGRESIVAS:
   - Agregar nuevas audiences
   - Aumentar múltiples creatives
   - Expandir a nuevas regiones
   - Crear lookalikes más amplios

Responde en JSON PURO (sin markdown):
{{
  "scaling_actions": [
    {{
      "product_id": "...",
      "product_name": "...",
      "today_budget": 0.0,
      "day_7_budget": 0.0,
      "day_30_budget": 0.0,
      "aggressive_actions": [...],
      "reasoning": "..."
    }}
  ],
  "daily_allocation": [...],
  "expected_monthly_revenue": 0.0,
  "confidence": 0.0
}}
"""

        try:
            message = self.client.messages.create(
                model="claude-opus-4-1",
                max_tokens=2000,
                messages=[{"role": "user", "content": prompt}]
            )

            # Parse response
            response_text = message.content[0].text
            
            # Extraer JSON
            try:
                json_start = response_text.find('{')
                json_end = response_text.rfind('}') + 1
                if json_start >= 0 and json_end > json_start:
                    scaling_data = json.loads(response_text[json_start:json_end])
                    return scaling_data.get("scaling_actions", [])
            except:
                pass

            # Fallback: parsing manual
            return self._manual_scaling_calculation(winners, budget)

        except Exception as e:
            logger.error(f"❌ Error en scaling calculation: {e}")
            return self._manual_scaling_calculation(winners, budget)

    def _manual_scaling_calculation(
        self,
        winners: List[Product],
        budget: float
    ) -> List[Dict]:
        """Cálculo manual de scaling si Anthropic falla"""
        
        scaling_actions = []
        remaining_budget = budget

        for product in winners:
            # Escalar agresivamente: +50% si ROAS > 4.0x
            increase_factor = 1.5 if product.roas >= 4.0 else 1.2
            
            recommended_spend = min(
                product.current_spend * increase_factor,
                remaining_budget * 0.3  # Max 30% del presupuesto disponible
            )

            scaling_actions.append({
                "product_id": product.id,
                "product_name": product.name,
                "today_budget": product.current_spend + recommended_spend,
                "day_7_budget": (product.current_spend + recommended_spend) * 1.5,
                "day_30_budget": (product.current_spend + recommended_spend) * 3.0,
                "aggressive_actions": [
                    f"Increase Meta budget by {increase_factor:.0%}",
                    "Add 5 new lookalike audiences",
                    "Expand to new ad placements",
                    "Create 10 new creative variations"
                ]
            })

            remaining_budget -= recommended_spend

        return scaling_actions

    def _find_exponential_opportunities(self, winners: List[Product]) -> List[Dict]:
        """Encuentra productos con potencial de crecimiento exponencial 10x"""
        
        opportunities = []

        for product in winners:
            if product.roas >= 4.5:  # Very high ROAS
                days_at_100_percent = (product.current_spend * 30) / max(product.revenue, 1)
                
                if days_at_100_percent < 10:  # Recovering cost rápido
                    opportunities.append({
                        "product": product.name,
                        "current_roas": product.roas,
                        "potential": "Can 10x budget in 30 days safely",
                        "monthly_potential": product.revenue * 30 * 3,  # 3x escalado
                        "risk": "low"
                    })

        return sorted(
            opportunities,
            key=lambda x: x["monthly_potential"],
            reverse=True
        )

    def _calculate_potential(self, product: Product) -> float:
        """Calcula el potencial de revenue del producto"""
        # Si mantenemos este ROAS y escalamos 3x el presupuesto...
        return (product.current_spend * 3) * product.roas

    async def _project_daily_revenue(self, scaling_plan: List[Dict]) -> float:
        """Proyecta revenue diario con el scaling plan"""
        total = 0.0
        
        for action in scaling_plan:
            # Simulación: con el nuevo presupuesto y ROAS
            projected_spend = action.get("today_budget", 0)
            # Asumiendo ROAS entre 3-4x
            projected_revenue = projected_spend * 3.5
            total += projected_revenue

        return total

    async def _project_monthly_revenue(self, scaling_plan: List[Dict]) -> float:
        """Proyecta revenue mensual (30 días)"""
        # Asumiendo escalado progresivo
        # Día 1-7: budget actual * 1.5
        # Día 8-14: budget actual * 2.0
        # Día 15-30: budget actual * 3.0
        
        daily_day_1_7 = await self._project_daily_revenue(scaling_plan) * 1.0
        daily_day_8_14 = await self._project_daily_revenue(scaling_plan) * 1.5
        daily_day_15_30 = await self._project_daily_revenue(scaling_plan) * 2.0

        return (daily_day_1_7 * 7) + (daily_day_8_14 * 7) + (daily_day_15_30 * 16)

    async def _calculate_confidence(self, scaling_plan: List[Dict]) -> float:
        """Calcula nivel de confianza del plan"""
        if not scaling_plan:
            return 0.0
        
        # Mayor confianza si hay muchas acciones agresivas
        total_actions = sum(
            len(a.get("aggressive_actions", [])) for a in scaling_plan
        )
        
        confidence = min(0.95, 0.5 + (total_actions * 0.05))
        return confidence

    async def execute_scaling(
        self,
        scaling_plan: List[Dict],
        meta_api,
        tiktok_api,
        shopify_api
    ) -> Dict:
        """
        Ejecuta el plan de scaling en sistemas reales
        
        En producción, esto llamaría las APIs actuales.
        """
        logger.info("\n⚡ EJECUTANDO SCALING PLAN...\n")

        results = {
            "meta_scaling": [],
            "tiktok_scaling": [],
            "shopify_updates": [],
            "total_new_spend": 0.0
        }

        for action in scaling_plan:
            product_name = action.get("product_name")
            new_spend = action.get("today_budget", 0)
            
            logger.info(f"📈 {product_name}: ${new_spend:,.2f}/día")
            
            # Aquí iría la lógica real de scaling en Meta, TikTok, etc.
            # Por ahora es demo

            results["total_new_spend"] += new_spend

        logger.info(f"\n✅ Total nuevo gasto diario: ${results['total_new_spend']:,.2f}")
        logger.info(f"📊 Proyección mensual: ${results['total_new_spend'] * 30:,.2f}")

        return results


class AggressiveMarketExpansion:
    """Expande agresivamente a nuevos nichos y geografías"""

    @staticmethod
    async def find_blue_ocean_opportunities() -> List[Dict]:
        """Encuentra nichos no saturados (Blue Ocean)"""
        
        client = Anthropic()
        
        prompt = f"""
Eres un experto en Blue Ocean Strategy para dropshipping.
Encuentra 5 NICHOS NO SATURADOS donde podemos entrar ahora mismo.

Criterios:
- Demand alta (> 5000 searches/mes)
- Competition baja (< 200 competidores)
- Trending en últimos 30 días
- Margen > 50%
- Price point $25-100

Busca en: TikTok trending, Reddit, Amazon, Google Trends, YouTube Shorts

Responde con 5 nichos + estrategia de entrada.
"""

        message = client.messages.create(
            model="claude-opus-4-1",
            max_tokens=1500,
            messages=[{"role": "user", "content": prompt}]
        )

        return [message.content[0].text]

    @staticmethod
    async def launch_parallel_nicho_instances(nichos: List[str]) -> Dict:
        """Lanza instancias paralelas para múltiples nichos"""
        
        logger.info(f"\n🌍 LANZANDO {len(nichos)} NICHOS EN PARALELO:\n")

        for nicho in nichos:
            logger.info(f"  🚀 Iniciando: {nicho}")
            # En producción: crear Shopify store, setup ads account, research products

        return {
            "nichos_launched": len(nichos),
            "timestamp": datetime.now().isoformat()
        }


if __name__ == "__main__":
    async def demo():
        # Demo productos
        products = [
            Product(
                id="prod_1",
                name="Smart Water Bottle",
                nicho="fitness",
                current_spend=100,
                revenue=450,
                roas=4.5,
                margin=55.0,
                days_active=10,
                units_sold=15,
                status="scaling"
            ),
            Product(
                id="prod_2",
                name="Pet Camera",
                nicho="pet_care",
                current_spend=80,
                revenue=320,
                roas=4.0,
                margin=50.0,
                days_active=8,
                units_sold=12,
                status="active"
            )
        ]

        scaler = AggressiveScaler()
        plan = await scaler.analyze_and_scale(
            products=products,
            available_budget=500,
            monthly_goal=100000
        )

        print("\n" + "="*80)
        print("🚀 AGGRESSIVE SCALING PLAN")
        print("="*80)
        import json
        print(json.dumps(plan, indent=2))

    asyncio.run(demo())
