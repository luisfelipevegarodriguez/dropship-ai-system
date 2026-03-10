# Script de Optimización Avanzada del Sistema - Nexus Trust
# Uso: .\optimizar_sistema.ps1

param(
    [switch]$Full = $false,
    [switch]$CleanVenv = $false,
    [switch]$Report = $false
)

# Colores para output
$Green = "Green"
$Red = "Red"
$Yellow = "Yellow"
$Cyan = "Cyan"

function Write-Title {
    param([string]$Text)
    Write-Host "`n" -ForegroundColor Black
    Write-Host "=" * 50 -ForegroundColor $Cyan
    Write-Host "  $Text" -ForegroundColor $Cyan
    Write-Host "=" * 50 -ForegroundColor $Cyan
    Write-Host ""
}

function Write-Success {
    param([string]$Text)
    Write-Host "✓ $Text" -ForegroundColor $Green
}

function Write-Warning {
    param([string]$Text)
    Write-Host "⚠ $Text" -ForegroundColor $Yellow
}

function Write-Error {
    param([string]$Text)
    Write-Host "✗ $Text" -ForegroundColor $Red
}

function Get-DiskUsage {
    param([string]$Path)
    $size = (Get-ChildItem -Path $Path -Recurse -Force | Measure-Object -Property Length -Sum).Sum
    return [Math]::Round($size / 1MB, 2)
}

Write-Title "OPTIMIZADOR DEL SISTEMA - NEXUS TRUST"

$totalFreed = 0
$startTime = Get-Date

# 1. Limpiar __pycache__
Write-Host "[1/7] Limpiando caché de Python (__pycache__)..." -ForegroundColor $Cyan
$pycacheDirs = Get-ChildItem -Path . -Filter __pycache__ -Recurse -Directory
if ($pycacheDirs) {
    $sizeBefore = Get-DiskUsage "."
    $pycacheDirs | Remove-Item -Recurse -Force -ErrorAction SilentlyContinue
    $sizeAfter = Get-DiskUsage "."
    $freed = $sizeBefore - $sizeAfter
    Write-Success "Removidos $($pycacheDirs.Count) directorios __pycache__ (~$freed MB)"
    $totalFreed += $freed
} else {
    Write-Warning "No se encontraron directorios __pycache__"
}

# 2. Limpiar archivos .pyc y .pyo
Write-Host "`n[2/7] Buscando archivos compilados (.pyc, .pyo)..." -ForegroundColor $Cyan
$compiledFiles = Get-ChildItem -Path . -Filter "*.pyc" -Recurse
$compiledFiles += Get-ChildItem -Path . -Filter "*.pyo" -Recurse
if ($compiledFiles) {
    $count = $compiledFiles.Count
    $compiledFiles | Remove-Item -Force -ErrorAction SilentlyContinue
    Write-Success "Removidos $count archivos compilados"
} else {
    Write-Warning "No se encontraron archivos .pyc/.pyo"
}

# 3. Limpiar directorios de build
Write-Host "`n[3/7] Limpiando directorios de compilación..." -ForegroundColor $Cyan
$buildDirs = @("build", "dist", ".pytest_cache", ".tox", ".coverage", "htmlcov", "*.egg-info")
foreach ($dir in $buildDirs) {
    $items = Get-ChildItem -Path . -Filter $dir -Recurse -Directory -ErrorAction SilentlyContinue
    if ($items) {
        $items | Remove-Item -Recurse -Force -ErrorAction SilentlyContinue
        Write-Success "Removido directorio: $dir"
    }
}

# 4. Limpiar pip cache
Write-Host "`n[4/7] Limpiando caché de pip..." -ForegroundColor $Cyan
try {
    pip cache purge 2>&1 | Out-Null
    Write-Success "Caché de pip limpiado"
} catch {
    Write-Warning "No se pudo limpiar caché de pip"
}

# 5. Limpiar archivos temporales
Write-Host "`n[5/7] Limpiando archivos temporales..." -ForegroundColor $Cyan
$tempFiles = Get-ChildItem -Path . -Filter "*.tmp" -Recurse -ErrorAction SilentlyContinue
if ($tempFiles) {
    $tempFiles | Remove-Item -Force -ErrorAction SilentlyContinue
    Write-Success "Removidos $($tempFiles.Count) archivos temporales"
}

# 6. Optimizar venv
Write-Host "`n[6/7] Optimizando entorno virtual..." -ForegroundColor $Cyan
if (Test-Path ".venv") {
    if ($CleanVenv) {
        Write-Warning "Recreando entorno virtual limpio..."
        Remove-Item ".venv" -Recurse -Force -ErrorAction SilentlyContinue
        python -m venv .venv
        Write-Success "Entorno virtual recreado"
    } else {
        # Remover caché en paquetes instalados
        $sitePackages = Get-ChildItem -Path ".venv" -Filter __pycache__ -Recurse -Directory
        if ($sitePackages) {
            $sitePackages | Remove-Item -Recurse -Force -ErrorAction SilentlyContinue
            Write-Success "Caché de site-packages limpiado"
        }
    }
} else {
    Write-Warning "No se encontró entorno virtual (.venv)"
}

# 7. Mostrar reporte
Write-Host "`n[7/7] Generando reporte de optimización..." -ForegroundColor $Cyan
$endTime = Get-Date
$duration = ($endTime - $startTime).TotalSeconds

# Estadísticas
$pyFiles = (Get-ChildItem -Path . -Filter "*.py" -Recurse).Count
$keplesFiles = (Get-ChildItem -Path . -Filter "*.json" -Recurse -Path "keys" | Where-Object { $_.Directory.Name -eq "keys" }).Count
$totalDirSize = Get-DiskUsage "."

Write-Title "RESUMEN DE OPTIMIZACIÓN"

Write-Host "Espacio liberado:         ~$totalFreed MB" -ForegroundColor $Green
Write-Host "Tiempo de ejecución:      $([Math]::Round($duration, 2)) segundos" -ForegroundColor $Green
Write-Host "Archivos Python:          $pyFiles" -ForegroundColor $Cyan
Write-Host "Secretos almacenados:     $keplesFiles" -ForegroundColor $Cyan
Write-Host "Tamaño del proyecto:      $totalDirSize MB" -ForegroundColor $Cyan

# Recomendaciones
Write-Title "RECOMENDACIONES ADICIONALES"

Write-Host "1. Limpiar temp del sistema Windows:"
Write-Host "   Remove-Item -Path `$env:TEMP\* -Recurse -Force" -ForegroundColor $Yellow

Write-Host "`n2. Ejecutar limpieza de disco:"
Write-Host "   cleanmgr" -ForegroundColor $Yellow

Write-Host "`n3. Reducir tamaño de venv recreándolo:"
Write-Host "   .\optimizar_sistema.ps1 -CleanVenv" -ForegroundColor $Yellow

Write-Host "`n4. Instalar solo dependencias requeridas:"
Write-Host "   pip install -r requirements.txt" -ForegroundColor $Yellow

Write-Host "`n5. Desinstalar paquetes innecesarios:"
Write-Host "   pip list" -ForegroundColor $Yellow
Write-Host "   pip uninstall <package-name>" -ForegroundColor $Yellow

# Finalizar
Write-Success "Optimización completada exitosamente"
Write-Host ""
Write-Host "✓ Espacio liberado: aproximadamente $totalFreed MB" -ForegroundColor $Green
Write-Host "✓ El sistema está más ligero y optimizado para deployments" -ForegroundColor $Green
Write-Host ""
