# 🚀 DROPSHIP AI - Sistema Autónomo de Dropshipping con IA

Sistema completamente automatizado para ejecutar dropshipping de $0 a $100k+/mes con márgenes 40-70% usando Zapier + Shopify + Meta Ads + TikTok Ads.

## 📊 Características

✅ **Automación 100%**: Research → Shopify → Ads → Optimize  
✅ **Múltiples Nichos**: Ejecuta en paralelo (kitchen, fitness, beauty, etc.)  
✅ **Zapier Integration**: Automatiza todo sin código manual  
✅ **Shopify Multi-Store**: Soporta múltiples tiendas simultáneamente  
✅ **Meta + TikTok Ads**: Lanzamiento automático con lookalikes + CBO  
✅ **Optimización Diaria**: Mata productos malos, escala ganadores  
✅ **Índices de Control**: Márgenes, ROAS, presupuestos, umbrales  
✅ **Reportes Automáticos**: Dashboard con métricas en tiempo real  

## 🏗️ Estructura del Proyecto

```
.
├── config_dropship.py          # Configuración centralizada (INDEX)
├── .env.dropship              # Variables de entorno (Zapier, Shopify, Ads)
├── shopify_manager.py         # Integración Shopify API
├── zapier_manager.py          # Integración Zapier (workflows)
├── orchestrator.py            # Sistema autónomo principal
├── start_autopilot.py         # Script para iniciar auto pilot
├── requirements-dropship.txt  # Dependencias optimizadas
└── logs/
    └── dropship.log          # Log de ejecución
```

## ⚡ Instalación Rápida

### 1. Clonar y setup

```bash
cd c:\Users\anton\Documents\AutoHotkey

# Activar entorno virtual
.\.venv\Scripts\Activate.ps1

# Instalar dependencias
pip install -r requirements-dropship.txt
```

### 2. Configurar .env.dropship

```bash
# Copiar template
cp .env.dropship .env.dropship.local

# O crear manualmente con tus credenciales reales:
```

Necesitas conseguir estas claves:

| Servicio | Dónde conseguirlo | Variable |
|----------|------------------|----------|
| **Zapier** | https://zapier.com/app/settings/api | `ZAPIER_API_KEY` |
| **Shopify** | Admin → Apps → Develop Apps → API Credentials | `SHOPIFY_ACCESS_TOKEN` |
| **Meta Ads** | Business Manager → Settings | `META_ACCESS_TOKEN` |
| **TikTok Ads** | Ads Manager → Settings → API | `TIKTOK_ACCESS_TOKEN` |
| **Helium10** | https://www.helium10.com/app/settings/api | `HELIUM10_API_KEY` |
| **Anthropic (Claude)** | https://console.anthropic.com/keys | `ANTHROPIC_API_KEY` |

### 3. Validar configuración

```bash
python config_dropship.py
```

Esto mostrará ✅ o ❌ para cada clave configurada.

## 🚀 Ejecutar Auto Pilot

### Opción 1: Quick Start Interactivo

```bash
python start_autopilot.py
```

Te preguntará:
- Qué nichos ejecutar
- Duración (días)
- Presupuesto diario

### Opción 2: Ejecutar directamente (Python)

```python
import asyncio
from orchestrator import DropshipAIOrchestratorV2

async def main():
    orchestrator = DropshipAIOrchestratorV2()
    
    report = await orchestrator.run_auto_pilot(
        nichos=["kitchen_gadgets", "pet_care", "beauty"],
        days=30,
        daily_budget=300  # $300/día = $9,000 en 30 días
    )
    
    print(report)

asyncio.run(main())
```

### Opción 3: Automatizar con Windows Task Scheduler

Para que se ejecute diariamente a las 2 AM:

```powershell
# Script: run_daily_autopilot.ps1
$pythonPath = "C:\Users\anton\Documents\AutoHotkey\.venv\Scripts\python.exe"
$scriptPath = "C:\Users\anton\Documents\AutoHotkey\start_autopilot.py"

& $pythonPath $scriptPath
```

Luego crear una tarea programada en Windows Task Scheduler.

## 📊 ÍNDICES DE CONFIGURACIÓN

En `.env.dropship` puedes ajustar estos parámetros:

```ini
# BUSINESS PARAMETERS
MIN_MARGIN_PERCENT=40              # Margen mínimo (%)
MAX_CPA_PERCENT_OF_MARGIN=30       # CPA máximo (% del margen)

# BUDGETS
INITIAL_AD_BUDGET_PER_PRODUCT=100  # $100 para testear cada producto
MAX_DAILY_SPEND=500                # Máximo a gastar por día

# ROAS TARGETS
MIN_ROAS_THRESHOLD=2.0             # ROAS mínimo para mantener
SCALE_ROAS_THRESHOLD=4.0           # ROAS para escalar

# PRODUCT EVALUATION
DAYS_TO_EVALUATE=3                 # Días para evaluar producto
MIN_SALES_TO_CONTINUE=5            # Ventas mínimas para mantener

# ÍNDICES ACTIVOS
ACTIVE_NICHES=kitchen_gadgets,pet_care,beauty  # Nichos a ejecutar
MIN_PRODUCT_IMAGES=15              # Imágenes por producto
MIN_CREATIVE_VARIANTS=10           # Variaciones de ad creatives
```

## 🔄 Flujo Automático

```
1. PRODUCT RESEARCH
   └─ Helium10 (demand, price, competition)
   └─ ChatGPT (viral potential analysis)

2. ASSET GENERATION
   └─ Flux AI (15-30 imágenes)
   └─ Claude (copy + hooks UGC)

3. SHOPIFY CREATION
   └─ Create product
   └─ Add images & copy
   └─ Setup fulfillment (Zendrop/AutoDS)
   └─ Create collections

4. ADS LAUNCH
   ├─ Meta Advantage+ Sales
   │  └─ Lookalike 1% + CBO + Advantage+ Audience
   │  └─ $50-150/día durante 48-72 h
   └─ TikTok Smart+ / Lookalike
      └─ Automated bidding

5. DAILY OPTIMIZATION
   ├─ KILL if ROAS < 2.0x (48h)
   ├─ SCALE if ROAS > 4.0x
   ├─ Update prices
   └─ Create new creatives

6. SCALING
   └─ +20-50% budget daily para ganadores
   └─ Duplicar creatives
   └─ Crear nuevas instancias
```

## 📈 Métricas & Reporting

El sistema genera reportes automáticos cada 24 horas:

```
📊 DROPSHIP AI ORCHESTRATOR - REPORTE DIARIO
════════════════════════════════════════════════
📈 RESUMEN GENERAL:
  - Total nichos: 3
  - Total productos: 45
  - Revenue total: $12,450.00
  - Spend total: $4,200.00
  - ROAS global: 2.96x

📍 POR NICHO:
  kitchen_gadgets:
    - active_products: 12
    - kill_rate: 73%
    - total_revenue: $7,200.00
    - avg_roas: 3.45x

  pet_care:
    - active_products: 8
    - kill_rate: 68%
    - total_revenue: $3,150.00
    - avg_roas: 2.80x
```

Stored en: `logs/dropship.log`

## 🛠️ Personalización

### Cambiar Parámetros de Negocio

Edita `.env.dropship`:

```ini
# Márgenes más agresivos
MIN_MARGIN_PERCENT=35

# Presupuestos mayores
INITIAL_AD_BUDGET_PER_PRODUCT=250
MAX_DAILY_SPEND=1000

# ROAS más demandante
MIN_ROAS_THRESHOLD=3.0
SCALE_ROAS_THRESHOLD=5.0
```

### Agregar Nuevos Nichos

```ini
# En .env.dropship
ACTIVE_NICHES=kitchen_gadgets,pet_care,beauty,fitness,home_automation,outdoor
```

### Múltiples Tiendas Shopify

```ini
# Setup en .env.dropship
SHOPIFY_STORE_1_URL=store1.myshopify.com
SHOPIFY_STORE_1_TOKEN=shpat_token1

SHOPIFY_STORE_2_URL=store2.myshopify.com
SHOPIFY_STORE_2_TOKEN=shpat_token2
```

## 🔐 Seguridad

- ✅ Todas las claves en `.env.dropship` (NO commitearlo a Git)
- ✅ Logs encriptados (logs/dropship.log)
- ✅ Rate limiting en Zapier API
- ✅ Validación de márgenes antes de gastar

## 🚨 Troubleshooting

### "Missing ZAPIER_API_KEY"
→ Edita `.env.dropship` y agrega tu clave de Zapier

### "Connection error to Shopify"
→ Verifica `SHOPIFY_ACCESS_TOKEN` tenga permisos de Admin API

### "ROAS muy bajo"
→ Aumenta `MIN_ROAS_THRESHOLD` en config o revisa targeting de ads

### "Demasiados productos killed"
→ Baja `MIN_MARGIN_PERCENT` o `MIN_SALES_TO_CONTINUE`

## 📚 Documentación Completa

- [Zapier Setup Guide](./docs/ZAPIER_SETUP.md)
- [Shopify API Reference](./docs/SHOPIFY_SETUP.md)
- [Meta Ads Configuration](./docs/META_SETUP.md)
- [TikTok Ads Configuration](./docs/TIKTOK_SETUP.md)

## 💡 Tips para Máximo Éxito

1. **Empieza con 1 nicho** → 3 nichos → 10 nichos (así escalas gradualmente)
2. **Presupuesto bajo de test** → $100/día para validar → $500+/día para escalar
3. **Monitorea ROAS diariamente** → Matá rápido los que no funcionan
4. **Rota nichos cada 30-60 días** → Evita market saturation
5. **Audita márgenes** → Sube precios si margen < 40%

## 📞 Soporte

Para issues, checks:
1. Valida config: `python config_dropship.py`
2. Revisa logs: `tail -f logs/dropship.log`
3. Test individual APIs en Python REPL

## 📄 Licencia

Uso personal. No redistribuir sin permiso.

---

**Made with 🤖 & 💰 para tu dropshipping autónomo**

*Última actualización: Marzo 2026*
