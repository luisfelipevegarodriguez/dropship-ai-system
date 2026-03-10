#!/usr/bin/env python3
"""
MASTER EXECUTION SCRIPT
Inicia el UNIFIED EXECUTION SYSTEM con todos los módulos

Ejecuta:
  python master_execution.py

O en background:
  python master_execution.py &
  nohup python master_execution.py > execution.log 2>&1 &
"""

import asyncio
import sys
import logging
from pathlib import Path

# Import all systems
from unified_execution_system import UnifiedExecutionSystem
from code_self_healer import CodeSelfHealer
from healer_agent_integration import HealerAgent

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


async def main():
    """Punto de entrada principal"""
    
    # Banner
    print("\n" + "="*80)
    print("🚀 AUTONOMOUS DROPSHIPPING AI SYSTEM - MASTER EXECUTION")
    print("="*80)
    print(f"""
╔════════════════════════════════════════════════════════════════════════════╗
║                                                                            ║
║  🎯 OBJETIVO:                                                            ║
║  Sistema completamente autónomo que escala de $0 → $100k+/mes             ║
║                                                                            ║
║  🐝 12 AGENTES ESPECIALIZADOS:                                           ║
║    • 3 Hunters: Buscan productos trending                               ║
║    • 3 Optimizers: Mejoran campaigns (CTR, cost)                         ║
║    • 2 Scalers: Escalan ganadores agresivamente                          ║
║    • 2 Analysts: Descubren patrones y oportunidades                      ║
║    • 1 Healer: Detecta y corrige bugs automáticamente                    ║
║    • 1 Experimenter: Prueba nuevas estrategias                           ║
║                                                                            ║
║  🔧 SISTEMAS DE SOPORTE:                                                 ║
║    • Code Self-Healer: Escanea y corrige código en tiempo real           ║
║    • Healer Agent Integration: Diagnostica y repara agentes              ║
║    • Aggressive Scaler: Proyecta 3x-10x growth en ganadores             ║
║    • Discord Reporting: Alertas en tiempo real                           ║
║    • Google Sheets Dashboard: Métricas en vivo                           ║
║                                                                            ║
║  📊 CICLO COMPLETO:                                                      ║
║    1. SWARM PHASE (1h):     Agentes buscan, lanzan, optimizan            ║
║    2. SCALER PHASE (30m):   Escala ganadores 3x en 30 días              ║
║    3. HEALER PHASE (15m):   Corrige bugs y optimiza código              ║
║    4. REPORTING PHASE (5m): Reporta a Discord y Sheets                  ║
║    → TOTAL: 2 horas → Repetir indefinidamente                           ║
║                                                                            ║
╚════════════════════════════════════════════════════════════════════════════╝
""")

    # Get execution mode
    print("\n📋 EXECUTION MODE:")
    print("  1. Demo (1 cycle, simulated data)")
    print("  2. Test (4 hours, simulated data)")
    print("  3. Live (continuous, REAL APIs)")
    print("  4. Continuous 24h (24 hours solo)")

    mode = input("\nSelect mode [1-4] (default: 1): ").strip() or "1"

    system = UnifiedExecutionSystem()

    try:
        if mode == "1":
            # Demo mode
            await run_demo_mode(system)
        elif mode == "2":
            # Test mode
            await run_test_mode(system)
        elif mode == "3":
            # Live mode
            await run_live_mode(system)
        elif mode == "4":
            # Continuous 24h
            await run_continuous_24h(system)
        else:
            logger.error("Invalid mode")

    except KeyboardInterrupt:
        logger.info("\n⏸️  System paused by user")
    except Exception as e:
        logger.error(f"\n❌ Error: {e}")


async def run_demo_mode(system):
    """Ejecuta 1 ciclo completo con datos simulados"""
    
    logger.info("\n▶️  DEMO MODE - 1 Complete Cycle\n")

    # Initialize
    init_ok = await system.initialize()
    if not init_ok:
        logger.error("Failed to initialize")
        return

    # Run one complete cycle
    swarm_results = await system.run_agent_swarm_phase(duration_hours=1)
    scaler_results = await system.run_scaler_phase()
    healer_results = await system.run_healer_phase()
    await system.run_reporting_phase(swarm_results, scaler_results, healer_results)

    logger.info("\n✨ Demo completed! System ready for production use.")
    logger.info("\nTo run continuously: python master_execution.py (and select mode 3 or 4)")


async def run_test_mode(system):
    """Ejecuta 4 horas de ciclos con datos simulados"""
    
    logger.info("\n▶️  TEST MODE - 4 Hours (2 cycles)\n")

    init_ok = await system.initialize()
    if not init_ok:
        logger.error("Failed to initialize")
        return

    for cycle in range(1, 3):
        logger.info(f"\n🔄 CYCLE {cycle}/2\n")

        swarm_results = await system.run_agent_swarm_phase(duration_hours=2)
        scaler_results = await system.run_scaler_phase()
        healer_results = await system.run_healer_phase()
        await system.run_reporting_phase(swarm_results, scaler_results, healer_results)

        if cycle < 2:
            logger.info("⏱️  Waiting 2 minutes before next cycle...\n")
            await asyncio.sleep(120)

    logger.info("\n✨ Test completed!")


async def run_live_mode(system):
    """Ejecuta contra APIs REALES con continuous loop"""
    
    logger.info("\n▶️  LIVE MODE - Continuous Execution\n")
    logger.warning("⚠️  This mode will use REAL APIs and spend REAL money!")
    
    confirm = input("\n⚠️  Are you sure? Type 'YES' to confirm: ")
    if confirm != "YES":
        logger.info("Execution cancelled")
        return

    # Continuous loop
    await system.run_continuous_loop(duration_hours=24, loop_interval_hours=2)


async def run_continuous_24h(system):
    """Ejecuta 24 horas de ciclos"""
    
    logger.info("\n▶️  CONTINUOUS MODE - 24 Hours\n")

    init_ok = await system.initialize()
    if not init_ok:
        logger.error("Failed to initialize")
        return

    # 24 horas = 12 ciclos de 2 horas
    for cycle in range(1, 13):
        logger.info(f"\n🔄 CYCLE {cycle}/12\n")

        swarm_results = await system.run_agent_swarm_phase(duration_hours=1)
        scaler_results = await system.run_scaler_phase()
        healer_results = await system.run_healer_phase()
        await system.run_reporting_phase(swarm_results, scaler_results, healer_results)

        if cycle < 12:
            logger.info("⏱️  Waiting 2 hours before next cycle...\n")
            logger.info("(Press Ctrl+C to stop early)")
            await asyncio.sleep(2 * 3600)  # 2 hours

    logger.info("\n✨ 24-hour execution completed!")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as e:
        print(f"\n❌ Fatal error: {e}")
        sys.exit(1)
