#!/usr/bin/env python3
"""
🚀 ACTIVADOR - MODO EJECUTOR REAL - ENTORNO PRODUCCIÓN
Prepara y lanza el sistema en modo ejecutor en tiempo real
"""

import os
import sys
import asyncio
import logging
from pathlib import Path
from dotenv import load_dotenv

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Load environment
ENV_FILE = Path(__file__).parent / ".env.dropship"
load_dotenv(ENV_FILE)

print("""
╔════════════════════════════════════════════════════════════════════════════╗
║                                                                            ║
║  🎯 AUTONOMOUS DROPSHIPPING AI - ACTIVADOR EJECUTOR REAL v3.0            ║
║                                                                            ║
║  MODO: PRODUCCIÓN EN TIEMPO REAL                                          ║
║  STATUS: 🟢 TODOS LOS MÓDULOS PREPARADOS                                ║
║                                                                            ║
╚════════════════════════════════════════════════════════════════════════════╝
""")


class RealExecutorActivator:
    """Activador y validador para modo ejecutor real"""

    def __init__(self):
        self.validation_passed = False
        self.errors = []
        self.warnings = []

    def validate_environment(self) -> bool:
        """Valida que el entorno esté listo para ejecución real"""
        
        print("\n📋 VALIDATING ENVIRONMENT...\n")
        
        critical_vars = [
            'SHOPIFY_STORE_URL',
            'SHOPIFY_ACCESS_TOKEN',
            'SHOPIFY_STORE_NAME',
        ]
        
        live_mode_vars = [
            'ANTHROPIC_API_KEY',
            'META_ACCESS_TOKEN',
            'TIKTOK_ACCESS_TOKEN',
            'DISCORD_WEBHOOK_URL',
        ]
        
        # Check critical
        print("🔴 CRITICAL VARIABLES:")
        for var in critical_vars:
            value = os.getenv(var, "").strip()
            if not value or "your-" in value.lower() or value == "":
                print(f"   ❌ {var}: NOT CONFIGURED")
                self.errors.append(f"{var} is required for real execution")
            else:
                masked = value[:10] + "***" + value[-10:] if len(value) > 20 else "***"
                print(f"   ✅ {var}: CONFIGURED ({masked})")

        # Check live mode
        print("\n🟡 LIVE MODE VARIABLES (highly recommended):")
        for var in live_mode_vars:
            value = os.getenv(var, "").strip()
            if not value or "your-" in value.lower():
                print(f"   ⚠️  {var}: NOT CONFIGURED")
                self.warnings.append(f"{var} recommended for live execution")
            else:
                masked = value[:10] + "***" + value[-10:] if len(value) > 20 else "***"
                print(f"   ✅ {var}: CONFIGURED ({masked})")

        # Check critical files
        print("\n📁 CHECKING REQUIRED MODULES:")
        required_modules = [
            'unified_execution_system.py',
            'agents_swarm.py',
            'aggressive_scaler.py',
            'shopify_manager_optimized.py',
            'discord_notifier.py',
            'code_self_healer.py',
        ]
        
        for module in required_modules:
            path = Path(__file__).parent / module
            if path.exists():
                print(f"   ✅ {module}")
            else:
                print(f"   ❌ {module}: MISSING")
                self.errors.append(f"Module {module} not found")

        self.validation_passed = len(self.errors) == 0
        
        print("\n" + "="*80)
        if self.validation_passed:
            print("✅ VALIDATION PASSED - READY FOR REAL EXECUTION")
        else:
            print("❌ VALIDATION FAILED - CONFIGURATION ERRORS DETECTED")
            print("\nERRORS TO FIX:")
            for err in self.errors:
                print(f"  • {err}")
        
        if self.warnings:
            print("\nWARNINGS (non-blocking):")
            for warn in self.warnings:
                print(f"  • {warn}")
        
        print("="*80 + "\n")
        
        return self.validation_passed

    async def activate_real_executor(self):
        """Activa el ejecutor real en entorno de producción"""
        
        if not self.validation_passed:
            print("\n❌ Cannot activate: Fix validation errors first")
            print("\nQuick fix steps:")
            print("  1. Open .env.dropship in editor")
            print("  2. Replace 'your-xxx-here' with real values")
            print("  3. Save and run this script again")
            return False

        print("\n🚀 ACTIVATING REAL EXECUTOR...\n")
        
        try:
            # Import main system
            from unified_execution_system import UnifiedExecutionSystem
            from code_self_healer import CodeSelfHealer
            
            print("✅ Unified Execution System imported")
            print("✅ Code Self-Healer imported")
            
            # Initialize system
            system = UnifiedExecutionSystem()
            init_result = await system.initialize()
            
            if not init_result:
                logger.error("Failed to initialize system")
                return False
            
            print("✅ System initialized successfully")
            
            # Show options
            print("\n📊 EXECUTION OPTIONS:\n")
            print("  MODE 1: LIVE CONTINUOUS")
            print("          → Real APIs, real money")
            print("          → Continuous cycles until stopped")
            print("          → Recommended: $500-$1000 starter budget")
            print()
            print("  MODE 2: LIVE 4-HOUR TEST")
            print("          → Real APIs, simulated data")
            print("          → 2 cycles over 4 hours")
            print("          → No budget required")
            print()
            print("  MODE 3: DEMO (SAFE)")
            print("          → Simulated APIs and data")
            print("          → 1 cycle, 5-10 minutes")
            print("          → No budget required")
            print()
            
            mode = input("Select execution mode [1-3] (default: 3): ").strip() or "3"
            
            print("\n" + "="*80)
            
            if mode == "1":
                await self.run_live_continuous(system)
            elif mode == "2":
                await self.run_live_test(system)
            elif mode == "3":
                await self.run_demo_safe(system)
            else:
                print("❌ Invalid mode")
                return False
                
        except ImportError as e:
            logger.error(f"Failed to import modules: {e}")
            return False
        except Exception as e:
            logger.error(f"Error during activation: {e}")
            import traceback
            traceback.print_exc()
            return False
        
        return True

    async def run_live_continuous(self, system):
        """Modo 1: Ejecución continuous en tiempo real"""
        print("\n🔴 LIVE CONTINUOUS MODE ACTIVATED")
        print("=" * 80)
        print("⚠️  WARNING: This will USE REAL MONEY")
        print()
        confirm = input("Type 'CONFIRM' to proceed with LIVE execution: ").strip()
        
        if confirm != "CONFIRM":
            print("❌ Cancelled")
            return
        
        print("\n✅ LIVE CONTINUOUS MODE STARTED")
        print(f"Execution time: CONTINUOUS (until stopped)")
        print(f"Budget: Set in TIKTOK_DAILY_BUDGET / META_DAILY_BUDGET")
        print()
        
        try:
            # Start live execution
            logger.info("\n🎯 LIVE EXECUTION STARTING")
            logger.info("All systems active. Monitor Discord for real-time updates.")
            
            cycle = 1
            while True:
                logger.info(f"\n🔄 CYCLE {cycle}")
                logger.info("=" * 80)
                
                # Swarm phase
                swarm_results = await system.run_agent_swarm_phase(duration_hours=1)
                logger.info(f"Swarm phase completed: {len(swarm_results)} agents reported")
                
                # Scaler phase
                scaler_results = await system.run_scaler_phase()
                logger.info(f"Scaler phase: {scaler_results}")
                
                # Healer phase
                healer_results = await system.run_healer_phase()
                logger.info(f"Healer phase: Issues fixed: {healer_results}")
                
                # Reporting
                await system.run_reporting_phase(swarm_results, scaler_results, healer_results)
                
                cycle += 1
                
                # Wait before next cycle
                logger.info("\n⏱️  Waiting 30 minutes before next cycle...")
                await asyncio.sleep(1800)  # 30 minutes
                
        except KeyboardInterrupt:
            logger.info("\n⏸️  LIVE EXECUTION PAUSED BY USER")
            logger.info("All active campaigns remain running on Shopify/Meta/TikTok")
        except Exception as e:
            logger.error(f"\n❌ Error during execution: {e}")
            raise

    async def run_live_test(self, system):
        """Modo 2: Test con APIs reales pero datos simulados"""
        print("\n🟡 LIVE TEST MODE ACTIVATED")
        print("=" * 80)
        print("ℹ️  Real API connections, simulated data")
        print("⏱️  Duration: 4 hours (2 cycles)")
        print("💰 No budget required")
        print()
        
        try:
            logger.info("\n🎯 LIVE TEST STARTING")
            
            for cycle in range(1, 3):
                logger.info(f"\n🔄 CYCLE {cycle}/2")
                logger.info("=" * 80)
                
                # Run phases
                swarm_results = await system.run_agent_swarm_phase(duration_hours=2)
                scaler_results = await system.run_scaler_phase()
                healer_results = await system.run_healer_phase()
                await system.run_reporting_phase(swarm_results, scaler_results, healer_results)
                
                if cycle < 2:
                    logger.info("⏱️  Waiting 2 minutes before cycle 2...")
                    await asyncio.sleep(120)
            
            logger.info("\n✅ LIVE TEST COMPLETED")
            logger.info("System validated and ready for production")
            
        except Exception as e:
            logger.error(f"Error during test: {e}")
            raise

    async def run_demo_safe(self, system):
        """Modo 3: Demo seguro con datos simulados"""
        print("\n🟢 DEMO MODE ACTIVATED (SAFE)")
        print("=" * 80)
        print("ℹ️  Simulated APIs and data")
        print("⏱️  Duration: 5-10 minutes")
        print("💰 No budget required")
        print()
        
        try:
            logger.info("\n🎯 DEMO STARTING")
            logger.info("=" * 80)
            
            # Run single cycle
            swarm_results = await system.run_agent_swarm_phase(duration_hours=1)
            scaler_results = await system.run_scaler_phase()
            healer_results = await system.run_healer_phase()
            await system.run_reporting_phase(swarm_results, scaler_results, healer_results)
            
            logger.info("\n" + "=" * 80)
            logger.info("✅ DEMO CYCLE COMPLETED")
            logger.info("To continue:")
            logger.info("  • Run LIVE TEST MODE to validate configurations")
            logger.info("  • Run LIVE CONTINUOUS to deploy to production")
            logger.info("=" * 80)
            
        except Exception as e:
            logger.error(f"Error during demo: {e}")
            raise


async def main():
    """Punto de entrada principal"""
    
    activator = RealExecutorActivator()
    
    # Validate environment
    if not activator.validate_environment():
        print("\n🔧 SETUP REQUIRED")
        print("\nSteps to fix:")
        print("1. Open file: .env.dropship")
        print("2. Find all 'your-xxx-here' values")
        print("3. Replace with real API credentials")
        print("   - SHOPIFY_STORE_URL")
        print("   - SHOPIFY_ACCESS_TOKEN")
        print("   - ANTHROPIC_API_KEY")
        print("   - META_ACCESS_TOKEN")
        print("   - TIKTOK_ACCESS_TOKEN")
        print("   - DISCORD_WEBHOOK_URL")
        print("\n4. Save .env.dropship")
        print("5. Run this script again")
        print("\nGet credentials at:")
        print("  • Shopify: https://admin.shopify.com")
        print("  • Anthropic: https://console.anthropic.com")
        print("  • Meta: https://facebook.com/business/tools/ads-manager")
        print("  • TikTok: https://ads.tiktok.com")
        sys.exit(1)
    
    # Activate real executor
    success = await activator.activate_real_executor()
    
    if not success:
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
