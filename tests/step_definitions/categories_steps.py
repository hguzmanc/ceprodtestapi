
"""
Step definitions para el endpoint de Categorías (GET) usando Screenplay y validación Pydantic.
"""
from pytest_bdd import when, then, parsers
from tests.screenplay.actors.actor import Actor
from tests.screenplay.tasks.api_tasks import MakeGetRequest
from tests.models.category_models import CategoriesResponse
from tests.models.validators import validate_api_response
import pytest
import pytest_bdd
from tests.screenplay.abilities.make_api_requests import MakeApiRequests
from tests.screenplay.tasks.api_tasks import MakePostRequest
from tests.screenplay.questions.api_questions import ResponseStatus, ResponseJson, ResponseText
from tests.config import API_BASE_URL, TEST_USERNAME, TEST_PASSWORD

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


@then("la respuesta debe ser una lista JSON de categorías")
def response_should_be_json_list_of_categories(api_actor: Actor):
    """Valida que la respuesta cumpla con el modelo CategoriesResponse."""
    response = api_actor.recall("last_response")
    validation_result = validate_api_response(response, CategoriesResponse, "CategoriesResponse")
    assert validation_result.is_valid, (
        f"La respuesta no cumple con el modelo CategoriesResponse:\n"
        f"Status: {response.status_code}\n"
        f"Response: {response.text[:500]}\n"
        f"Validation errors: {validation_result.errors}"
    )
    categories_data = validation_result.model_instance
    assert categories_data is not None, "El modelo validado no debería ser None"
    assert isinstance(categories_data.categories, list), "La respuesta debe tener una lista en 'categories'"
    if categories_data.categories:
        first_cat = categories_data.categories[0]
        assert first_cat.id > 0, "El ID debe ser mayor que 0"
        assert first_cat.name and first_cat.name.strip(), "El nombre no puede estar vacío"

# --- Fixtures ---
@pytest.fixture
def api_actor():
    actor = Actor("tester")
    actor.can(MakeApiRequests(API_BASE_URL))
    return actor

# --- GIVEN Steps ---
@pytest_bdd.given("que tengo un token de autorización válido")
def get_valid_token(api_actor):
    login_endpoint = f"{API_BASE_URL}/auth/login"
    credentials = {"username": TEST_USERNAME, "password": TEST_PASSWORD}
    response = api_actor.attempts_to(MakePostRequest(login_endpoint, json_data=credentials))
    api_actor.remember("auth_response", response)
    token = api_actor.asks_for(ResponseJson(response)).get("accessToken")
    api_actor.remember("bearer_token", token)

@pytest_bdd.given("que no tengo un token de autorización válido")
def no_valid_token(api_actor):
    api_actor.remember("bearer_token", None)

@pytest_bdd.given(parsers.parse('el endpoint "{endpoint}" está disponible'))
def set_endpoint(context, endpoint):
    context.endpoint = endpoint

# --- WHEN Steps ---
@when("envío una solicitud GET con el header Authorization")
def send_get_with_auth(api_actor, context):
    token = api_actor.recall("bearer_token")
    headers = {
        "Accept": "text/plain",
        "Authorization": f"Bearer {token}" if token else ""
    }
    response = api_actor.attempts_to(
        MakePostRequest(context.endpoint, headers=headers, method="GET")
    )
    api_actor.remember("last_response", response)

@when("envío una solicitud GET al endpoint de categorías")
def send_get_without_auth(api_actor):
    endpoint = f"{API_BASE_URL}/categories"
    headers = {"Accept": "text/plain"}
    response = api_actor.attempts_to(
        MakePostRequest(endpoint, headers=headers, method="GET")
    )
    api_actor.remember("last_response", response)

# --- THEN Steps ---
@then(parsers.parse('la respuesta debe tener un código de estado {status_code:d}'))
def check_status_code(status_code: int, api_actor):
    response = api_actor.recall("last_response")
    actual_status = api_actor.asks_for(ResponseStatus(response))
    assert actual_status == status_code, f"Esperado {status_code}, recibido {actual_status}"

@then("el cuerpo de la respuesta debe contener una lista de categorías")
def check_categories_list(api_actor):
    response = api_actor.recall("last_response")
    data = api_actor.asks_for(ResponseJson(response))
    assert isinstance(data, list), "La respuesta debe ser una lista de categorías"

@then("el cuerpo de la respuesta debe indicar error de autorización")
def check_auth_error(api_actor):
    response = api_actor.recall("last_response")
    text = api_actor.asks_for(ResponseText(response)).lower()
    assert "error" in text or api_actor.asks_for(ResponseStatus(response)) == 401
@pytest_bdd.given("que no tengo un token de autorización válido")
def no_valid_token(api_actor):
    # No se guarda ningún token
    api_actor.remember("bearer_token", None)

@when("envío una solicitud GET con el header Authorization")
def send_get_with_auth(api_actor, context):
    token = api_actor.recall("bearer_token")
    headers = {
        "Accept": "text/plain",
        "Authorization": f"Bearer {token}" if token else ""
    }
    token = api_actor.recall("bearer_token")
    headers = {
        "Accept": "text/plain",

    # --- Fixtures ---
        "Authorization": f"Bearer {token}" if token else ""
    }
    response = api_actor.attempts_to(
        MakePostRequest(context.endpoint, headers=headers, method="GET")
    )

    # --- GIVEN Steps ---
    api_actor.remember("last_response", response)

@when("envío una solicitud GET al endpoint de categorías")
def send_get_without_auth(api_actor):
    endpoint = f"{API_BASE_URL}/categories"
    headers = {"Accept": "text/plain"}
    response = api_actor.attempts_to(
        MakePostRequest(endpoint, headers=headers, method="GET")
    )
    api_actor.remember("last_response", response)

@when("envío una solicitud POST con el siguiente cuerpo:")
def send_post_with_body(context, api_actor):
    body = {row['name']: row['value'] for row in context.table}
    token = api_actor.recall("bearer_token")
    headers = {

    # --- WHEN Steps ---
        "Content-Type": "application/json",
        "Accept": "text/plain",
        "Authorization": f"Bearer {token}"
    }
    response = api_actor.attempts_to(MakePostRequest(context.endpoint, json_data=body, headers=headers))
    api_actor.remember("last_response", response)

@when("envío una solicitud POST al endpoint de categorías")
def send_post_without_auth(api_actor):
    endpoint = f"{API_BASE_URL}/categories"
    body = {"name": "prueba A"}
    headers = {
        "Content-Type": "application/json",
        "Accept": "text/plain"
    }
    response = api_actor.attempts_to(MakePostRequest(endpoint, json_data=body, headers=headers))
    api_actor.remember("last_response", response)

# --- THEN Steps ---
@then(parsers.parse('la respuesta debe tener un código de estado {status_code:d}'))

    # --- THEN Steps ---
def check_status_code(status_code: int, api_actor):
    response = api_actor.recall("last_response")
    actual_status = api_actor.asks_for(ResponseStatus(response))
    assert actual_status == status_code, f"Esperado {status_code}, recibido {actual_status}"

@then(parsers.parse('el cuerpo de la respuesta debe contener la categoría creada con el nombre "{name}"'))
def check_category_name(name: str, api_actor):
    response = api_actor.recall("last_response")
    data = api_actor.asks_for(ResponseJson(response))
    assert data.get("name") == name, f"Nombre esperado: {name}, recibido: {data.get('name')}"

@then("el cuerpo de la respuesta debe contener una lista de categorías")
def check_categories_list(api_actor):
    response = api_actor.recall("last_response")
    data = api_actor.asks_for(ResponseJson(response))
    assert isinstance(data, list), "La respuesta debe ser una lista de categorías"

@then("el cuerpo de la respuesta debe indicar error de autorización")
def check_auth_error(api_actor):
    response = api_actor.recall("last_response")
    text = api_actor.asks_for(ResponseText(response)).lower()
    assert "error" in text or api_actor.asks_for(ResponseStatus(response)) == 401

@then("el cuerpo de la respuesta debe indicar error de validación")
def check_validation_error(api_actor):
    response = api_actor.recall("last_response")
    text = api_actor.asks_for(ResponseText(response)).lower()
    assert "error" in text or api_actor.asks_for(ResponseStatus(response)) == 400

@pytest_bdd.given("que tengo un actor con habilidad de hacer requests a la API")
def setup_api_actor(api_actor):
    # El fixture api_actor ya tiene la habilidad
    pass

@pytest_bdd.given("que tengo un token de autorización válido")
def get_valid_token(api_actor):
    login_endpoint = f"{API_BASE_URL}/auth/login"
    credentials = {"username": TEST_USERNAME, "password": TEST_PASSWORD}
    response = api_actor.attempts_to(MakePostRequest(login_endpoint, json_data=credentials))
    api_actor.remember("auth_response", response)
    token = api_actor.asks_for(ResponseJson(response)).get("accessToken")
    api_actor.remember("bearer_token", token)

@pytest_bdd.given(parsers.parse('el endpoint "{endpoint}" está disponible'))
def set_endpoint(context, endpoint):
    context.endpoint = endpoint

@when("envío una solicitud POST con el siguiente cuerpo:")
def send_post_with_body(context, api_actor: Actor):
    body = {row['name']: row['value'] for row in context.table}
    token = api_actor.recall("bearer_token")
    headers = {
        "Content-Type": "application/json",
        "Accept": "text/plain",
        "Authorization": f"Bearer {token}"
    }
    response = api_actor.attempts_to(MakePostRequest(context.endpoint, json_data=body, headers=headers))
    api_actor.remember("last_response", response)

@when("envío una solicitud POST al endpoint de categorías")
def send_post_without_auth(api_actor: Actor):
    endpoint = f"{API_BASE_URL}/categories"
    body = {"name": "prueba A"}
    headers = {
        "Content-Type": "application/json",
        "Accept": "text/plain"
    }
    response = api_actor.attempts_to(MakePostRequest(endpoint, json_data=body, headers=headers))
    api_actor.remember("last_response", response)

@then(parsers.parse('la respuesta debe tener un código de estado {status_code:d}'))
def check_status_code(status_code: int, api_actor: Actor):
    response = api_actor.recall("last_response")
    actual_status = api_actor.asks_for(ResponseStatus(response))
    assert actual_status == status_code, f"Esperado {status_code}, recibido {actual_status}"

@then(parsers.parse('el cuerpo de la respuesta debe contener la categoría creada con el nombre "{name}"'))
def check_category_name(name: str, api_actor: Actor):
    response = api_actor.recall("last_response")
    data = api_actor.asks_for(ResponseJson(response))
    assert data.get("name") == name, f"Nombre esperado: {name}, recibido: {data.get('name')}"

@then("el cuerpo de la respuesta debe indicar error de autorización")
def check_auth_error(api_actor: Actor):
    response = api_actor.recall("last_response")
    text = api_actor.asks_for(ResponseText(response)).lower()
    assert "error" in text or api_actor.asks_for(ResponseStatus(response)) == 401

@then("el cuerpo de la respuesta debe indicar error de validación")
def check_validation_error(api_actor: Actor):
    response = api_actor.recall("last_response")
    text = api_actor.asks_for(ResponseText(response)).lower()
    assert "error" in text or api_actor.asks_for(ResponseStatus(response)) == 400
