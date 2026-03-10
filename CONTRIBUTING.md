# Contributing to nexus-trust-miniapp

- Fork or create a branch from `main`.
- Write tests for new features.
- Run `pip install -r requirements.txt` and `docker-compose up --build` locally.
- Open a pull request targeting `main`. CI will run `pip-audit` and `bandit`.
- Ensure secrets are never checked in (use `key_store` and OS keyring).
