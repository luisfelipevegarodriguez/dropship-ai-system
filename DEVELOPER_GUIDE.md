# Developer Guide — Nexus Trust Miniapp

Setup (Windows):

```powershell
cd C:\Users\anton\Documents\AutoHotkey
call .venv\Scripts\activate.bat
pip install -r requirements.txt
```

Run locally:

```powershell
docker-compose up --build
# or
python secrets_service.py
```

Secrets management:
- Use `KeyStore` for persistent secrets; protect master key with `KeyStore().store_master_with_dpapi()` or OS keyring.
- Add CI secrets in GitHub Repo Settings → Secrets.

CI/CD:
- Workflow `ci-cd-deploy.yml` runs audits, builds an image and deploys to Azure Container Apps.
- Required GitHub secrets:
  - `AZURE_CREDENTIALS` (service principal JSON)
  - `ACR_LOGIN_SERVER`, `ACR_USERNAME`, `ACR_PASSWORD`
  - `AZURE_CONTAINERAPP_NAME`, `AZURE_RESOURCE_GROUP`

Deployment notes:
- I recommend creating an Azure Container Registry and an Azure Container App, and granting the service principal push and update permissions.
