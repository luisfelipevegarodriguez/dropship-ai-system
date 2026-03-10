# NEXUS TRUST - Guía de Configuración y Deployment en Español

## 📋 Tabla de Contenidos

1. [Inicio Rápido](#inicio-rápido)
2. [Estructura del Proyecto](#estructura-del-proyecto)
3. [Configuración de Seguridad](#configuración-de-seguridad)
4. [Deployment en Producción](#deployment-en-producción)
5. [Reparación y Optimización](#reparación-y-optimización)
6. [Solución de Problemas](#solución-de-problemas)

---

## 🚀 Inicio Rápido

### Requisitos
- Python 3.11+
- Windows 10/11 (con soporte DPAPI)
- Docker & Docker Compose (opcional, para containerización)
- PowerShell 5.1+

### Configuración Inicial

```powershell
# 1. Clonar o navegar al directorio
cd C:\Users\anton\Documents\AutoHotkey

# 2. Crear entorno virtual
python -m venv .venv

# 3. Activar entorno virtual
.\start_env.bat

# 4. Copiar plantilla de configuración
copy .env.example .env

# 5. Editar .env con valores reales
notepad .env

# 6. Instalar dependencias (versión minimalista)
pip install -r requirements.txt

# 7. Ejecutar el servicio
python secrets_service.py
```

El servicio estará disponible en: `http://127.0.0.1:5000`

---

## 📁 Estructura del Proyecto

```
AutoHotkey/
├── key_store.py                 # Gestor de claves encriptadas
├── secrets_service.py           # Servicio REST Flask
├── config_segura.py             # Gestor centralizado de configuración
├── autokey.ahk                  # Automatización en AutoHotkey
│
├── requirements.txt             # Dependencias minimalistas (producción)
├── requirements-dev.txt         # Dependencias para desarrollo
│
├── .env.example                 # Plantilla de variables (EDITAR PARA USAR)
├── .env                         # Archivo actual (NO COMPARTIR)
├── .gitignore                   # Exclusiones de Git
└── config.ini                   # Configuración del servicio

├── Dockerfile                   # Build de imagen Docker
├── docker-compose.yml           # Orquestación de contenedores
│
├── keys/                        # Almacenamiento de secretos encriptados
│   ├── metadata.json
│   ├── api_key.json
│   └── ...
│
└── logs/                        # Archivos de registro del sistema
```

---

## 🔒 Configuración de Seguridad

### 1. Gestionar Variables de Entorno (.env)

El archivo `.env` es **CRÍTICO** para la seguridad:

```bash
# Nunca comitear .env a Git
# .gitignore ya lo excluye automáticamente
```

**Variables esenciales:**

```env
# Token de autenticación API (Mínimo 32 caracteres)
SECRETS_API_TOKEN=tu-token-super-seguro-minimo-32-caracteres

# Configuración del servidor
SERVICE_HOST=0.0.0.0
SERVICE_PORT=5000

# Entorno
FLASK_ENV=production
FLASK_DEBUG=False

# Workers para producción
WORKERS=4

# Nivel de logging
LOG_LEVEL=INFO
```

### 2. Proteger Clave Maestra con DPAPI (Windows)

```python
from key_store import KeyStore

# Generar y proteger clave maestra
ks = KeyStore()
ks.store_master_with_dpapi()
print("✓ Clave maestra protegida con DPAPI")
```

### 3. Validar Configuración Antes de Deploy

```powershell
# Ejecutar validador de configuración
python config_segura.py

# Salida esperada:
# ✓ Configuración de producción validada:
#   • DEBUG: False
#   • ENV: production
#   • API_TOKEN: xxxxxxx...***
#   • HOST: 0.0.0.0
#   • PORT: 5000
```

---

## 🏭 Deployment en Producción

### Opción 1: Deployment Local (Windows)

```powershell
# 1. Activar entorno
.\start_env.bat

# 2. Usar requirements minimalista
pip install -r requirements.txt

# 3. Ejecutar con Gunicorn (servidor production)
gunicorn -w 4 -b 0.0.0.0:5000 secrets_service:app

# Resultado: Servicio escuchando en http://0.0.0.0:5000
```

### Opción 2: Deployment con Docker

```bash
# 1. Crear archivo .env
copy .env.example .env
# Editar valores

# 2. Build y ejecutar con Docker Compose
docker-compose up --build

# 3. Verificar salud del servicio
curl http://localhost:5000/health

# 4. Detener servicios
docker-compose down
```

**Dockerfile** incluye:
- ✅ Build multi-stage (imagen más pequeña)
- ✅ Usuario no-root (seguridad)
- ✅ Health checks automáticos
- ✅ Volúmenes persistentes para claves

### Opción 3: Deployment en Azure Container Apps

Ver `DEVELOPER_GUIDE.md` para CI/CD con GitHub Actions.

---

## 🔧 Reparación y Optimización

### 1. Reparar Conexión Insegura

```powershell
# Generar token seguro (32+ caracteres)
$token = -join ((65..90) + (97..122) + (48..57) | Get-Random -Count 40 | % {[char]$_})
Write-Host "Token seguro: $token"

# Actualizar en .env
# SECRETS_API_TOKEN=<pegar-token-aqui>
```

### 2. Optimizar Espacio en Disco

```powershell
# Ejecutar script de optimización
.\optimizar_sistema.bat

# O manualmente:

# Limpiar caché de Python
Get-ChildItem -Path . -Filter __pycache__ -Recurse | Remove-Item -Recurse

# Limpiar .pyc
Get-ChildItem -Path . -Filter *.pyc -Recurse | Remove-Item

# Limpiar pip cache
pip cache purge

# Limpiar directorio temporal
Remove-Item -Path $env:TEMP\* -Recurse -Force
```

### 3. Reducir Tamaño del Entorno Virtual

```powershell
# Antes de deployment, recrear venv limpio
rmdir .venv /s /q
python -m venv .venv
.\venv\Scripts\activate
pip install -r requirements.txt

# Eliminar paquetes dev no usados
pip uninstall -y pytest bandit black flake8
```

### 4. Verificar Salud del Sistema

```powershell
# Validar configuración
python config_segura.py

# Probar servicio localmente
python secrets_service.py

# En otra terminal, probar API:
curl -H "Authorization: Bearer tu-token" http://127.0.0.1:5000/health
```

---

## 📡 API REST - Referencia Rápida

### Verificación de Salud
```bash
GET /health

# Respuesta:
# {"status": "saludable", "servicio": "autokey-secrets-service"}
```

### Obtener Secreto
```bash
GET /secret/{nombre}
Headers: Authorization: Bearer {API_TOKEN}

# Ejemplo:
curl -H "Authorization: Bearer tu-token" http://localhost:5000/secret/api_key

# Respuesta:
# {"nombre": "api_key", "secreto": "valor-secreto"}
```

### Almacenar Secreto
```bash
POST /secret/{nombre}
Headers: 
  - Authorization: Bearer {API_TOKEN}
  - Content-Type: application/json
Body: {"valor": "secreto-nuevo"}

# Ejemplo:
curl -X POST http://localhost:5000/secret/api_key \
  -H "Authorization: Bearer tu-token" \
  -H "Content-Type: application/json" \
  -d '{"valor": "mi-secreto"}'
```

### Eliminar Secreto
```bash
DELETE /secret/{nombre}
Headers: Authorization: Bearer {API_TOKEN}

# Ejemplo:
curl -X DELETE http://localhost:5000/secret/api_key \
  -H "Authorization: Bearer tu-token"
```

---

## 🐛 Solución de Problemas

### Error: "Usando token API por defecto"

```powershell
# Generar token seguro
$token = [System.Web.Security.Membership]::GeneratePassword(40, 10)
Write-Host $token

# Actualizar .env
SECRETS_API_TOKEN=$token
```

### Error: "KeyStore no inicializado"

```powershell
# Verificar directorio keys/
if (-not (Test-Path "keys")) { mkdir keys }

# Reiniciar servicio
python secrets_service.py
```

### Error: "Módulo python-dotenv no encontrado"

```powershell
# Reinstalar dependencias
pip install -r requirements.txt --force-reinstall
```

### Error: "Puerto 5000 en uso"

```powershell
# Encontrar proceso usando puerto 5000
netstat -ano | findstr :5000

# Terminar proceso (PID)
taskkill /PID <PID> /F

# O usar puerto diferente
$env:SERVICE_PORT=5001
python secrets_service.py
```

### El Servicio Está Lento

```powershell
# 1. Verificar recursos
Get-Process python | Select-Object ProcessName, WorkingSet

# 2. Limpiar caché
.\optimizar_sistema.bat

# 3. Usar requirements minimalista (sin paquetes dev)
pip install -r requirements.txt

# 4. Escalar workers en docker-compose.yml
# workers: 4
docker-compose up --build
```

---

## 📊 Checklist Pre-Deployment

- [ ] ✅ Archivo `.env` creado y completado
- [ ] ✅ Token API tiene mínimo 32 caracteres
- [ ] ✅ Clave maestra protegida con DPAPI: `python key_store.py`
- [ ] ✅ Validación pasada: `python config_segura.py`
- [ ] ✅ Servicio probado localmente: `python secrets_service.py`
- [ ] ✅ API responde correctamente: `curl http://localhost:5000/health`
- [ ] ✅ Dockerfile construye sin errores: `docker build .`
- [ ] ✅ docker-compose.yml configurado correctamente
- [ ] ✅ Dependencias optimizadas: `pip list` muestra solo necesarias
- [ ] ✅ Espacio en disco verificado: `dir` muestra tamaño bajo

---

## 🎯 Próximos Pasos

1. **Automatización**: Usar `autokey.ahk` para acceso rápido a secretos
2. **Auditoría**: Ejecutar `pip-audit` regularmente
3. **Monitoreo**: Implementar logging centralizado
4. **Backup**: Respaldar directorio `keys/` regularmente
5. **Rotación**: Cambiar API_TOKEN cada 90 días

---

**Última actualización**: Marzo 2026  
**Estado**: ✅ Sistema listo para producción
