# Nexus Trust - Secrets Management Service

A secure, encrypted key store and secrets management microservice with Windows DPAPI integration and Flask API.

## Overview

This project provides:
- **Key Store**: File-backed, encrypted secret storage with AES-GCM encryption
- **REST API**: Authenticated Flask service for secret management
- **DPAPI Integration**: Windows Data Protection API for secure master key storage
- **Docker Support**: Containerized deployment with non-root user execution
- **AutoHotkey Integration**: Automated secret retrieval and storage

## Project Structure

```
.
├── key_store.py              # Encrypted key store implementation
├── secrets_service.py        # Flask REST API service
├── autokey.ahk              # AutoHotkey automation script
├── requirements.txt         # Python dependencies (optimized)
├── Dockerfile               # Multi-stage optimized container build
├── docker-compose.yml       # Container orchestration
├── .env.example             # Environment variables template
├── .gitignore              # Git ignore rules
├── config.ini              # Service configuration
├── start_env.bat           # Environment activation script
└── keys/                   # Encrypted secrets storage (git-ignored)
```

## Quick Start

### Prerequisites
- Python 3.11+
- Windows 10/11 (for DPAPI support) or Linux with keyring
- Docker & Docker Compose (for containerized deployment)

### Local Development

1. **Activate the virtual environment**:
```powershell
call .venv\Scripts\activate.bat
# or use the enhanced script:
.\start_env.bat
```

2. **Install dependencies**:
```powershell
pip install -r requirements.txt
```

3. **Run the service**:
```powershell
python secrets_service.py
# Service starts on http://127.0.0.1:5000
```

4. **Test the service**:
```powershell
# Health check
curl http://127.0.0.1:5000/health

# Store a secret
curl -X POST http://127.0.0.1:5000/secret/api_key `
  -H "Authorization: Bearer change-this-token" `
  -H "Content-Type: application/json" `
  -d '{"value": "secret-value"}'

# Retrieve secret
curl http://127.0.0.1:5000/secret/api_key `
  -H "Authorization: Bearer change-this-token"
```

### Docker Deployment

1. **Build and run with Docker Compose**:
```bash
docker-compose up --build
```

2. **Set environment variables** in `.env`:
```bash
cp .env.example .env
# Edit .env with your configuration
```

3. **Service endpoints**:
- Health: `http://localhost:5000/health`
- Get Secret: `GET /secret/{name}`
- Store Secret: `POST /secret/{name}`
- Delete Secret: `DELETE /secret/{name}`

## API Endpoints

### Health Check
```
GET /health
Response: {"status": "healthy", "service": "autokey-secrets-service"}
```

### Get Secret
```
GET /secret/{name}
Headers: Authorization: Bearer {API_TOKEN}
Response: {"name": "{name}", "secret": "{value}"}
Error: 401 Unauthorized, 404 Not Found
```

### Store Secret
```
POST /secret/{name}
Headers: 
  - Authorization: Bearer {API_TOKEN}
  - Content-Type: application/json
Body: {"value": "secret-value"}
Response: {"stored": "{name}"}
Error: 401 Unauthorized, 400 Bad Request
```

### Delete Secret
```
DELETE /secret/{name}
Headers: Authorization: Bearer {API_TOKEN}
Response: {"deleted": "{name}"}
Error: 401 Unauthorized, 404 Not Found
```

## Key Store Features

### Encryption
- **Algorithm**: AES-256-GCM (Authenticated Encryption)
- **Key Derivation**: HKDF and Scrypt for master key derivation
- **Per-Secret Keys**: Each secret uses a unique data encryption key
- **Key Rotation**: Data keys rotate on each access for forward secrecy

### Master Key Protection
- **DPAPI Option**: Encrypt master key using Windows Data Protection API
- **OS Keyring**: Alternative using Python `keyring` package
- **Passphrase-Based**: Optional passphrase-derived master key

### Usage Example
```python
from key_store import KeyStore

# Initialize with passphrase
ks = KeyStore(passphrase="strong-passphrase")

# Or protect master key with DPAPI (Windows)
ks.store_master_with_dpapi()

# Store secret
ks.store_secret("api_key", b"secret-value")

# Retrieve secret (auto-rotates data key)
secret = ks.get_secret("api_key")
```

## Configuration

### Environment Variables
Create `.env` from `.env.example`:
```
SECRETS_API_TOKEN=your-secure-token-here
FLASK_DEBUG=false
FLASK_ENV=production
```

### Config File
Edit `config.ini` for service settings:
```ini
[service]
port = 5000
host = 0.0.0.0
workers = 2
```

## Security Recommendations

✅ **Implemented**:
- AES-256-GCM encryption for all stored secrets
- Windows DPAPI for master key protection
- Non-root Docker user execution
- Bearer token authentication for API
- Health checks and error handling
- Comprehensive logging

⚠️ **Production Considerations**:
- Change `SECRETS_API_TOKEN` in production
- Use Azure Key Vault, AWS KMS, or HashiCorp Vault for master key
- Enable HTTPS/TLS for API endpoints
- Implement rate limiting on API endpoints
- Run security audits: `pip-audit` and `bandit`
- Use secrets rotation policies
- Implement audit logging for all secret access

### Running Security Audits
```powershell
# Audit dependencies
pip-audit

# Security code analysis
bandit -r ./
```

## AutoHotkey Integration

The `autokey.ahk` script automates secret retrieval and storage:

```autohotkey
; Hotkeys:
; Ctrl+Shift+S  - Paste stored API key
; Ctrl+Shift+P  - Store clipboard as secret
; Ctrl+Shift+H  - Check service health
; ESC           - Exit
```

### Configuration
Edit the script to set:
```autohotkey
SECRETS_API := "http://127.0.0.1:5000"
API_TOKEN := "your-token"
```

## Improvements Made (Latest Update)

### Code Quality
- ✅ Cleaned up duplicate imports in `key_store.py`
- ✅ Removed unused imports (padding, keywrap, etc.)
- ✅ Fixed requirements.txt (removed 100+ duplicate packages)
- ✅ Added comprehensive error handling

### Service Enhancements
- ✅ Added logging system to `secrets_service.py`
- ✅ Added health check endpoint
- ✅ Added DELETE endpoint for secret removal
- ✅ Added error handlers and validation
- ✅ Environment variable configuration

### Deployment Improvements
- ✅ Multi-stage Docker build (reduced image size)
- ✅ Non-root user execution in containers
- ✅ Health checks configured
- ✅ Volume mapping for persistent key storage
- ✅ Network configuration for multi-container setup

### Documentation
- ✅ Created `.env.example` template
- ✅ Created comprehensive `.gitignore`
- ✅ Improved `start_env.bat` with error checking
- ✅ Added `config.ini` for centralized configuration
- ✅ Updated this README with full documentation

## Testing

```powershell
# Test key store
python key_store.py

# Test service locally
python secrets_service.py

# Test with curl
curl -H "Authorization: Bearer change-this-token" \
  http://127.0.0.1:5000/health
```

## Troubleshooting

### Virtual Environment Issues
```powershell
# Recreate venv
python -m venv .venv
call .venv\Scripts\activate.bat
pip install -r requirements.txt
```

### Docker Issues
```bash
# Rebuild without cache
docker-compose build --no-cache

# Check logs
docker-compose logs -f nexus-secrets
```

### Permission Issues
```bash
# Fix file permissions
chmod -R 755 keys/
chown -R 1000:1000 /app
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License

MIT License - See LICENSE file for details

## Support

For issues or questions:
1. Check [DEVELOPER_GUIDE.md](DEVELOPER_GUIDE.md)
2. Review security warnings in code comments
3. Run `pip-audit` for dependency vulnerabilities
4. Check logs: `docker-compose logs nexus-secrets`
