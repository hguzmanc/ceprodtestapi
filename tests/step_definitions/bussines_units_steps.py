"""
Step definitions para el endpoint de Business Units (GET).
"""
from pytest_bdd import when, then, parsers
from tests.screenplay.actors.actor import Actor
from tests.screenplay.tasks.api_tasks import MakeGetRequest
from tests.screenplay.questions.api_questions import (
    ResponseJson,
)
from tests.models import BusinessUnitsResponse, validate_api_response


@when(parsers.parse('envío una petición GET a "{endpoint}" con el token de acceso'))
def send_get_with_bearer_from_last_login(endpoint: str, api_actor: Actor):
    """Usa el accessToken de la última respuesta para autenticar la petición GET."""
    login_response = api_actor.recall("last_response")
    response_json = api_actor.asks_for(ResponseJson(login_response))
    token = response_json.get("accessToken", "")
    headers = {
        "Accept": "text/plain",
        "Authorization": f"Bearer {token}",
    }
    response = api_actor.attempts_to(MakeGetRequest(endpoint, headers=headers))
    api_actor.remember("last_response", response)


@when(parsers.parse('envío una petición GET a "{endpoint}" sin autenticación'))
def send_get_without_auth(endpoint: str, api_actor: Actor):
    """Realiza GET sin header Authorization."""
    headers = {
        "Accept": "text/plain",
    }
    response = api_actor.attempts_to(MakeGetRequest(endpoint, headers=headers))
    api_actor.remember("last_response", response)


@then("la respuesta debe ser una lista JSON de unidades de negocio")
def response_should_be_json_list_of_business_units(api_actor: Actor):
    """Valida que la respuesta cumpla con el modelo BusinessUnitsResponse."""
    response = api_actor.recall("last_response")
    
    # Validar usando modelo Pydantic
    validation_result = validate_api_response(response, BusinessUnitsResponse, "BusinessUnitsResponse")
    
    assert validation_result.is_valid, (
        f"La respuesta no cumple con el modelo BusinessUnitsResponse:\n"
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


