#!/usr/bin/env python3
"""
AGENTS SWARM - Ejército de agentes autónomos
Múltiples agentes trabajando en paralelo buscando oportunidades y optimizando
"""

import asyncio
import random
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, field
from enum import Enum
from datetime import datetime
import logging

from config_dropship import Config
from anthropic import Anthropic

logger = logging.getLogger(__name__)


class AgentType(Enum):
    """Tipos de agentes en el swarm"""
    HUNTER = "hunter"           # Busca oportunidades agresivamente
    OPTIMIZER = "optimizer"      # Optimiza campaigns
    SCALER = "scaler"           # Escala presupuestos agresivamente
    ANALYST = "analyst"         # Analiza datos y encuentra patrones
    HEALER = "healer"           # Corrige código y bugs
    EXPERIMENTER = "experimenter"  # Prueba nuevas estrategias


@dataclass
class Agent:
    """Agente autónomo individual"""
    id: str
    type: AgentType
    nicho: str = None
    status: str = "idle"
    tasks_completed: int = 0
    revenue_generated: float = 0.0
    last_action: str = None
    last_action_time: datetime = field(default_factory=datetime.now)
    
    # IA client
    client: Anthropic = None

    async def think(self, context: str) -> str:
        """Usa Claude para razonar y tomar decisiones"""
        if not self.client:
            self.client = Anthropic()

        try:
            message = self.client.messages.create(
                model="claude-opus-4-1",  # Modelo más poderoso para agentes
                max_tokens=500,
                system=self._get_system_prompt(),
                messages=[
                    {"role": "user", "content": context}
                ]
            )
            return message.content[0].text
        except Exception as e:
            logger.error(f"❌ Error en think() del agente {self.id}: {e}")
            return ""

    def _get_system_prompt(self) -> str:
        """System prompt específico por tipo de agente"""
        prompts = {
            AgentType.HUNTER: """
Tú eres un MARKET HUNTER - agente de dropshipping agresivo.
Tu objetivo: Encontrar oportunidades de venta altas (ROAS > 4x, margen > 50%).
Analiza tendencias en TikTok, Amazon, Google Trends.
Sugiere nichos no explorados y productos trending.
Sé agresivo, proactivo y astuto.
Responde en JSON: {"products": [...], "confidence": 0.0-1.0, "next_action": "..."}
""",
            AgentType.OPTIMIZER: """
Tú eres un CAMPAIGN OPTIMIZER - experto en Meta Ads y TikTok Ads.
Tu objetivo: Mejorar ROAS de campañas existentes.
Analiza: targeting, creative performance, landing pages.
Sugiere cambios específicos (audience tweaks, creative rotation, budget allocation).
Responde en JSON: {"optimizations": [...], "expected_improvement": 0.0-5.0}
""",
            AgentType.SCALER: """
Tú eres un AGGRESSIVE SCALER - especialista en crecimiento exponencial.
Tu objetivo: Escalar presupuestos de products winners rápidamente.
Analiza ROAS, margen, inventory, cash flow.
Sugiere aumentos de presupuesto (20-50% diarios max).
Sé calculador pero agresivo. Responde en JSON.
""",
            AgentType.ANALYST: """
Tú eres un DATA ANALYST - descubridor de patrones.
Tu objetivo: Encontrar correlaciones y oportunidades ocultas.
Analiza: nicho performance, seasonal trends, customer segments.
Descubre qué funciona y por qué.
Responde en JSON: {"patterns": [...], "opportunities": [...]}
""",
            AgentType.HEALER: """
Tú eres un CODE HEALER - debugger y fixer autónomo.
Tu objetivo: Encontrar y corregir bugs en código.
Analiza: errores de lógica, performance issues, edge cases.
Sugiere fixes específicas y mejoras.
Responde en JSON: {"bugs_found": [...], "fixes": [...]}
""",
            AgentType.EXPERIMENTER: """
Tú eres un EXPERIMENTER - probador de nuevas estrategias.
Tu objetivo: Probar nuevos enfoques que podrían escalar revenues.
Idea: nuevos nichos, nuevos ad formats, nuevas audiences.
Ten visi ón de futuro. Responde en JSON.
"""
        }
        return prompts.get(self.type, "Tú eres un agente de dropshipping autónomo.")

    def update_status(self, status: str, revenue: float = 0.0):
        """Actualiza status del agente"""
        self.status = status
        self.last_action = status
        self.last_action_time = datetime.now()
        self.revenue_generated += revenue
        self.tasks_completed += 1


@dataclass
class SwarmMetrics:
    """Métricas del swarm completo"""
    total_agents: int = 0
    active_agents: int = 0
    idle_agents: int = 0
    total_tasks_completed: int = 0
    total_revenue_generated: float = 0.0
    avg_revenue_per_agent: float = 0.0
    swarm_efficiency: float = 0.0  # % de agentes productivos


class AgentsSwarm:
    """
    🤖 EJÉRCITO DE AGENTES AUTÓNOMOS
    Múltiples agentes especializados trabajando en paralelo
    """

    def __init__(self, swarm_size: int = 12):
        """
        Inicializa el swarm
        
        Args:
            swarm_size: Número total de agentes (distribuidos por tipo)
        """
        self.swarm_size = swarm_size
        self.agents: List[Agent] = []
        self.tasks_queue: asyncio.Queue = asyncio.Queue()
        self.completed_actions: List[Dict] = []
        self.metrics = SwarmMetrics()
        
        self._create_swarm()

    def _create_swarm(self):
        """Crea el swarm con agentes de diferentes tipos"""
        # Distribuir agentes por tipo
        distribution = {
            AgentType.HUNTER: 3,         # 3 hunters buscando oportunidades
            AgentType.OPTIMIZER: 3,       # 3 optimizer mejorando campaigns
            AgentType.SCALER: 2,          # 2 scalers creciendo agresivamente
            AgentType.ANALYST: 2,         # 2 analysts encontrando patrones
            AgentType.HEALER: 1,          # 1 healer corrigiendo bugs
            AgentType.EXPERIMENTER: 1     # 1 experimenter probando nuevas ideas
        }

        agent_id = 0
        for agent_type, count in distribution.items():
            for i in range(count):
                agent = Agent(
                    id=f"agent_{agent_type.value}_{i}",
                    type=agent_type,
                    nicho=random.choice(Config.ACTIVE_NICHES) if Config.ACTIVE_NICHES else "general"
                )
                self.agents.append(agent)
                agent_id += 1

        self.metrics.total_agents = len(self.agents)
        logger.info(f"✅ Swarm creado con {len(self.agents)} agentes")

    async def run_autonomous_loop(self, duration_hours: int = 24):
        """
        Ejecuta el loop autónomo del swarm
        
        Args:
            duration_hours: Horas de ejecución
        """
        logger.info(f"\n🚀 SWARM INICIADO - {self.swarm_size} agentes trabajando")
        logger.info(f"   Duración: {duration_hours} horas\n")

        tasks = []
        
        # Crear tasks para cada agente
        for agent in self.agents:
            task = asyncio.create_task(
                self._agent_autonomous_worker(agent, duration_hours)
            )
            tasks.append(task)

        # Tarea de coordinación
        coordinator_task = asyncio.create_task(
            self._swarm_coordinator()
        )
        tasks.append(coordinator_task)

        # Ejecutar todo en paralelo
        await asyncio.gather(*tasks, return_exceptions=True)

        logger.info("\n✅ SWARM COMPLETADO")
        return self._generate_swarm_report()

    async def _agent_autonomous_worker(self, agent: Agent, duration_hours: int):
        """
        Loop autónomo de un agente individual
        
        Cada agente:
        1. Piensa qué hacer
        2. Ejecuta acciones
        3. Aprende de resultados
        4. Se corrige a sí mismo
        """
        import time
        start_time = time.time()
        max_duration = duration_hours * 3600  # segundos

        action_count = 0
        max_actions_per_session = 8  # Max acciones por sesión

        while (time.time() - start_time) < max_duration and action_count < max_actions_per_session:
            try:
                # 1. PENSAR - El agente razona qué hacer
                context = await self._get_current_context(agent)
                thought = await agent.think(context)

                # 2. ACTUAR - El agente ejecuta basado en su pensamiento
                action = await self._execute_agent_action(agent, thought)

                # 3. APRENDER - Analizar resultado
                if action.get("success"):
                    agent.update_status(
                        f"✅ {action.get('action_type')}",
                        revenue=action.get("revenue", 0)
                    )
                    logger.info(
                        f"✅ {agent.id} ({agent.type.value}): {action.get('action_type')} | "
                        f"Revenue: ${action.get('revenue', 0):.2f}"
                    )

                    # Si es muy exitoso, hacer más
                    if action.get("revenue", 0) > 1000:
                        logger.warning(f"🔥 {agent.id} EN FUEGO! Continuando agresivamente...")
                        await asyncio.sleep(0.1)  # Continuar rápido
                    else:
                        await asyncio.sleep(random.uniform(0.5, 2))  # Pausas normales

                else:
                    agent.update_status(f"⚠️ {action.get('action_type')} - FALLÓ")
                    await asyncio.sleep(random.uniform(1, 3))

                # 4. AUTORREPACIÓN - Si el agente comete errores, se auto-corrige
                if action_count % 3 == 0:
                    await self._agent_self_heal(agent)

                action_count += 1
                self.completed_actions.append({
                    "agent_id": agent.id,
                    "timestamp": datetime.now().isoformat(),
                    "action": action
                })

            except Exception as e:
                logger.error(f"❌ Error en {agent.id}: {e}")
                agent.update_status(f"❌ ERROR: {str(e)[:50]}")
                await asyncio.sleep(2)

    async def _get_current_context(self, agent: Agent) -> str:
        """Crea contexto actual para el agente pensar"""
        # Simulación de datos reales que el agente analizaría
        return f"""
CONTEXTO ACTUAL PARA {agent.type.value.upper()}:

1. ESTADO DEL SISTEMA:
   - Nichos activos: {', '.join(Config.ACTIVE_NICHES[:3])}
   - Presupuesto disponible: ${Config.MAX_DAILY_SPEND}
   - ROAS target: {Config.SCALE_ROAS_THRESHOLD}x
   - Margen mínimo: {Config.MIN_MARGIN_PERCENT}%

2. DATOS RECIENTES:
   - Última revenue: ${random.uniform(500, 5000):.2f}
   - Número de productos: {random.randint(5, 50)}
   - Campañas activas: {random.randint(2, 12)}
   - Kill rate última semana: {random.uniform(50, 80):.1f}%

3. OPORTUNIDADES ENCONTRADAS:
   - Trending topics en TikTok: #gadgets, #fitness, #pets
   - Nichos con bajo competition: home gadgets
   - Price trend: productos $30-80 en demanda

Tu objetivo como {agent.type.value}:
Analiza esto y sugiere ACCIONES ESPECÍFICAS Y AGRESIVAS que podemos tomar AHORA.
Sé creativo, audaz, pero rentable.

Responde en JSON puro (sin markdown):
{{"action": "...", "reasoning": "...", "expected_roi": 0.0, "confidence": 0.0}}
"""

    async def _execute_agent_action(self, agent: Agent, thought: str) -> Dict[str, Any]:
        """
        Ejecuta una acción basada en el pensamiento del agente
        
        En producción, esto llamaría APIs reales.
        Aquí simulamos resultados realistas.
        """
        try:
            # Parse JSON response from agent thought
            import json
            
            # Intentar extraer JSON del thought
            try:
                action_data = json.loads(thought)
            except:
                # Si no es JSON válido, generar acción por defecto
                action_data = {
                    "action": "generic_optimization",
                    "expected_roi": random.uniform(1.5, 4.0)
                }

            # Simular ejecución de acción
            actions_by_type = {
                AgentType.HUNTER: {
                    "possible_actions": ["find_trending_niche", "research_new_product", "analyze_competitor"],
                    "success_rate": 0.7,
                    "avg_revenue": 800
                },
                AgentType.OPTIMIZER: {
                    "possible_actions": ["optimize_targeting", "improve_creative", "test_landing_page"],
                    "success_rate": 0.85,
                    "avg_revenue": 600
                },
                AgentType.SCALER: {
                    "possible_actions": ["scale_budget", "increase_lookalike", "expand_audience"],
                    "success_rate": 0.75,
                    "avg_revenue": 1500
                },
                AgentType.ANALYST: {
                    "possible_actions": ["analyze_patterns", "find_opportunity", "predict_trend"],
                    "success_rate": 0.8,
                    "avg_revenue": 400
                },
                AgentType.HEALER: {
                    "possible_actions": ["fix_bug", "optimize_code", "improve_performance"],
                    "success_rate": 0.9,
                    "avg_revenue": 0  # Los healer no generan revenue directo
                },
                AgentType.EXPERIMENTER: {
                    "possible_actions": ["test_new_audience", "try_new_format", "experiment_price"],
                    "success_rate": 0.6,
                    "avg_revenue": 300
                }
            }

            agent_actions = actions_by_type.get(agent.type, {})
            success_rate = agent_actions.get("success_rate", 0.5)
            
            # Simular resultado
            success = random.random() < success_rate

            if success:
                revenue = random.uniform(
                    agent_actions.get("avg_revenue", 0) * 0.5,
                    agent_actions.get("avg_revenue", 0) * 1.5
                )
                return {
                    "success": True,
                    "action_type": random.choice(agent_actions.get("possible_actions", ["action"])),
                    "revenue": revenue,
                    "details": thought[:100]
                }
            else:
                return {
                    "success": False,
                    "action_type": "attempt_failed",
                    "revenue": 0,
                    "details": "Action didn't yield expected results"
                }

        except Exception as e:
            return {
                "success": False,
                "action_type": "error",
                "revenue": 0,
                "details": str(e)
            }

    async def _agent_self_heal(self, agent: Agent):
        """El agente analiza sus propios errores y se auto-corrige"""
        if len(self.completed_actions) < 5:
            return

        # Analizar últimas acciones del agente
        recent_actions = [
            a for a in self.completed_actions[-10:]
            if a["agent_id"] == agent.id
        ]

        if not recent_actions:
            return

        # Calcular success rate
        successes = sum(1 for a in recent_actions if a["action"].get("success"))
        success_rate = successes / len(recent_actions) if recent_actions else 0

        if success_rate < 0.5:  # Si su success rate es bajo
            logger.warning(f"⚠️ {agent.id} tiene bajo success rate ({success_rate:.0%}). Self-healing...")
            
            # El agente piensa cómo mejorar
            healing_context = f"""
Eres {agent.id}. Tu success rate en últimas acciones fue {success_rate:.0%}.
¿Qué está saliendo mal? ¿Cómo puedes cambiar tu estrategia?
Sugiere 3 ajustes específicos para mejorar.
"""
            
            healing_thought = await agent.think(healing_context)
            logger.info(f"🩹 {agent.id} auto-healing: {healing_thought[:150]}...")
            
            # Actualizar estrategia del agente (en producción, esto guardaría histórico de aprendizaje)
            agent.status = "self_healing"

    async def _swarm_coordinator(self):
        """
        Coordinador del swarm
        Monitorea a todos los agentes, detecta oportunidades, orquesta colaboración
        """
        while True:
            try:
                # Cada 5 segundos, revisar estado del swarm
                await asyncio.sleep(5)

                # Actualizar métricas
                self._update_swarm_metrics()

                # Si hay oportunidad de colaboración, orquestar
                if len(self.completed_actions) >= 5:
                    await self._detect_collaboration_opportunities()

                # Logs de progreso
                if len(self.completed_actions) % 10 == 0:
                    logger.info(self._get_swarm_status())

            except Exception as e:
                logger.error(f"❌ Error en coordinador: {e}")
                await asyncio.sleep(5)

    def _update_swarm_metrics(self):
        """Actualiza métricas del swarm"""
        self.metrics.active_agents = sum(1 for a in self.agents if a.status != "idle")
        self.metrics.idle_agents = len(self.agents) - self.metrics.active_agents
        self.metrics.total_tasks_completed = sum(a.tasks_completed for a in self.agents)
        self.metrics.total_revenue_generated = sum(a.revenue_generated for a in self.agents)

        if self.agents:
            self.metrics.avg_revenue_per_agent = (
                self.metrics.total_revenue_generated / len(self.agents)
            )
            self.metrics.swarm_efficiency = (
                self.metrics.active_agents / len(self.agents) * 100
            )

    async def _detect_collaboration_opportunities(self):
        """Detecta cuándo múltiples agentes deberían colaborar"""
        # Por ej: Si un HUNTER encuentra oportunidad y un SCALER puede escalarla
        # Los agentes colaboran para explotar la oportunidad
        
        hunters = [a for a in self.agents if a.type == AgentType.HUNTER]
        scalers = [a for a in self.agents if a.type == AgentType.SCALER]

        if hunters and scalers and random.random() < 0.3:  # 30% de chance
            logger.info("🤝 COLLABORATION DETECTED - Hunters y Scalers se coordinan...")

    def _get_swarm_status(self) -> str:
        """Retorna status actual del swarm"""
        return f"""
🤖 SWARM STATUS:
   Active: {self.metrics.active_agents}/{self.metrics.total_agents}
   Tasks: {self.metrics.total_tasks_completed}
   Revenue: ${self.metrics.total_revenue_generated:,.2f}
   Avg/Agent: ${self.metrics.avg_revenue_per_agent:,.2f}
   Efficiency: {self.metrics.swarm_efficiency:.0f}%
"""

    def _generate_swarm_report(self) -> Dict[str, Any]:
        """Genera reporte final del swarm"""
        self._update_swarm_metrics()

        report = {
            "title": "🤖 AGENTS SWARM REPORT",
            "timestamp": datetime.now().isoformat(),
            "metrics": {
                "total_agents": self.metrics.total_agents,
                "total_tasks_completed": self.metrics.total_tasks_completed,
                "total_revenue_generated": self.metrics.total_revenue_generated,
                "avg_revenue_per_agent": self.metrics.avg_revenue_per_agent,
                "swarm_efficiency": f"{self.metrics.swarm_efficiency:.1f}%"
            },
            "agent_breakdown": {}
        }

        # Breakdown por tipo de agente
        for agent_type in AgentType:
            agents_of_type = [a for a in self.agents if a.type == agent_type]
            total_revenue = sum(a.revenue_generated for a in agents_of_type)
            total_tasks = sum(a.tasks_completed for a in agents_of_type)

            report["agent_breakdown"][agent_type.value] = {
                "count": len(agents_of_type),
                "total_tasks": total_tasks,
                "total_revenue": total_revenue,
                "avg_per_agent": total_revenue / len(agents_of_type) if agents_of_type else 0
            }

        return report


if __name__ == "__main__":
    async def main():
        swarm = AgentsSwarm(swarm_size=12)
        report = await swarm.run_autonomous_loop(duration_hours=1)  # 1 hora demo
        
        print("\n" + "="*80)
        import json
        print(json.dumps(report, indent=2))
        print("="*80)

    asyncio.run(main())
