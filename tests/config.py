"""
Configuración centralizada para pruebas.
"""
import os


# URL base de la API, con fallback al entorno si no está definida la variable
API_BASE_URL = os.getenv(
    "API_BASE_URL",
    "https://solirisws-develop.farmacorp.com/ceprod-backend/api/v1",
).rstrip("/")

# Timeout por defecto para requests
API_TIMEOUT = int(os.getenv("API_TIMEOUT", "30"))

# Credenciales por defecto para pruebas
TEST_USERNAME = os.getenv("TEST_USERNAME", "ceprod")
TEST_PASSWORD = os.getenv("TEST_PASSWORD", "CeprodAdmin2025")

# Token opcional para pruebas directas (si se requiere)
TEST_BEARER_TOKEN = os.getenv("TEST_BEARER_TOKEN", "")

