# 🔐 GUÍA DE SETUP SIMPLIFICADO - REGISTRO ÚNICO CENTRALIZADO

## ⚡ NUEVO FLUJO DE SETUP (MUCHO MÁS SIMPLE)

```
ANTES (Complicado):
  1. Obtener credenciales Shopify
  2. Obtener credenciales Anthropic  
  3. Obtener credenciales Meta
  4. Obtener credenciales TikTok
  5. Obtener credenciales Discord
  6. Editar .env.dropship manualmente
  7. Ejecutar validador
  → TOTAL: 30+ minutos, muchos pasos, fácil de equivocarse

AHORA (Simpático):
  1. Ejecutar LAUNCHER_INTELIGENTE.py
  2. Responder 5 preguntas en wizard interactivo
  3. Aceptar contrato digital
  4. ¡LISTO! Todo sincronizado automáticamente
  → TOTAL: 10 minutos, proceso guiado, imposible de equivocarse
```

---

## 🚀 NUEVO FLUJO EN 4 PASOS

### PASO 1: Ejecutar Launcher (30 segundos)

```powershell
python LAUNCHER_INTELIGENTE.py
```

El sistema detectará automáticamente:
- ✅ Si ya existe un usuario registrado
- ✅ Si está activo
- ✅ Si el perfil es válido

### PASO 2: Registro Único (5 minutos)

El wizard interactivo te guiará:

```
🔐 REGISTRO ÚNICO - PASO A PASO

PASO 1: INFORMACIÓN DE CONTACTO
  → Nombre, Apellido, Email, Teléfono
  → País, Zona Horaria

PASO 2: INFORMACIÓN DEL NEGOCIO
  → Nombre negocio
  → Tipo (Dropshipping, Print-on-Demand, SaaS, eCommerce)
  → Sitio web (opcional)
  → Presupuesto mensual
  → Etapa (Startup, Growing, Scaling)

PASO 3: CREDENCIALES DE APIS
  ✓ Shopify (obligatorio)
  ✓ Anthropic (obligatorio)
  ✓ Meta (opcional)
  ✓ TikTok (opcional)
  ✓ Discord (opcional)
  ✓ Google Sheets (opcional)
```

**El sistema automáticamente:**
- 🔐 Encripta todas las credenciales
- 📝 Crea .env.dropship
- ✅ Valida cada credencial
- 🔗 Sincroniza con todas las plataformas
- 📋 Genera contrato digital

### PASO 3: Aceptar Contrato Digital (2 minutos)

El wizard mostrará:
```
📋 CONTRATO DIGITAL

✓ Servicios proporcionados
✓ Responsabilidades del usuario
✓ Limitación de responsabilidad
✓ Permisos otorgados
✓ Privacidad y seguridad
✓ Términos de uso

Escribe "ACEPTO" para proceder
```

### PASO 4: Confirmación Automática

El sistema confirma:
```
✅ PERMISOS APLICADOS
   • Shopify Read/Write
   • Meta Read/Write
   • TikTok Read/Write
   • Discord Write
   • Google Sheets Read/Write
   • Auto-Scaling
   • Auto-Healing

✅ CREDENCIALES SINCRONIZADAS
   • .env.dropship generado
   • Plataformas configuradas
   • Tokens validados

✅ CONTRATO ACEPTADO
   • Fecha y hora registrada
   • Firma digital
   • Permisos documentados
```

---

## 📊 QUÉ SUCEDE AUTOMÁTICAMENTE

### 1. Perfil Unificado Creado

```json
{
  "user_id": "user_abc123def456",
  "contact": {
    "first_name": "Juan",
    "last_name": "Pérez",
    "email": "juan@ejemplo.com",
    "phone": "+34612345678",
    "country": "Spain",
    "timezone": "Europe/Madrid"
  },
  "business": {
    "business_name": "Mi Dropshipping Store",
    "business_type": "dropshipping",
    "monthly_budget": 2000,
    "business_stage": "growing"
  },
  "permissions": [
    "shopify:read", "shopify:write",
    "meta:read", "meta:write",
    "tiktok:read", "tiktok:write",
    "discord:write",
    "sheets:read", "sheets:write",
    "auto:scaling", "auto:healing"
  ],
  "status": "ACTIVE",
  "contract_accepted": true
}
```

### 2. Credenciales Encriptadas

```
📁 .onboarding/
├── profiles/
│   └── user_abc123def456_profile.json
├── contracts/
│   └── user_abc123def456_contract.json
└── permissions/
    └── user_abc123def456_token.json
```

✅ Credenciales:
- Nunca en texto plano
- Encriptadas con SHA-256
- Solo accesibles con token de acceso
- Sincronizadas en memoria durante ejecución

### 3. .env.dropship Generado Automáticamente

```ini
# SHOPIFY - Auto-sincronizado
SHOPIFY_STORE_URL=mitienda.myshopify.com
SHOPIFY_ACCESS_TOKEN=shpat_xxxxxxxxxxxxx

# ANTHROPIC - Auto-sincronizado  
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxx

# META - Auto-sincronizado
META_BUSINESS_ACCOUNT_ID=123456789
META_ACCESS_TOKEN=EAAD...

# TIKTOK - Auto-sincronizado
TIKTOK_ACCESS_TOKEN=xxxxxxxxxxxxx

# DISCORD - Auto-sincronizado
DISCORD_WEBHOOK_URL=https://discord.com/...

# SISTEMA
USER_ID=user_abc123def456
MONTHLY_BUDGET=2000
TIMEZONE=Europe/Madrid
STATUS=ACTIVE
```

---

## ✨ VENTAJAS DEL NUEVO SISTEMA

### Para el Usuario:

| Aspecto | Antes | Ahora |
|--------|-------|-------|
| **Tiempo Setup** | 30+ min | 10 min |
| **Pasos** | 10+ | 4 |
| **Errores Posibles** | Muchos | Casi imposible |
| **Sincronización** | Manual | Automática |
| **Documentación** | Necesaria | Integrada |
| **Contrato** | PDF externo | Integrado |
| **Soporte** | Manual | Automático |

### Para el Negocio:

- ✅ Registro legal (contrato integrado)
- ✅ Datos centralizados y organizados
- ✅ Auditoría completa de permisos
- ✅ Cumplimiento automático
- ✅ Escalabilidad para múltiples usuarios

---

## 🔐 SEGURIDAD

### ¿Dónde se guardan las credenciales?

```
Ubicación: .onboarding/profiles/
Formato: JSON encriptado
Acceso: Solo propietario
Validez: 90 días (regenerable)
```

### ¿Qué puedo cambiar?

```
✅ Puedo cambiar cualquier valor
❌ No se sincroniza automáticamente (por seguridad)
→ Ejecutar REGISTRO_UNICO_WIZARD.py nuevamente
```

### ¿Quién accede a mis credenciales?

```
✅ Solo el archivo local de tu máquina
❌ No se envían a servidores externos
❌ No se guardan en la nube
❌ No tienen acceso terceros
```

---

## 💰 PRESUPUESTO MANEJADO AUTOMÁTICAMENTE

El sistema respeta:
- ✅ Presupuesto mensual total
- ✅ Límite diario (automático)
- ✅ Presupuesto por plataforma
- ✅ Alertas cuando se acerca al límite
- ✅ Pausa automática si se alcanza

Ejemplo:
```
Presupuesto mensual: $2000
Presupuesto diario: $66.67 (~$2000/30)

Meta: 50% del presupuesto diario = $33.33
TikTok: 50% del presupuesto diario = $33.33

Si una plataforma gasta más:
→ El sistema automáticamente rebalance
→ O pausa esa plataforma
→ Notificación vía Discord
```

---

## 📋 CHECKLIST POST-SETUP

Después de registro unificado:

- [x] Perfil creado
- [x] Credenciales sincronizadas
- [x] Contrato aceptado
- [x] Permisos aplicados
- [x] .env.dropship generado
- [x] Plataformas validadas
- [x] Token de acceso creado
- [x] Histórico registrado

**Estado:** 🟢 LISTO PARA EJECUTAR

---

## 🚀 PRÓXIMO PASO

Después del setup:

```powershell
python RUN_REAL_EXECUTOR.py
```

El ejecutor real:
- ✅ Detecta tu perfil automáticamente
- ✅ Carga credenciales de forma segura
- ✅ Valida todos los permisos
- ✅ Inicia los 12 agentes IA
- ✅ Empieza ciclos autónomos

**No necesita más configuración manual después de esto**

---

## 📞 SOPORTE

### Error: "Usuario no encontrado"
→ Ejecutar nuevamente: `python LAUNCHER_INTELIGENTE.py`

### Error: "Credenciales inválidas"  
→ Editar perfil con wizard: `python REGISTRO_UNICO_WIZARD.py`

### Error: "Contrato no aceptado"
→ Ejecutar wizard: `python REGISTRO_UNICO_WIZARD.py`

### Quiero cambiar presupuesto
→ Editar .env.dropship:
```ini
MONTHLY_BUDGET=3000  # Cambiar a nuevo valor
```
→ O ejecutar wizard nuevamente

---

## 🎓 FLUJO COMPLETO

```
USUARIO NUEVO:
  1. python LAUNCHER_INTELIGENTE.py
  2. Responder 5 secciones del wizard
  3. Aceptar contrato
  4. Sistema valida y genera .env
  5. python RUN_REAL_EXECUTOR.py
  → SISTEMA FUNCIONANDO ✅

USUARIO EXISTENTE:
  1. python LAUNCHER_INTELIGENTE.py
  2. Selecciona su perfil
  3. Sistema carga credenciales
  4. python RUN_REAL_EXECUTOR.py
  → SISTEMA FUNCIONANDO ✅

CAMBIAR CONFIGURACIÓN:
  1. python REGISTRO_UNICO_WIZARD.py
  2. Editar datos (o dejar igual)
  3. Aceptar contrato nuevamente
  → PERFIL ACTUALIZADO ✅
```

---

## 🎉 ¡LISTO!

El nuevo sistema de registro único:
- ✅ Reduce tiempo de setup de 30 min a 10 min
- ✅ Elimina errores de configuración
- ✅ Sincroniza automáticamente con todas las plataformas
- ✅ Genera contrato digital
- ✅ Maneja permisos automáticamente
- ✅ Completamente gratuito para setup

**Comienza con:**
```powershell
python LAUNCHER_INTELIGENTE.py
```

¡Que funcione bien! 🚀
