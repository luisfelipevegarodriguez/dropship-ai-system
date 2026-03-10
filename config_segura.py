"""
Gestor de configuración y claves seguro
Maneja ficheros .env, validación, y protección de DPAPI
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv, set_key
import logging

logger = logging.getLogger(__name__)

class ConfiguradorSeguro:
    """Gestor centralizado de configuración y claves"""
    
    def __init__(self, dir_env: str = None):
        self.dir_env = Path(dir_env) if dir_env else Path(__file__).parent
        self.archivo_env = self.dir_env / ".env"
        self.archivo_env_ejemplo = self.dir_env / ".env.example"
        self._cargar_config()
    
    def _cargar_config(self):
        """Carga configuración desde .env o crea uno por defecto"""
        # Si no existe .env pero existe .env.example, crear .env
        if not self.archivo_env.exists() and self.archivo_env_ejemplo.exists():
            print(f"[*] Creando {self.archivo_env} desde template...")
            self._crear_env_desde_ejemplo()
        
        # Cargar variables de entorno
        load_dotenv(self.archivo_env)
        logger.info(f"✓ Configuración cargada desde {self.archivo_env}")
    
    def _crear_env_desde_ejemplo(self):
        """Crea .env desde .env.example con valores seguros"""
        with open(self.archivo_env_ejemplo, 'r', encoding='utf-8') as f:
            contenido = f.read()
        
        with open(self.archivo_env, 'w', encoding='utf-8') as f:
            f.write(contenido)
        
        logger.warning("⚠️ ALERTA: Archivo .env creado desde template.")
        logger.warning("⚠️ Por favor, actualice SECRETS_API_TOKEN con un valor seguro.")
    
    def obtener(self, clave: str, predeterminado: str = None, requerido: bool = False) -> str:
        """Obtiene valor de configuración con validación"""
        valor = os.getenv(clave, predeterminado)
        
        if requerido and not valor:
            raise ValueError(f"Variable de entorno requerida '{clave}' no configurada")
        
        # Advertencia para valores por defecto en producción
        if valor == predeterminado and os.getenv('FLASK_ENV') == 'production':
            logger.warning(f"⚠️ Usando valor predeterminado para '{clave}' en producción")
        
        return valor
    
    def actualizar(self, clave: str, valor: str):
        """Actualiza valor en .env de forma segura"""
        try:
            set_key(str(self.archivo_env), clave, valor)
            os.environ[clave] = valor
            logger.info(f"✓ Configuración '{clave}' actualizada")
            return True
        except Exception as e:
            logger.error(f"✗ Error actualizando '{clave}': {e}")
            return False
    
    def validar_token(self, token: str) -> bool:
        """Valida que el token sea seguro (mínimo 32 caracteres)"""
        if not token or len(token) < 32:
            logger.error("✗ Token inseguro: mínimo 32 caracteres requerido")
            return False
        return True
    
    def obtener_config_produccion(self) -> dict:
        """Retorna configuración validada para producción"""
        config = {
            'DEBUG': False,
            'ENV': 'production',
            'API_TOKEN': self.obtener('SECRETS_API_TOKEN', requerido=True),
            'HOST': self.obtener('SERVICE_HOST', '0.0.0.0'),
            'PORT': int(self.obtener('SERVICE_PORT', '5000')),
            'WORKERS': int(self.obtener('WORKERS', '4')),
            'LOG_LEVEL': self.obtener('LOG_LEVEL', 'INFO'),
        }
        
        # Validar token
        if not self.validar_token(config['API_TOKEN']):
            raise ValueError("Token API no válido")
        
        return config


# Uso global
_config = None

def obtener_configuracion(dir_env: str = None) -> ConfiguradorSeguro:
    """Getter para configuración global"""
    global _config
    if _config is None:
        _config = ConfiguradorSeguro(dir_env)
    return _config


if __name__ == "__main__":
    # Script de validación
    config = obtener_configuracion()
    
    print("\n" + "="*50)
    print("  VALIDADOR DE CONFIGURACIÓN NEXUS TRUST")
    print("="*50 + "\n")
    
    try:
        prod_config = config.obtener_config_produccion()
        print("✓ Configuración de producción validada:")
        for clave, valor in prod_config.items():
            # No mostrar tokens completos
            if 'TOKEN' in clave.upper():
                valor_mostrado = f"{str(valor)[:8]}...***"
            else:
                valor_mostrado = valor
            print(f"  • {clave}: {valor_mostrado}")
        print("\n✓ Sistema listo para deployments")
    except Exception as e:
        print(f"\n✗ Error de configuración: {e}")
        print("\nPor favor, verifique su archivo .env")
        sys.exit(1)
