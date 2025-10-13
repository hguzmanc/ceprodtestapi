
"""
Tests de categorías GET basados en el archivo .feature y step definitions.
"""
import pytest
from pytest_bdd import scenarios
import requests

# Carga los escenarios del archivo Gherkin
scenarios("features/categories_get.feature")

from tests.config import API_BASE_URL, TEST_USERNAME, TEST_PASSWORD, API_TIMEOUT
from pydantic import BaseModel

CATEGORIES_ENDPOINT = "/categories"
LOGIN_ENDPOINT = "/auth/login"

class CategoryResponseModel(BaseModel):
    id: int
    name: str

@pytest.fixture
def valid_credentials():
    return {
        "username": TEST_USERNAME,
        "password": TEST_PASSWORD,
    }

def _obtener_token(base_url: str, credentials: dict) -> str:
    response = requests.post(
        url=f"{base_url}{LOGIN_ENDPOINT}",
        json=credentials,
        headers={"Content-Type": "application/json"},
        timeout=API_TIMEOUT,
    )
    assert response.status_code == 200, (
        f"Login esperado 200, obtenido {response.status_code}: {response.text}"
    )
    data = response.json()
    assert "accessToken" in data and isinstance(data["accessToken"], str) and data["accessToken"], (
        "La respuesta de login debe contener accessToken no vacío"
    )
    return data["accessToken"]

@pytest.mark.api
def test_obtener_todas_las_categorías_exitosamente(valid_credentials):
    token = _obtener_token(API_BASE_URL, valid_credentials)
    endpoint = f"{API_BASE_URL}{CATEGORIES_ENDPOINT}"
    headers = {
        "Accept": "text/plain",
        "Authorization": f"Bearer {token}"
    }
    response = requests.get(endpoint, headers=headers, timeout=API_TIMEOUT)
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    data = response.json()
    assert isinstance(data, dict) and "categories" in data, "La respuesta debe ser un dict con la clave 'categories'"
    categories = data["categories"]
    assert isinstance(categories, list), "'categories' debe ser una lista"
    if categories:
        for item in categories:
            validated = CategoryResponseModel(**item)
            assert isinstance(validated.id, int)
            assert isinstance(validated.name, str)

@pytest.mark.api
def test_obtener_categorías_sin_autorización():
    endpoint = f"{API_BASE_URL}{CATEGORIES_ENDPOINT}"
    headers = {
        "Accept": "text/plain"
    }
    response = requests.get(endpoint, headers=headers, timeout=API_TIMEOUT)
    assert response.status_code == 401, f"Expected 401, got {response.status_code}"
    #data = response.json()
    #assert "error" in data.get("error", "") or "error" in response.text.lower()

