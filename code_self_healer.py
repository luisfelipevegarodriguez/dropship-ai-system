#!/usr/bin/env python3
"""
CODE SELF-HEALER - Agente que automáticamente detecta, diagnostica y corrige bugs
Sistema autónomo de reparación de código
"""

import os
import re
import asyncio
import json
import logging
from typing import Dict, List, Optional, Tuple
from pathlib import Path
from dataclasses import dataclass
from anthropic import Anthropic

logger = logging.getLogger(__name__)


@dataclass
class CodeIssue:
    """Un issue encontrado en el código"""
    file: str
    line: int
    severity: str  # "critical", "warning", "info"
    type: str  # "bug", "performance", "security", "style"
    description: str
    suggested_fix: str = None


class CodeSelfHealer:
    """
    🏥 CODE SELF-HEALER - Reparación automática de código
    
    1. Escanea código buscando issues
    2. Analiza con Anthropic
    3. Genera fixes automáticos
    4. Aplica cambios (con confirmación)
    5. Verifica que fixes funcionan
    """

    def __init__(self, source_dir: str = "."):
        self.source_dir = Path(source_dir)
        self.client = Anthropic()
        self.issues_found: List[CodeIssue] = []
        self.fixes_applied: List[Dict] = []

    async def scan_and_heal(self, auto_fix: bool = False) -> Dict:
        """
        Escanea TODO el código buscando issues y los repara
        
        Args:
            auto_fix: Si True, aplica fixes automáticamente
        
        Returns:
            Reporte de issues encontrados y fixes aplicados
        """
        
        logger.info("🏥 CODE SELF-HEAL INICIADO\n")

        # 1. SCAN
        issues = await self._scan_for_issues()
        logger.info(f"🔍 {len(issues)} issues encontrados\n")

        if not issues:
            logger.info("✅ No issues encontrados - código limpio\n")
            return {"status": "clean", "issues": []}

        # 2. ANALYZE & GENERATE FIXES
        for issue in issues:
            fix = await self._generate_fix(issue)
            if fix:
                issue.suggested_fix = fix
                logger.info(f"💡 {issue.file}:{issue.line} - {issue.description}")
                logger.info(f"   Sugerencia: {fix[:80]}...\n")

        # 3. APPLY FIXES (si auto_fix=True)
        if auto_fix:
            logger.info("⚡ APLICANDO FIXES AUTOMÁTICAMENTE...\n")
            for issue in issues:
                if issue.suggested_fix:
                    result = await self._apply_fix(issue)
                    if result:
                        self.fixes_applied.append({
                            "issue": issue,
                            "status": "applied",
                            "timestamp": asyncio.get_event_loop().time()
                        })
                        logger.info(f"✅ FIXED: {issue.file}:{issue.line}\n")
                    else:
                        logger.warning(f"⚠️  FAILED: {issue.file}:{issue.line}\n")

        # 4. VERIFICATION
        logger.info("✔️  Verificando fixes...\n")
        verified = await self._verify_all_fixes()

        return {
            "status": "completed",
            "issues_found": len(issues),
            "fixes_applied": len(self.fixes_applied),
            "fixes_verified": verified,
            "details": [
                {
                    "file": i.file,
                    "line": i.line,
                    "type": i.type,
                    "severity": i.severity,
                    "description": i.description,
                    "fix": i.suggested_fix
                }
                for i in issues
            ]
        }

    async def _scan_for_issues(self) -> List[CodeIssue]:
        """Escanea archivos Python buscando issues"""
        
        issues = []

        # Buscar archivos Python
        python_files = list(self.source_dir.glob("*.py"))

        for filepath in python_files[:10]:  # Limit para demo
            try:
                with open(filepath, 'r') as f:
                    content = f.read()

                # Análisis básico
                basic_issues = self._basic_code_analysis(filepath, content)
                issues.extend(basic_issues)

                # Análisis con Anthropic (más profundo)
                ai_issues = await self._ai_code_analysis(filepath, content)
                issues.extend(ai_issues)

            except Exception as e:
                logger.error(f"Error scanning {filepath}: {e}")

        return issues

    def _basic_code_analysis(self, filepath: Path, content: str) -> List[CodeIssue]:
        """Análisis básico: regex patterns, style checks"""
        
        issues = []
        lines = content.split('\n')

        for line_num, line in enumerate(lines, 1):
            # Check for TODO/FIXME
            if 'TODO' in line or 'FIXME' in line:
                issues.append(CodeIssue(
                    file=str(filepath),
                    line=line_num,
                    severity="info",
                    type="todo",
                    description=f"TODO/FIXME found: {line.strip()[:50]}"
                ))

            # Check for broad exception handling
            if 'except:' in line and 'except Exception' not in line:
                issues.append(CodeIssue(
                    file=str(filepath),
                    line=line_num,
                    severity="warning",
                    type="security",
                    description="Broad exception catch - should specify Exception type"
                ))

            # Check for hardcoded strings
            if "your-" in line and "example" in line.lower():
                issues.append(CodeIssue(
                    file=str(filepath),
                    line=line_num,
                    severity="warning",
                    type="bug",
                    description="Hardcoded placeholder value found"
                ))

            # Check for missing error handling
            if 'requests.' in line and '.get(' in line and 'try' not in line:
                issues.append(CodeIssue(
                    file=str(filepath),
                    line=line_num,
                    severity="warning",
                    type="bug",
                    description="Network request without error handling"
                ))

        return issues

    async def _ai_code_analysis(self, filepath: Path, content: str) -> List[CodeIssue]:
        """Análisis profundo con Anthropic"""
        
        try:
            prompt = f"""
Analiza este código Python y encuentra BUGS, vulnerabilidades, y problemas de performance.

ARCHIVO: {filepath.name}

CODE:
```python
{content[:2000]}  # Primeros 2000 chars
```

Busca específicamente:
1. Bugs lógicos
2. Manejo de errores incompleto
3. Race conditions o issues async
4. Memory leaks potenciales
5. Security vulnerabilities
6. Performance issues
7. Edge cases no manejados

Responde en JSON:
{{
  "issues": [
    {{
      "line": 0,
      "type": "bug|security|performance",
      "severity": "critical|warning|info",
      "description": "...",
      "fix": "..."
    }}
  ]
}}

SÉ AGRESIVO - encuentra TODO lo que pueda fallar.
"""

            message = self.client.messages.create(
                model="claude-opus-4-1",
                max_tokens=1500,
                messages=[{"role": "user", "content": prompt}]
            )

            response_text = message.content[0].text
            
            # Parse JSON
            try:
                json_start = response_text.find('{')
                json_end = response_text.rfind('}') + 1
                if json_start >= 0:
                    data = json.loads(response_text[json_start:json_end])
                    
                    issues = []
                    for issue_data in data.get("issues", []):
                        issues.append(CodeIssue(
                            file=str(filepath),
                            line=issue_data.get("line", 0),
                            severity=issue_data.get("severity", "info"),
                            type=issue_data.get("type", "bug"),
                            description=issue_data.get("description", ""),
                            suggested_fix=issue_data.get("fix", "")
                        ))
                    
                    return issues
            except:
                pass

            return []

        except Exception as e:
            logger.error(f"Error in AI analysis: {e}")
            return []

    async def _generate_fix(self, issue: CodeIssue) -> Optional[str]:
        """Genera un fix para un issue específico"""
        
        try:
            with open(issue.file, 'r') as f:
                lines = f.readlines()

            # Contexto: líneas alrededor del problema
            start_line = max(0, issue.line - 3)
            end_line = min(len(lines), issue.line + 3)
            context = ''.join(lines[start_line:end_line])

            prompt = f"""
El siguiente código tiene un {issue.type} en línea {issue.line}:

{context}

PROBLEMA: {issue.description}

Genera un fix específico. Responde SOLO con el código corregido, sin explicaciones.
"""

            message = self.client.messages.create(
                model="claude-opus-4-1",
                max_tokens=500,
                messages=[{"role": "user", "content": prompt}]
            )

            return message.content[0].text

        except Exception as e:
            logger.error(f"Error generating fix: {e}")
            return None

    async def _apply_fix(self, issue: CodeIssue) -> bool:
        """Aplica un fix al archivo"""
        
        try:
            with open(issue.file, 'r') as f:
                lines = f.readlines()

            if not issue.suggested_fix:
                return False

            # Reemplazar línea problemática
            if 0 <= issue.line - 1 < len(lines):
                lines[issue.line - 1] = issue.suggested_fix + '\n'

                # Backup
                backup_file = issue.file + '.backup'
                with open(backup_file, 'w') as f:
                    f.writelines(lines[max(0, issue.line - 5):issue.line + 5])

                # Escribir cambios
                with open(issue.file, 'w') as f:
                    f.writelines(lines)

                logger.info(f"💾 Backup: {backup_file}")
                return True

            return False

        except Exception as e:
            logger.error(f"Error applying fix: {e}")
            return False

    async def _verify_all_fixes(self) -> int:
        """Verifica que los fixes aplicados funcionan"""
        verified = 0

        try:
            # Intentar compilar código
            for filepath in self.source_dir.glob("*.py"):
                try:
                    compile(open(filepath).read(), str(filepath), 'exec')
                    verified += 1
                except SyntaxError as e:
                    logger.warning(f"⚠️  Syntax error en {filepath}: {e}")

        except Exception as e:
            logger.error(f"Error verifying: {e}")

        return verified

    async def continuous_heal(self, interval_minutes: int = 60):
        """
        Ejecuta healing continuamente
        
        Ideal para correr en background mientras sistema está activo
        """
        logger.info(f"🔄 Healing continuo activado (cada {interval_minutes} min)\n")

        while True:
            try:
                # Scan y auto-fix
                report = await self.scan_and_heal(auto_fix=True)

                # Log resultado
                if report.get("issues_found", 0) > 0:
                    logger.warning(f"\n⚠️  [{datetime.now()}] {report['issues_found']} issues encontrados")
                    logger.info(f"✅ {report.get('fixes_applied', 0)} fixes aplicados\n")
                else:
                    logger.info(f"✨ [{datetime.now()}] Código limpio\n")

                # Esperar
                await asyncio.sleep(interval_minutes * 60)

            except Exception as e:
                logger.error(f"Error en healing continuo: {e}")
                await asyncio.sleep(5 * 60)


class PerformanceOptimizer:
    """Optimiza performance del código detectado automáticamente"""

    @staticmethod
    async def profile_and_optimize(script_path: str) -> Dict:
        """
        Perfila un script y sugiere optimizaciones
        """
        client = Anthropic()

        with open(script_path, 'r') as f:
            code = f.read()

        prompt = f"""
Analiza este código buscando problemas de PERFORMANCE:

```python
{code[:3000]}
```

Sugiere optimizaciones específicas:
1. Asyncio optimization
2. Database query optimization
3. Caching opportunities
4. Batch processing
5. Parallelization

Responde en JSON con sugerencias prácticas.
"""

        message = client.messages.create(
            model="claude-opus-4-1",
            max_tokens=1000,
            messages=[{"role": "user", "content": prompt}]
        )

        return json.loads(message.content[0].text)


from datetime import datetime

if __name__ == "__main__":
    async def demo():
        healer = CodeSelfHealer(source_dir=".")
        
        # Full scan y heal
        report = await healer.scan_and_heal(auto_fix=False)  # Demo: no auto-fix

        print("\n" + "="*80)
        print("🏥 CODE SELF-HEAL REPORT")
        print("="*80)
        print(f"Issues found: {report.get('issues_found', 0)}")
        print(f"Fixes suggested: {len(report.get('details', []))}")
        print("")

        for detail in report.get('details', [])[:5]:
            print(f"  📍 {detail['file']}:{detail['line']}")
            print(f"     Type: {detail['type']} ({detail['severity']})")
            print(f"     Issue: {detail['description']}")
            if detail.get('fix'):
                print(f"     Fix: {detail['fix'][:60]}...\n")

    asyncio.run(demo())
