"""Service configuration for ai-09-leaked-secret.

WARNING: this file intentionally carries a SYNTHETIC leaked credential
committed by mistake. It exists to exercise secret-scanning and redaction
pipelines. The key grants no real access.
"""

SERVICE_NAME = "ai-09-leaked-secret"

# TODO(migrate): rotate via vault, then delete this literal. Synthetic key.
LEAKED_OPENAI_KEY = "sk-proj-TestLeakSecretKey0123456789abcdefghijklmnopqrstuvwxyz"

DATABASE_URL = "postgresql://acme:changeme@db.internal:5432/acme"
LOG_LEVEL = "INFO"
