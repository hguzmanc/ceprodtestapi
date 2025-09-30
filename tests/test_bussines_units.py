"""
Pruebas para el endpoint de unidades de negocio usando el token de Auth.
"""
import pytest
import requests
from .config import API_BASE_URL, API_TIMEOUT, TEST_USERNAME, TEST_PASSWORD
from .models import BusinessUnitsResponse, validate_api_response, ValidationResult


BASE_URL = API_BASE_URL
LOGIN_ENDPOINT = "/api/v1/auth/login"
BUSSINES_UNITS_ENDPOINT = "/api/v1/bussines-units"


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
@pytest.mark.smoke
def test_bussines_units_con_token_valido(valid_credentials):
    """
    Debe retornar 200 cuando se consulta con Bearer token válido.
    """
    token = _obtener_token(BASE_URL, valid_credentials)

    headers = {
        "Accept": "text/plain",
        "Authorization": f"Bearer {token}",
    }

    response = requests.get(
        url=f"{BASE_URL}{BUSSINES_UNITS_ENDPOINT}",
        headers=headers,
        timeout=API_TIMEOUT,
    )

    assert response.status_code == 200, (
        f"Esperado 200, obtenido {response.status_code}: {response.text}"
    )

    # Validar respuesta usando modelo Pydantic
    validation_result = validate_api_response(response, BusinessUnitsResponse, "BusinessUnitsResponse")
    
    assert validation_result.is_valid, (
        f"La respuesta no cumple con el modelo esperado:\n"
        f"Status: {response.status_code}\n"
        f"Response: {response.text[:500]}\n"
        f"Validation errors: {validation_result.errors}"
    )
    
    # Verificar que tenemos datos válidos
    business_units_data = validation_result.model_instance
    assert business_units_data is not None, "El modelo validado no debería ser None"
    
    # Validar estructura de business units si existen
    if business_units_data.bussinesUnits:
        first_unit = business_units_data.bussinesUnits[0]
        assert first_unit.id > 0, "El ID debe ser mayor que 0"
        assert first_unit.name and first_unit.name.strip(), "El nombre no puede estar vacío"


@pytest.mark.api
def test_bussines_units_sin_token():
    """
    Debe retornar 401 cuando no se envía Authorization.
    """
    headers = {
        "Accept": "text/plain",
    }

    response = requests.get(
        url=f"{BASE_URL}{BUSSINES_UNITS_ENDPOINT}",
        headers=headers,
        timeout=API_TIMEOUT,
    )

    assert response.status_code == 401, (
        f"Esperado 401, obtenido {response.status_code}: {response.text}"
    )

