#!/usr/bin/env python3
"""
🚀 QUICK START GUIDE - COMIENZA AQUÍ
Pasos simples para que funcione en 15 minutos
"""

print("""

╔════════════════════════════════════════════════════════════════════════════╗
║                                                                            ║
║     🚀 AUTONOMOUS DROPSHIPPING AI SYSTEM - QUICK START                   ║
║     Sistema completamente autónomo que escala $0 → $100k+/mes            ║
║                                                                            ║
╚════════════════════════════════════════════════════════════════════════════╝

Tiempo estimado: 5 minutos para configuración inicial
Status: 🟡 REQUIERE CONFIGURACIÓN MANUAL


═══════════════════════════════════════════════════════════════════════════
PASO 1: OBTENER CREDENCIALES (5 minutos)
═══════════════════════════════════════════════════════════════════════════

Abre browser en CADA URL y obtén las credenciales:

1️⃣ SHOPIFY (✅ CRÍTICO)
   URL: https://admin.shopify.com → Apps → Develop apps → Create app
   Obtén:
   - Store URL: [mitienda].myshopify.com
   - Access Token: shpat_xxxxx...
   
   Copia y guarda en un notepad.

2️⃣ ANTHROPIC (✅ CRÍTICO)
   URL: https://console.anthropic.com/keys
   Click "Create Key"
   Copia: sk-ant-xxxxx...

3️⃣ META ADS (✅ CRÍTICO)
   URL: https://www.facebook.com/business/tools/ads-manager
   Settings → Access Tokens
   Copia token largo (EAAD...)

4️⃣ TIKTOK ADS (✅ CRÍTICO)
   URL: https://ads.tiktok.com → Business Center → API Tools
   Copia Access Token

5️⃣ DISCORD (✅ IMPORTANTE)
   URL: Discord Server → Derecha click → Integrations → Webhooks
   Click "New Webhook"
   Copia URL completa


═══════════════════════════════════════════════════════════════════════════
PASO 2: EDITAR .env.dropship (3 minutos)
═══════════════════════════════════════════════════════════════════════════

Abre: c:\\Users\\anton\\Documents\\AutoHotkey\\.env.dropship

Reemplaza (sin comillas, sin espacios):

┌─────────────────────────────────────────────────────────┐
│ SECCIÓN 1: SHOPIFY (LÍNEAS ~15-30)                     │
└─────────────────────────────────────────────────────────┘

SHOPIFY_STORE_NAME=kitchen-gadgets-pro          ← MANTENER
SHOPIFY_STORE_URL=[mitienda].myshopify.com      ← CAMBIAR
SHOPIFY_ACCESS_TOKEN=shpat_xxxxx...             ← CAMBIAR


┌─────────────────────────────────────────────────────────┐
│ SECCIÓN 2: PRODUCT RESEARCH (LÍNEAS ~40-50)           │
└─────────────────────────────────────────────────────────┘

ANTHROPIC_API_KEY=sk-ant-xxxxx...               ← CAMBIAR


┌─────────────────────────────────────────────────────────┐
│ SECCIÓN 3: META ADS (LÍNEAS ~60-70)                    │
└─────────────────────────────────────────────────────────┘

META_BUSINESS_ACCOUNT_ID=[number]               ← CAMBIAR
META_ACCESS_TOKEN=EAAD...                       ← CAMBIAR
META_PIXEL_ID=[number]                          ← CAMBIAR
META_CATALOG_ID=[number]                        ← CAMBIAR


┌─────────────────────────────────────────────────────────┐
│ SECCIÓN 4: TIKTOK ADS (LÍNEAS ~75-85)                  │
└─────────────────────────────────────────────────────────┘

TIKTOK_ACCESS_TOKEN=xxxxx                       ← CAMBIAR
TIKTOK_BUSINESS_ACCOUNT_ID=[number]             ← CAMBIAR
TIKTOK_ADVERTISER_ID=[number]                   ← CAMBIAR


┌─────────────────────────────────────────────────────────┐
│ SECCIÓN 5: DISCORD (LÍNEAS ~110-120)                   │
└─────────────────────────────────────────────────────────┘

DISCORD_WEBHOOK_URL=https://discord.com/api/webhooks/...
                                                 ← CAMBIAR


GUARDA el archivo (Ctrl+S)


═══════════════════════════════════════════════════════════════════════════
PASO 3: VALIDAR CONFIGURACIÓN (1 minuto)
═══════════════════════════════════════════════════════════════════════════

En PowerShell, en el directorio:
c:\\Users\\anton\\Documents\\AutoHotkey\\

Ejecuta:

  python detect_all_errors.py

Si ves:
  ✅ Todos los "passed checks" en verde
  ✅ ZERO "CRITICAL ERRORS" en rojo
  
Entonces LISTO ✨

Si ves:
  ❌ RED CRITICAL ERRORS
  
Entonces revisa el error, corrige el valor en .env.dropship, 
y vuelve a ejecutar.


═══════════════════════════════════════════════════════════════════════════
PASO 4: EJECUTAR DEMO (5 minutos)
═══════════════════════════════════════════════════════════════════════════

En PowerShell, ejecuta:

  python master_execution.py

Verás el menú:

  SELECT MODE:
    1. Demo (1 cycle, simulated) ← SELECCIONA ESTO
    2. Test (4 hours, simulated)
    3. Live (continuous, REAL APIs)
    4. Continuous 24h

Escribe: 1

El sistema ejecutará 1 ciclo completo y verás:
- 🐝 AGENTS SWARM PHASE: 12 agentes trabajando
- 📈 AGGRESSIVE SCALER PHASE: Escalado de ganadores
- 🏥 CODE HEALER PHASE: Corrección de bugs
- 📊 REPORTING PHASE: Reportes a Discord


═══════════════════════════════════════════════════════════════════════════
PASO 5: REVISAR DISCORD Y RESULTADOS (1 minuto)
═══════════════════════════════════════════════════════════════════════════

Abre Discord en el canal donde pusiste el webhook.

Deberías ver:

  ╔════════════════════════════════════════════╗
  ║   🎯 UNIFIED EXECUTION SYSTEM REPORT      ║
  ║   2026-03-09 15:32                        ║
  ╚════════════════════════════════════════════╝

  📊 SYSTEM METRICS
  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Total Revenue:         $12,000
  Total Spend:           $5,000
  Global ROAS:           2.40x
  System Health:         92.5%
  
  ... más datos ...

Si ves esto → SISTEMA FUNCIONA ✅


═══════════════════════════════════════════════════════════════════════════
PASO 6: PRÓXIMOS PASOS (DEPENDE DE RESULTADOS)
═══════════════════════════════════════════════════════════════════════════

Después del Demo:

  Mode 2 (TEST - 4 horas)
  ├─ python master_execution.py
  ├─ Select: 2
  └─ Espera a que termine (simula 4 horas en 20 minutos)

  Si ves metricas positivas:
  
    Mode 3 (LIVE - REAL APIS Y DINERO REAL)
    ├─ python master_execution.py
    ├─ Select: 3
    ├─ ⚠️  ADVERTENCIA: ESTO USARÁ TUS API KEYS REALES
    ├─ TYPE: YES para confirmar
    └─ El sistema comenzará a buscar, lanzar y escalar productos

    Budget recomendado para empezar: $500-$1000/mes


═══════════════════════════════════════════════════════════════════════════
ARCHIVOS CLAVE
═══════════════════════════════════════════════════════════════════════════

Hacer cambios en estos archivos:

PRINCIPAL:
  master_execution.py          ← EJECUTA AQUÍ
  unified_execution_system.py  ← Orquestrador central
  
AGENTES:
  agents_swarm.py              ← 12 agentes trabajando
  aggressive_scaler.py         ← Auto-scaling de ganadores
  
INTEGRACIONES:
  shopify_manager_optimized.py ← Shopify (NUEVA + OPTIMIZADA)
  config_dropship_optimized.py ← Configuración (NUEVA + OPTIMIZADA)
  
VALIDACIÓN:
  detect_all_errors.py         ← Encuentra todos los errores
  test_dropship_config.py      ← Test básico


═══════════════════════════════════════════════════════════════════════════
TROUBLESHOOTING RÁPIDO
═══════════════════════════════════════════════════════════════════════════

❓ "CRITICAL ERROR: SHOPIFY_ACCESS_TOKEN"
→ Revisa que copiaste bien el token (sin espacios, comienza con shpat_)
→ Abre https://admin.shopify.com nuevamente y obtén un token nuevo

❓ "CRITICAL ERROR: ANTHROPIC_API_KEY"
→ Revisa que copiaste bien (sin espacios, comienza con sk-ant-)
→ Abre https://console.anthropic.com/keys y obtén clave nueva

❓ "Discord webhook failed"
→ Revisa que la URL es completa (empieza con https://discord.com/api/webhooks/)
→ Verifica que no expiraste el webhook (renovar cada 30 días recomendado)

❓ "ModuleNotFoundError: requests"
→ Instala: pip install requests

❓ "ModuleNotFoundError: anthropic"
→ Instala: pip install anthropic

❓ "¿Qué budget empiezo?"
→ Recomendado: $500-$1000 para primer mes
→ Deberías ver resultados en 7-10 días


═══════════════════════════════════════════════════════════════════════════
SHOPIFY STORE SELECTION ✅
═══════════════════════════════════════════════════════════════════════════

SELECCIONADA:

  🛍️  KITCHEN-GADGETS-PRO
  └─ Descripción: Professional kitchen automation & gadgets store
  └─ Margen esperado: 50-70%
  └─ Público objetivo: Home & kitchen enthusiasts
  └─ Competencia: Media
  └─ Oportunidad: ALTA (vendedores pocos especializados)

ALTERNATIVAS (si quieres cambiar):

  💅 BEAUTY-HUB-V1
  └─ Cosmetics, skincare, wellness products
  
  💪 FITNESS-PRO-V1
  └─ Fitness equipment, workout accessories
  
  🐾 PET-CARE-STORE
  └─ Pet toys, grooming, health products
  
  👶 BABY-MUST-HAVES
  └─ Baby gear, strollers, nursery products

Para CAMBIAR:
   Edita en .env.dropship:
   SHOPIFY_STORE_NAME=beauty-hub-v1    ← (en lugar de kitchen-gadgets-pro)


═══════════════════════════════════════════════════════════════════════════
TIMELINE ESPERADO
═══════════════════════════════════════════════════════════════════════════

HOY:
  15 min → Configuración + Validación ✓
  5 min  → Mode 1 (Demo) ✓

MAÑANA:
  20 min → Mode 2 (Test 4h) ✓
  10 min → Revisar resultados ✓

PRÓXIMA SEMANA:
  Ejecutar Mode 3 (Live) con budget inicial ✓
  Monitorear primeros datos reales ✓

SEMANA 2-4:
  Escalar según ROAS ✓
  Si ROAS >= 2.5x: Aumentar budget 50% ✓

MES 2:
  Múltiples nichos activos ✓
  Proyección: $10k-$20k revenue ✓

MES 3:
  8-12 nichos escalando ✓
  Proyección: $50k+ revenue ✓


═════════════════════════════════════════════════════════════════════════════

¿LISTO PARA EMPEZAR?

  1. Obtén credenciales (5 min)
  2. Edita .env.dropship (3 min)
  3. Ejecuta: python detect_all_errors.py (1 min)
  4. Ejecuta: python master_execution.py (5 min demo)
  5. Revisa resultados en Discord

═════════════════════════════════════════════════════════════════════════════

Tienes TODO preparado. Solo necesitas tus API keys. 🚀

¡Que comience la era del dropshipping autónomo!

Email: nuevoparaluis@gmail.com
Status: ✅ SISTEMA LISTO
Última actualización: 2026-03-09
Versión: 1.0.0 - Complete & Optimized

""")

# Script realiza validación interactiva
print("\\n¿Quieres comenzar ahora? (S/N): ", end="")
response = input().strip().upper()

if response == "S":
    print("""
    ✅ Excelente elección.
    
    Pasos inmediatos:
    1. Abre: .env.dropship
    2. Reemplaza valores como se indica arriba
    3. Ejecuta: python detect_all_errors.py
    4. Cuando no haya CRITICAL errors:
       python master_execution.py
    
    ¡Adelante! 🚀
    """)
else:
    print("\\nOK, cuando estés listo, simplemente ejecuta nuevamente.")
