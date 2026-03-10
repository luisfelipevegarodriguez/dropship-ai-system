import os
import logging
from flask import Flask, request, jsonify
from functools import wraps
from key_store import KeyStore
import keyring
from config_segura import obtener_configuracion

# Obtener configuración segura
config = obtener_configuracion()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Environment variables
API_TOKEN = config.obtener('SECRETS_API_TOKEN', 'change-this-token')
APP_NAME = 'autokey-secrets-service'
DEBUG_MODE = config.obtener('FLASK_DEBUG', 'False').lower() == 'true'

# Validate configuration
if API_TOKEN == 'change-this-token':
    logger.warning('⚠️ ALERTA: Usando token API por defecto. Cámbio SECRETS_API_TOKEN en producción!')

app = Flask(__name__)
app.config['JSON_SORT_KEYS'] = False

def require_token(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization')
        if not token or token != f'Bearer {API_TOKEN}':
            logger.warning(f'Intento de acceso no autorizado desde {request.remote_addr}')
            return jsonify({'error': 'no autorizado'}), 401
        return f(*args, **kwargs)
    return decorated

# Initialize KeyStore
try:
    ks = KeyStore()
    logger.info('✓ KeyStore inicializado correctamente')
except Exception as e:
    logger.error(f'Error inicializando KeyStore: {e}')
    ks = None

@app.route('/health', methods=['GET'])
def health_check():
    """Verificación de salud del servicio"""
    return jsonify({'status': 'saludable', 'servicio': APP_NAME}), 200

@app.route('/secret/<name>', methods=['GET'])
@require_token
def get_secret(name):
    """Obtiene un secreto almacenado por nombre"""
    if not ks:
        return jsonify({'error': 'servicio no disponible'}), 503
    try:
        # Prefiere keyring del SO para protección de clave maestra
        master = keyring.get_password(APP_NAME, 'clave_maestra')
        if master:
            logger.debug(f'Usando keyring para protección de clave maestra')
        val = ks.get_secret(name)
        logger.info(f'✓ Secreto "{name}" obtenido correctamente')
        return jsonify({'nombre': name, 'secreto': val.decode()}), 200
    except KeyError:
        logger.warning(f'Secreto "{name}" no encontrado')
        return jsonify({'error': 'no encontrado'}), 404
    except Exception as e:
        logger.error(f'Error obteniendo secreto: {e}')
        return jsonify({'error': str(e)}), 500

@app.route('/secret/<name>', methods=['POST'])
@require_token
def store_secret(name):
    """Almacena un secreto nuevo"""
    if not ks:
        return jsonify({'error': 'servicio no disponible'}), 503
    try:
        data = request.get_json() or {}
        value = data.get('valor') or data.get('value')
        if not value:
            return jsonify({'error': 'valor requerido'}), 400
        ks.store_secret(name, value.encode())
        logger.info(f'✓ Secreto "{name}" almacenado correctamente')
        return jsonify({'almacenado': name}), 201
    except Exception as e:
        logger.error(f'Error almacenando secreto: {e}')
        return jsonify({'error': str(e)}), 500

@app.route('/secret/<name>', methods=['DELETE'])
@require_token
def delete_secret(name):
    """Elimina secreto almacenado"""
    try:
        from pathlib import Path
        secret_file = Path(__file__).parent / 'keys' / f'{name}.json'
        if not secret_file.exists():
            return jsonify({'error': 'no encontrado'}), 404
        secret_file.unlink()
        logger.info(f'✓ Secreto "{name}" eliminado correctamente')
        return jsonify({'eliminado': name}), 200
    except Exception as e:
        logger.error(f'Error eliminando secreto: {e}')
        return jsonify({'error': str(e)}), 500

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'punto final no encontrado'}), 404

@app.errorhandler(500)
def internal_error(error):
    logger.error(f'Error interno del servidor: {error}')
    return jsonify({'error': 'error interno del servidor'}), 500

if __name__ == '__main__':
    logger.info(f'Iniciando {APP_NAME}...')
    logger.info(f'Servidor ejecutándose en 127.0.0.1:5000')
    app.run(host='127.0.0.1', port=5000, debug=DEBUG_MODE)
