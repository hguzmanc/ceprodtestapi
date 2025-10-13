from pydantic import BaseModel

"""
Tests automatizados para el endpoint de categorías usando Screenplay y Pytest.
"""

import pytest
import json
import random
import string
import requests
from tests.screenplay.actors.actor import Actor
from tests.screenplay.abilities.make_api_requests import MakeApiRequests
from tests.screenplay.tasks.api_tasks import MakePostRequest
from tests.screenplay.questions.api_questions import ResponseStatus, ResponseJson, ResponseText
from tests.config import API_BASE_URL, TEST_USERNAME, TEST_PASSWORD, API_TIMEOUT
from .models import validate_api_response, validate_json_data
from .models.base_models import BaseAPIResponse

"""
Tests automatizados para el endpoint de categorías usando Screenplay y Pytest.
"""
BASE_URL = API_BASE_URL
CATEGORIES = "/categories"
LOGIN_ENDPOINT = "/auth/login"

# Modelo Pydantic para la respuesta de categoría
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

def random_category_name(prefix="prueba_"):
    suffix = ''.join(random.choices(string.ascii_letters + string.digits, k=6))
    return f"{prefix}{suffix}"

@pytest.fixture(scope="module")
def category_body():
    with open("tests/data/test_data/category_data.json", encoding="utf-8") as f:
        return json.load(f)

@pytest.mark.api
@pytest.mark.smoke
def test_create_category_success(category_body, valid_credentials):
    token = _obtener_token(API_BASE_URL, valid_credentials)
    endpoint = f"{API_BASE_URL}{CATEGORIES}"
    body = dict(category_body)
    body["name"] = random_category_name()
    headers = {
        "Content-Type": "application/json",
        "Accept": "text/plain",
        "Authorization": f"Bearer {token}",
    }
    response = requests.post(
        url=endpoint, 
        json=body, 
        headers=headers, 
        timeout=API_TIMEOUT
        )
    assert response.status_code == 201, f"Expected 201, got {response.status_code}"
    # Validar respuesta con modelo específico de categoría
    try:
        category_data = response.json()
        validated = CategoryResponseModel(**category_data)
        assert validated.name == body["name"]
        assert isinstance(validated.id, int) and validated.id > 0
    except Exception as e:
        print(f"Error validando respuesta con CategoryResponseModel: {e}\nRespuesta cruda: {response.text}")
        assert False, f"La respuesta no cumple con el modelo esperado"

def test_create_category_unauthorized(category_body):
    endpoint = f"{API_BASE_URL}{CATEGORIES}"
    headers = {
        "Content-Type": "application/json",
        "Accept": "text/plain"
    }
    response = requests.post(
        url=endpoint,
        json=category_body,
        headers=headers,
        timeout=API_TIMEOUT
    )
    assert response.status_code == 401, f"Expected 401, got {response.status_code}"

def test_create_category_invalid_data(category_body, valid_credentials):
    token = _obtener_token(API_BASE_URL, valid_credentials)
    endpoint = f"{API_BASE_URL}{CATEGORIES}"
    invalid_body = dict(category_body)
    invalid_body["name"] = ""
    headers = {
        "Content-Type": "application/json",
        "Accept": "text/plain",
        "Authorization": f"Bearer {token}"
    }
    response = requests.post(
        url=endpoint,
        json=invalid_body,
        headers=headers,
        timeout=API_TIMEOUT
    )
    assert response.status_code == 400, f"Expected 400, got {response.status_code}"
    try:
        data = response.json()
        assert "error" in data.get("error", "") or "error" in response.text.lower()
    except Exception as e:
        print(f"Error decodificando JSON: {e}\nRespuesta cruda: {response.text}")
        assert False, f"No se pudo obtener el texto de la respuesta"
