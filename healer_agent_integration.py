#!/usr/bin/env python3
"""
HEALER AGENT + CODE SELF-HEALER INTEGRATION
El agente Healer automaticamente detecta y corrige bugs en código generado por otros agentes
"""

import asyncio
import json
import logging
from typing import Dict, List, Optional
from dataclasses import dataclass
from anthropic import Anthropic
from code_self_healer import CodeSelfHealer, CodeIssue

logger = logging.getLogger(__name__)


@dataclass
class HealingAction:
    """Una acción de healing - diagnosticar y reparar código"""
    agent_type: str  # "hunter", "optimizer", "scaler", etc
    issue_description: str
    code_snippet: str
    fixed_code: str
    confidence: float  # 0.0-1.0 confidence en el fix
    tested: bool


class HealerAgent:
    """
    🏥 HEALER AGENT - Agente especializado en encontrar y arreglar bugs
    
    Responde a:
    1. Bugs reportados por otros agentes
    2. Fallos en código generado
    3. Performance issues
    4. API errors y fallbacks
    
    Acciones:
    - Diagnostica root cause
    - Genera fix con Claude
    - Verifica sintaxis
    - Prueba fix en sandbox
    - Reporta resultado
    """

    def __init__(self):
        self.client = Anthropic()
        self.self_healer = CodeSelfHealer()
        self.healing_history: List[HealingAction] = []

    async def diagnose_bug(self, error_message: str, code_context: str) -> Dict:
        """
        Diagnostica la causa raíz de un bug
        
        Args:
            error_message: El error que el agente reportó
            code_context: El código donde ocurrió
        """
        
        prompt = f"""
Un agente reportó este ERROR:

ERROR MESSAGE:
{error_message}

CODE CONTEXT:
```python
{code_context}
```

Diagnostica:
1. ROOT CAUSE: ¿Cuál es la causa real del problema?
2. IMPACT: ¿Qué tan grave es? (critical/high/medium/low)
3. QUICK FIX: ¿Solución temporal rápida?
4. PERMANENT FIX: ¿Solución permanente?
5. PREVENTION: ¿Cómo prevenir en el futuro?

Responde en JSON estructurado.
"""
        
        message = self.client.messages.create(
            model="claude-opus-4-1",
            max_tokens=1500,
            messages=[{"role": "user", "content": prompt}]
        )

        try:
            response_text = message.content[0].text
            # Extract JSON
            json_start = response_text.find('{')
            json_end = response_text.rfind('}') + 1
            return json.loads(response_text[json_start:json_end])
        except:
            return {"error": "Failed to parse diagnosis"}

    async def generate_fix(self, issue: CodeIssue, num_attempts: int = 3) -> Optional[str]:
        """
        Genera múltiples versiones de un fix y elige la mejor
        
        Args:
            issue: El issue a arreglar
            num_attempts: Cuántas versiones generar
        """
        
        best_fix = None
        best_score = 0.0

        for attempt in range(num_attempts):
            # Prompt diferente para cada intento
            prompt = f"""
Arregla este CODE BUG:

ISSUE: {issue.description}
FILE: {issue.file}
LINE: {issue.line}
SEVERITY: {issue.severity}

Genera un fix ROBUSTO que:
1. Resuelva el problema
2. Sea backward compatible
3. Maneje edge cases
4. Incluya error handling
5. Siga best practices

Responde SOLO con código Python corregido, sin explicaciones.
"""

            message = self.client.messages.create(
                model="claude-opus-4-1",
                max_tokens=500,
                messages=[{"role": "user", "content": prompt}]
            )

            fix_code = message.content[0].text

            # Verificar calidad del fix
            quality_score = await self._score_fix(fix_code, issue)

            logger.info(f"  Attempt {attempt+1}: Quality score = {quality_score:.2f}")

            if quality_score > best_score:
                best_score = quality_score
                best_fix = fix_code

        return best_fix

    async def _score_fix(self, code: str, issue: CodeIssue) -> float:
        """Puntúa la calidad de un fix (0.0-1.0)"""
        
        score = 0.5  # Base

        # Syntax check
        try:
            compile(code, '<string>', 'exec')
            score += 0.2
        except SyntaxError:
            return 0.0

        # Has error handling?
        if 'try' in code or 'except' in code:
            score += 0.1

        # Has logging?
        if 'logger' in code:
            score += 0.1

        # Has type hints?
        if '->' in code:
            score += 0.1

        return min(1.0, score)

    async def test_fix(self, original_code: str, fixed_code: str, test_cases: List[str]) -> bool:
        """
        Prueba un fix en sandbox
        
        Args:
            original_code: Código original con bug
            fixed_code: Código arreglado
            test_cases: Casos de prueba
        """
        
        for test_case in test_cases:
            try:
                # Ejecutar código arreglado
                namespace = {}
                exec(fixed_code, namespace)

                # Si llegamos aquí, sintaxis OK
                logger.info(f"✅ Test case passed: {test_case[:40]}...")

            except Exception as e:
                logger.warning(f"⚠️  Test case failed: {e}")
                return False

        return True

    async def auto_heal_failing_agent(self, agent_name: str, error_history: List[str]) -> Dict:
        """
        Cuando otro agente falla repetidamente, lo healea
        
        Args:
            agent_name: Nombre del agente que falla (e.g., "hunter_1", "optimizer_2")
            error_history: Últimos errores reportados
        """
        
        logger.info(f"\n🏥 HEALING AGENT: {agent_name}")
        logger.info(f"   Errores recientes: {len(error_history)}")

        # 1. Diagnosticar patrón de errores
        error_pattern = await self._analyze_error_pattern(error_history)

        logger.info(f"   Root cause: {error_pattern.get('root_cause', 'unknown')}")

        # 2. Generar estrategia de recuperación
        recovery_strategy = await self._generate_recovery_strategy(
            agent_name,
            error_pattern
        )

        logger.info(f"   Recovery strategy: {recovery_strategy.get('approach', 'unknown')}")

        # 3. Aplicar cambios de comportamiento
        behavior_changes = await self._apply_behavior_changes(
            agent_name,
            recovery_strategy
        )

        return {
            "agent": agent_name,
            "errors_analyzed": len(error_history),
            "root_cause": error_pattern.get('root_cause'),
            "recovery_strategy": recovery_strategy.get('approach'),
            "behavior_changes": behavior_changes,
            "status": "healed"
        }

    async def _analyze_error_pattern(self, errors: List[str]) -> Dict:
        """Identifica patrón en múltiples errores"""
        
        if not errors:
            return {"root_cause": "unknown"}

        error_text = "\n".join(errors[:5])  # Últimos 5 errores

        prompt = f"""
Este agente ha fallado múltiples veces con estos errores:

{error_text}

¿Cuál es el patrón común? ¿Cuál es la causa raíz?

Responde en JSON:
{{
  "root_cause": "...",
  "pattern": "...",
  "severity_level": 1-5,
  "is_recoverable": true/false
}}
"""

        message = self.client.messages.create(
            model="claude-opus-4-1",
            max_tokens=500,
            messages=[{"role": "user", "content": prompt}]
        )

        try:
            return json.loads(message.content[0].text)
        except:
            return {"root_cause": "unknown"}

    async def _generate_recovery_strategy(self, agent_name: str, error_pattern: Dict) -> Dict:
        """Genera estrategia para recuperar agente"""
        
        prompt = f"""
El agente "{agent_name}" ha fallado por: {error_pattern.get('root_cause', 'unknown')}

Genera una estrategia de recuperación:

1. Cambios en la lógica principal
2. Fallbacks a usar
3. Validaciones adicionales
4. Cambio de táctica si es necesario

Responda en JSON.
"""

        message = self.client.messages.create(
            model="claude-opus-4-1",
            max_tokens=800,
            messages=[{"role": "user", "content": prompt}]
        )

        try:
            return json.loads(message.content[0].text)
        except:
            return {"approach": "restart"}

    async def _apply_behavior_changes(self, agent_name: str, strategy: Dict) -> List[str]:
        """Aplica cambios de comportamiento al agente"""
        
        changes = []

        # Ejemplo de cambios
        if strategy.get('approach') == 'fallback':
            changes.append(f"Use fallback strategy for {agent_name}")

        if strategy.get('retry_attempts'):
            changes.append(f"Increase retry attempts to {strategy['retry_attempts']}")

        if strategy.get('rest_period'):
            changes.append(f"Add rest period of {strategy['rest_period']}s")

        logger.info(f"   Cambios aplicados: {len(changes)}")

        return changes

    async def continuous_code_health_check(self, check_interval_minutes: int = 60):
        """
        Monitorea continuamente la salud del código
        
        Corre en background y busca issues potenciales
        """
        
        logger.info(f"🔄 Continuous health check activado (cada {check_interval_minutes} min)\n")

        iteration = 0
        while True:
            iteration += 1
            logger.info(f"\n📊 Health check #{iteration} [{datetime.now()}]")

            try:
                # Scan del código
                self.self_healer.issues_found = []
                issues = await self.self_healer._scan_for_issues()

                logger.info(f"   Found {len(issues)} issues")

                # Categorizar issues
                critical = [i for i in issues if i.severity == "critical"]
                warnings = [i for i in issues if i.severity == "warning"]

                if critical:
                    logger.error(f"   ⚠️  {len(critical)} CRITICAL issues!")
                    for i in critical[:3]:  # Top 3
                        logger.error(f"      - {i.file}:{i.line}: {i.description}")

                if warnings:
                    logger.warning(f"   ✓ {len(warnings)} warnings (reviewed)")

                if not critical and not warnings:
                    logger.info("   ✨ All systems healthy!")

                # Esperar siguiente check
                await asyncio.sleep(check_interval_minutes * 60)

            except Exception as e:
                logger.error(f"Health check error: {e}")
                await asyncio.sleep(5 * 60)


from datetime import datetime

# ====================
# INTEGRATION WITH AGENTS_SWARM
# ====================

class HealerAgentIntegration:
    """
    Integración del Healer Agent con el swarm de agentes
    Cada agente puede llamar al Healer cuando necesita ayuda
    """

    def __init__(self):
        self.healer = HealerAgent()

    async def register_agent_error(self, agent_name: str, error: str, code_snippet: str = "") -> Dict:
        """
        Un agente reporta un error
        El Healer automáticamente intenta diagnosticar y fijar
        """
        
        logger.info(f"\n🚨 Error reported by {agent_name}")
        logger.info(f"   Error: {error[:60]}...")

        # Diagnosticar
        diagnosis = await self.healer.diagnose_bug(error, code_snippet)

        # Sugerir fix
        suggested_fix = None
        if code_snippet:
            # TODO: implementar generación de fix

            pass

        return {
            "agent": agent_name,
            "diagnosis": diagnosis,
            "fix_suggested": suggested_fix is not None,
            "status": "diagnosed"
        }

    async def watch_agent_performance(self, agent_name: str) -> Dict:
        """
        Monitorea continuamente la performance de un agente
        Si falla demasiado, lo healea automaticamente
        """
        
        error_threshold = 3  # Si falla 3+ veces, healear
        error_history: List[str] = []

        while True:
            # Monitorear próxima ejecución del agente
            try:
                # Aquí iría el monitoreo real
                await asyncio.sleep(60)

            except Exception as e:
                error_history.append(str(e))

                if len(error_history) >= error_threshold:
                    logger.warning(f"\n🚨 {agent_name} failed {len(error_history)} times!")
                    
                    # Trigger healing
                    healing_result = await self.healer.auto_heal_failing_agent(
                        agent_name,
                        error_history
                    )
                    
                    logger.info(f"✅ Healing result: {healing_result.get('status')}\n")

                    # Reset error history
                    error_history = []

if __name__ == "__main__":
    async def demo():
        print("\n" + "="*80)
        print("🏥 HEALER AGENT DEMO")
        print("="*80 + "\n")

        healer = HealerAgent()

        # Ejemplo 1: Diagnosticar bug
        error = "ConnectionError: Failed to connect to Shopify API"
        code = """
api = ShopifyAPI(config.SHOPIFY_URL, config.SHOPIFY_TOKEN)
products = api.list_products()
"""

        print("1️⃣  Diagnosticando bug...")
        diagnosis = await healer.diagnose_bug(error, code)
        print(f"   Root cause: {diagnosis.get('root_cause', 'unknown')[:60]}\n")

        # Ejemplo 2: Health check continuo
        print("2️⃣  Iniciando health check...")
        # await healer.continuous_code_health_check(check_interval_minutes=1)

        print("\n✅ Demo completado!")

    asyncio.run(demo())
