# 🚀 ACTIVADOR MODO EJECUTOR REAL - GUÍA RÁPIDA

## Estado del Sistema ✅

```
✅ Todas las dependencias instaladas
✅ Sistema de 12 agentes IA preparado
✅ Integración multi-plataforma lista
✅ Modo DEBUG y AUTO-HEALING activado
```

---

## 3 PASOS RÁPIDOS

### PASO 1: Obtener Credenciales (5 min)

```
1. SHOPIFY (CRÍTICO)
   → https://admin.shopify.com
   → Apps → Develop apps → Create app
   → Obtén: Store URL + Access Token

2. ANTHROPIC (CRÍTICO)  
   → https://console.anthropic.com/keys
   → Click "Create Key"
   → Obtén: sk-ant-xxx...

3. META ADS (IMPORTANTE)
   → https://facebook.com/business/tools/ads-manager
   → Obtén: Business Account ID + Access Token

4. TIKTOK ADS (IMPORTANTE)
   → https://ads.tiktok.com
   → Obtén: Access Token + Advertiser ID

5. DISCORD (IMPORTANTE)
   → Discord Server → Integrations → Webhooks
   → Create Webhook → Copy URL
```

### PASO 2: Configurar .env.dropship (3 min)

Abre archivo: `.env.dropship`

Busca y reemplaza:

```ini
# SECCIÓN SHOPIFY (líneas ~30-40)
SHOPIFY_STORE_URL=your-store.myshopify.com  → tutienda.myshopify.com
SHOPIFY_ACCESS_TOKEN=shpat_your-token      → shpat_xxxxx...

# SECCIÓN PRODUCT RESEARCH (líneas ~50-60)
ANTHROPIC_API_KEY=sk-ant-xxx               → sk-ant-xxxxx...

# SECCIÓN META ADS (líneas ~65-80)
META_BUSINESS_ACCOUNT_ID=number            → tu-id
META_ACCESS_TOKEN=EAAD...                  → EAAD...

# SECCIÓN TIKTOK (líneas ~85-100)  
TIKTOK_ACCESS_TOKEN=xxxxx                  → tu-token
TIKTOK_BUSINESS_ACCOUNT_ID=number          → tu-id

# SECCIÓN DISCORD (líneas ~110-125)
DISCORD_WEBHOOK_URL=https://discord.com... → tu-url-webhook
```

**GUARDAR ARCHIVO**

### PASO 3: Lanzar Ejecutor Real (1 min)

```powershell
python RUN_REAL_EXECUTOR.py
```

**Selecciona un modo:**

- **Opción 1**: DEMO (5 min, datos simulados, 100% seguro)
- **Opción 2**: LIVE TEST (20 min, APIs reales, datos simulados)
- **Opción 3**: LIVE CONTINUOUS (infinito, DINERO REAL)
- **Opción 4**: HYBRID (Demo → Test → Ask) - RECOMENDADO

---

## 🎯 FLUJO RECOMENDADO PARA NUEVOS USUARIOS

```
Usuario Nuevo:

1. Obtener credenciales (Step 1)
2. Configurar .env.dropship (Step 2)  
3. Ejecutar HYBRID MODE (Step 3, seleccionar opción 4)
   ↓
   a) Demo Mode ejecuta
   b) Test Mode ejecuta (valida APIs)
   c) Si todo OK → pregunta si continuar a LIVE
   ↓
   LISTO PARA PRODUCCIÓN
```

---

## 📊 MODOS DE EJECUCIÓN DETALLADOS

### DEMO (Opción 1)
```
Duración: 5-10 minutos
Datos: Simulados
Dinero gastado: $0
Perfecto para: Verificar que funciona el sistema
```

### LIVE TEST (Opción 2)
```
Duración: 15-20 minutos (simula 4 horas)
APIs: Reales (Shopify, Meta, TikTok)
Dinero: $0 (solo verifica conexiones)
Perfecto para: Validar credenciales antes de live
```

### LIVE CONTINUOUS (Opción 3)
```
Duración: INFINITO (hasta Ctrl+C)
Ciclos: Cada 30 minutos
Dinero: REAL ($500-$5000/mes típico)
Perfecto para: Producción autónoma escalada
```

### HYBRID (Opción 4 - RECOMENDADO)
```
Paso 1: DEMO (seguro)
Paso 2: TEST (valida)
Paso 3: Pregunta si pasar a LIVE
Perfecto para: Usuarios principiantes
```

---

## 🔄 CICLOS AUTÓNOMOS

Cada ciclo ejecuta:

```
┌─────────────────────────────────────────────────┐
│ 🐝 SWARM PHASE (1 hora)                        │
│ 12 agentes paralelos:                          │
│   • 3 Product Hunters (buscan trending)        │
│   • 3 Optimizers (mejoran CTR/CPC)             │
│   • 2 Scalers (escalan ganadores 3x)           │
│   • 2 Analysts (descubren patrones)            │
│   • 1 Healer (corrige bugs)                    │
│   • 1 Experimenter (prueba nuevas tácticas)   │
└─────────────────────────────────────────────────┘
         ↓
┌─────────────────────────────────────────────────┐
│ 📈 SCALER PHASE (30 min)                       │
│ • Identifica ganadores (ROAS > 3x)             │
│ • Presupuesto -> top 2-3 productos             │
│ • Proyecta 3x-10x growth en 30 días            │
└─────────────────────────────────────────────────┘
         ↓
┌─────────────────────────────────────────────────┐
│ 🔧 HEALER PHASE (15 min)                       │
│ • Detecta errores de código                    │
│ • Valida integraciones                         │
│ • Repara automáticamente                       │
└─────────────────────────────────────────────────┘
         ↓
┌─────────────────────────────────────────────────┐
│ 📊 REPORTING PHASE (5 min)                     │
│ • Compila métricas                             │
│ • Envía Discord notification                   │
│ • Google Sheets actualización                  │
└─────────────────────────────────────────────────┘

TOTAL POR CICLO: 2 horas →  Repetir indefinidamente
```

---

## 💰 PRESUPUESTO RECOMENDADO

```
Principiante:   $500-$1000  (1-2 meses de prueba)
Intermedio:     $1000-$5000 (escalado agresivo)
Avanzado:       $5000+      (multi-store, multi-channel)
```

---

## 📱 MONITOREO EN TIEMPO REAL

El sistema envía actualizaciones a:

1. **Discord** (real-time alerts)
   - Cambios de presupuesto
   - Ganadores identificados
   - Bugs detectados y reparados

2. **Google Sheets** (dashboard vivo)
   - ROAS por producto
   - Gasto por día
   - ROI total

3. **Consola local** (logs en vivo)
   - 12 agentes reportando
   - Decisiones en tiempo real

---

## 🛑 DETENCIÓN & CONTROL

```powershell
# Para durante la ejecución:
Ctrl+C

# Campañas activas en Shopify/Meta/TikTok permanecen ACTIVAS
# Solo detiene el ciclo local
```

---

## ✅ CHECKLIST PRE-EJECUCIÓN

- [ ] Credenciales Shopify obtenidas
- [ ] Credenciales Anthropic obtenidas
- [ ] Credenciales Meta obtenidas (opcional pero recomendado)
- [ ] Credenciales TikTok obtenidas (opcional pero recomendado)
- [ ] .env.dropship configurado
- [ ] Discord webhook configurado
- [ ] Presupuesto de prueba disponible ($500 mín)
- [ ] PREPARE_DEPENDENCIES.py ejecutado ✅
- [ ] RUN_REAL_EXECUTOR.py ready to launch ✅

---

## 🆘 PROBLEMAS COMUNES

### "Credenciales no configuradas"
→ Edita .env.dropship, reemplaza valores, guarda

### "API connection failed"  
→ Verifica credenciales en .env.dropship
→ Verifica conexión internet

### "Budget exceeded"
→ Set TIKTOK_DAILY_BUDGET + META_DAILY_BUDGET limits

### "Demo mode works, Test fails"
→ Hay problema con credenciales
→ Verifica formato exacto de tokens

---

## 📞 SOPORTE RÁPIDO

```
Sistema de Auto-Healing: Muy probable que se repare solo
Healer Agent: Detecta problemas automáticamente  
Discord Alerts: Notificaciones en tiempo real de errores
Code Scanner: detect_all_errors.py para diagnóstico manual
```

---

## 🎓 PRÓXIMOS PASOS DESPUÉS DE LANZAR

1. **Día 1**: DEMO mode (verificar que funciona)
2. **Día 1-2**: LIVE TEST mode (validar APIs)
3. **Día 2+**: LIVE CONTINUOUS (producción)
4. **Semana 1**: Monitorear Discord, ajustar budgets
5. **Semana 2**: Escalar presupuesto (si ROI > 3x)
6. **Semana 3+**: Multi-store, productos adicionales

---

## 🚀 ¡LISTO!

```powershell
python RUN_REAL_EXECUTOR.py
```

Selecciona opción 4 (Hybrid) para camino seguro.

¡El sistema será completamente autónomo a partir de allí!
