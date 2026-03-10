# 🚀 GUÍA COMPLETA DE DEPLOYMENT - NEXUS TRUST

## 📋 Tabla de Contenidos

1. [Pre-Deployment Checklist](#pre-deployment-checklist)
2. [Deployment Local](#deployment-local)
3. [Deployment con Docker](#deployment-con-docker)
4. [Deployment en Azure](#deployment-en-azure)
5. [Post-Deployment Validation](#post-deployment-validation)
6. [Troubleshooting](#troubleshooting)

---

## ✅ Pre-Deployment Checklist

Antes de cualquier deployment, completar todos estos pasos:

### 1. Validación de Código
```powershell
# Verificar salud del sistema
python health_check.py

# Validar configuración
python config_segura.py

# Limpiar/optimizar
.\optimizar_sistema.bat
# o
.\optimizar_sistema.ps1
```

**Esperado**: Todos los checks deben pasar ✓

### 2. Validación de Configuración
```powershell
# Verificar archivo .env existe
if (-not (Test-Path ".env")) {
    Write-Host "Creando .env desde template..."
    copy .env.example .env
    Write-Host "⚠️ EDITAR .env CON VALORES REALES"
    notepad .env
}

# Validar token
$token = (Get-Content .env | Select-String "SECRETS_API_TOKEN=").ToString().Split("=")[1]
if ($token.Length -lt 32) {
    Write-Error "Token muy corto (mínimo 32 caracteres)"
}
```

### 3. Validación de Dependencias
```powershell
# Activar venv si existe
if (Test-Path ".venv") {
    .\venv\Scripts\Activate.ps1
}

# Verificar dependencias
pip check
pip list | Select-Object -First 20
```

### 4. Verificar Espacio en Disco
```powershell
# Verificar espacio libre
Get-ChildItem -Path C:\ | Select-Object Name, @{N='Size(GB)';E={[Math]::Round($_.PSObject.Properties.Value[1]/1GB, 2)}}

# Requerido: Mínimo 500MB libre
```

---

## 🏠 Deployment Local

### Opción A: Ejecución Directa

```powershell
# 1. Activar entorno
.\start_env.bat

# 2. Ejecutar servicio
python secrets_service.py

# 3. Validar (en otra terminal)
curl -H "Authorization: Bearer tu-token" http://127.0.0.1:5000/health
```

**Ventajas**: Simple, desarrollo rápido  
**Desventajas**: No apta para producción

### Opción B: Gunicorn (Recomendado)

```powershell
# 1. Instalar gunicorn si no existe
pip install gunicorn

# 2. Ejecutar con Gunicorn (múltiples workers)
gunicorn -w 4 -b 0.0.0.0:5000 --timeout 30 secrets_service:app

# 3. Validar
curl -H "Authorization: Bearer tu-token" http://0.0.0.0:5000/health
```

**Ventajas**: Producción-ready, multiple workers, mejor rendimiento  
**Desventajas**: Requiere configuración adicional

### Opción C: Como Servicio Windows

```powershell
# 1. Instalar NSSM (Non-Sucking Service Manager)
choco install nssm

# 2. Crear servicio
nssm install Nexus_Secrets `
  C:\Python311\python.exe `
  "C:\Users\anton\Documents\AutoHotkey\secrets_service.py"

# 3. Iniciar servicio
nssm start Nexus_Secrets

# 4. Validar
nssm status Nexus_Secrets
```

---

## 🐳 Deployment con Docker

### Requisitos
- Docker instalado y ejecutándose
- Docker Compose instalado
- Archivo .env completado

### Pasos

```bash
# 1. Navegar al directorio
cd C:\Users\anton\Documents\AutoHotkey

# 2. Crear archivo .env (si no existe)
if not exist .env (
    copy .env.example .env
    # EDITAR CON VALORES REALES
)

# 3. Build de imagen
docker build -t nexus-secrets:latest .

# 4. Ejecutar con Docker Compose
docker-compose up --build

# 5. En otra terminal, validar
curl -H "Authorization: Bearer tu-token" http://localhost:5000/health

# 6. Ver logs
docker-compose logs -f nexus-secrets

# 7. Detener servicios
docker-compose down
```

### Verificación Post-Deployment

```bash
# Ver contenedores ejecutándose
docker ps

# Ver logs en tiempo real
docker logs -f <CONTAINER_ID>

# Acceder a la terminal del contenedor
docker exec -it <CONTAINER_ID> bash

# Health check
docker-compose exec nexus-secrets curl http://localhost:5000/health
```

### Optimización de Imagen Docker

```bash
# Ver tamaño de imagen
docker images | grep nexus

# Usar buildkit para build optimizado
$env:DOCKER_BUILDKIT=1
docker build --progress=plain -t nexus-secrets:latest .
```

---

## ☁️ Deployment en Azure

### Requisitos Previos

- Cuenta Azure activa
- Azure CLI instalado
- Service Principal configurado
- Azure Container Registry (ACR)

### Pasos

#### 1. Crear Azure Container Registry

```powershell
# Variables
$resourceGroup = "nexus-rg"
$acrName = "nexusregistry"
$region = "eastus"

# Crear grupo de recursos
az group create --name $resourceGroup --location $region

# Crear ACR
az acr create --resource-group $resourceGroup `
  --name $acrName --sku Basic --location $region

# Obtener credenciales
$loginServer = $(az acr show --name $acrName `
  --query loginServer --output tsv)
$username = $(az acr credential show --name $acrName `
  --query username --output tsv)
$password = $(az acr credential show --name $acrName `
  --query "passwords[0].value" --output tsv)

Write-Host "Login Server: $loginServer"
Write-Host "Username: $username"
Write-Host "Password: $password"
```

#### 2. Push de Imagen a ACR

```bash
# Build con tag de ACR
docker build -t $loginServer/nexus-secrets:latest .

# Login a ACR
az acr login --name $acrName

# Push de imagen
docker push $loginServer/nexus-secrets:latest

# Verificar imagen
az acr repository show-manifests --name $acrName --repository nexus-secrets
```

#### 3. Crear Azure Container App

```powershell
# Crear Container App
az containerapp create --name nexus-secrets-app `
  --resource-group $resourceGroup `
  --image "$loginServer/nexus-secrets:latest" `
  --environment nexus-env `
  --ingress external `
  --target-port 5000 `
  --registry-server $loginServer `
  --registry-username $username `
  --registry-password $password `
  --environment-variables `
    SECRETS_API_TOKEN=tu-token-seguro `
    FLASK_ENV=production

# Obtener URL
az containerapp show --name nexus-secrets-app `
  --resource-group $resourceGroup `
  --query properties.configuration.ingress.fqdn
```

#### 4. Configurar CI/CD con GitHub Actions

Crear `.github/workflows/deploy-azure.yml`:

```yaml
name: Deploy to Azure

on:
  push:
    branches: [main]

jobs:
  build-and-deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Build Docker Image
        run: docker build -t ${{ secrets.ACR_LOGIN_SERVER }}/nexus-secrets:latest .
      
      - name: Push to ACR
        run: |
          docker login -u ${{ secrets.ACR_USERNAME }} \
            -p ${{ secrets.ACR_PASSWORD }} \
            ${{ secrets.ACR_LOGIN_SERVER }}
          docker push ${{ secrets.ACR_LOGIN_SERVER }}/nexus-secrets:latest
      
      - name: Deploy to Container Apps
        run: |
          az containerapp update --name nexus-secrets-app \
            --resource-group ${{ secrets.AZURE_RESOURCE_GROUP }} \
            --image ${{ secrets.ACR_LOGIN_SERVER }}/nexus-secrets:latest
```

---

## ✔️ Post-Deployment Validation

### 1. Health Check

```bash
# Endpoint local
curl http://127.0.0.1:5000/health

# Endpoint Docker
curl http://localhost:5000/health

# Endpoint Azure
curl https://<APP_URL>/health
```

**Respuesta esperada:**
```json
{"status": "saludable", "servicio": "autokey-secrets-service"}
```

### 2. Test de API

```bash
# Almacenar secreto
curl -X POST http://localhost:5000/secret/test_key \
  -H "Authorization: Bearer tu-token" \
  -H "Content-Type: application/json" \
  -d '{"valor": "mi-secreto"}'

# Obtener secreto
curl -H "Authorization: Bearer tu-token" \
  http://localhost:5000/secret/test_key

# Eliminar secreto
curl -X DELETE http://localhost:5000/secret/test_key \
  -H "Authorization: Bearer tu-token"
```

### 3. Verificación de Logs

```bash
# Locales
type logs\*.log

# Docker
docker logs <CONTAINER_ID>

# Azure
az containerapp logs show --name nexus-secrets-app \
  --resource-group nexus-rg
```

---

## 🔧 Troubleshooting

### Error: "Puerto en uso"

```powershell
# Encontrar proceso
netstat -ano | findstr :5000

# Terminar proceso
taskkill /PID <PID> /F

# O usar puerto diferente
$env:SERVICE_PORT=5001
```

### Error: "Módulo no encontrado"

```powershell
# Reinstalar dependencias
pip install -r requirements.txt --force-reinstall

# Verificar instalación
python -c "import flask; print(flask.__version__)"
```

### Error: "Acceso denegado" en Docker

```bash
# Verificar permisos
docker exec nexus-secrets ls -la /app

# Dar permisos
docker exec nexus-secrets chmod -R 755 /app
```

### Servicio Muy Lento

```powershell
# Verificar recursos
Get-Process python | Select-Object ProcessName, WorkingSet

# Limpiar caché
.\optimizar_sistema.bat

# Aumentar workers
# En docker-compose.yml: workers: 8
```

### Error: "SECRETS_API_TOKEN no válido"

```powershell
# Generar token seguro
$token = [System.Guid]::NewGuid().ToString() + [System.Guid]::NewGuid().ToString().Replace("-", "")
Write-Host "Nuevo token: $token"

# Actualizar en .env
# SECRETS_API_TOKEN=$token
```

---

## 📊 Monitoreo Post-Deployment

### Métricas a Monitorear

1. **Performance**
   - Response time (target: < 100ms)
   - Requests por segundo
   - Error rate (target: < 1%)

2. **Recursos**
   - CPU usage (target: < 50%)
   - Memory usage (target: < 200MB)
   - Disk space (mantener > 500MB libre)

3. **Seguridad**
   - Accesos no autorizados (logs)
   - Intentos de ataque (rate limiting)
   - Validez de token (expiración)

### Configurar Alertas

```powershell
# Setup en Azure Monitor
az monitor metrics alert create --name "Nexus-High-CPU" `
  --resource-group nexus-rg `
  --scopes "/subscriptions/SUB_ID/resourceGroups/nexus-rg/providers/Microsoft.App/containerApps/nexus-secrets-app" `
  --condition "avg Percentage CPU > 80"
```

---

## 🎯 Checklist Final

- [ ] ✅ Health check pasa
- [ ] ✅ API responde correctamente
- [ ] ✅ Secretos se almacenan/recuperan
- [ ] ✅ Logs disponibles y monitorizados
- [ ] ✅ Backup de `keys/` directorio
- [ ] ✅ Token API renovado cada 90 días
- [ ] ✅ Monitoreo activo en producción
- [ ] ✅ Plan de disaster recovery

---

**Última actualización**: Marzo 2026  
**Estado**: ✅ Listo para Production

