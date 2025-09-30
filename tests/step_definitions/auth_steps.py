"""
Step definitions for authentication API tests using Screenplay pattern.
"""
import pytest
from pytest_bdd import given, when, then, parsers
from tests.screenplay.actors.actor import Actor
from tests.screenplay.tasks.api_tasks import MakePostRequest, SetApiAuth, SetApiBaseUrl
from tests.config import API_BASE_URL, TEST_USERNAME, TEST_PASSWORD
from tests.screenplay.questions.api_questions import (
    ResponseStatus, ResponseJson, ResponseText, JsonFieldValue, IsSuccessful
)
from tests.models import LoginRequest, LoginResponse, AuthErrorResponse, validate_api_response


# Background steps
@given("la API de Farmacorp está ejecutándose")
def farmacorp_api_is_running(api_actor: Actor):
    """La API de Farmacorp está ejecutándose."""
    api_actor.attempts_to(SetApiBaseUrl(API_BASE_URL))


@given("tengo credenciales válidas de API")
def have_valid_api_credentials(api_actor: Actor):
    """Tengo credenciales válidas de API."""
    # Set up API headers for the request
    api_actor.remember("api_headers", {
        "Content-Type": "application/json",
        "Authorization": "Bearer {{bearerToken}}"
    })


# Given steps
@given(parsers.parse('tengo credenciales válidas de usuario para "{username}"'))
def have_valid_user_credentials(username: str, api_actor: Actor):
    """Tengo credenciales válidas de usuario."""
    if username == "ceprod":
        credentials = {
            "username": TEST_USERNAME,
            "password": TEST_PASSWORD
        }
    else:
        credentials = {
            "username": username,
            "password": "default_password"
        }
    api_actor.remember("user_credentials", credentials)


@given("tengo credenciales inválidas de usuario")
def have_invalid_user_credentials(api_actor: Actor):
    """Tengo credenciales inválidas de usuario."""
    credentials = {
        "username": "invalid_user",
        "password": "wrong_password"
    }
    api_actor.remember("user_credentials", credentials)


@given("tengo credenciales vacías de usuario")
def have_empty_user_credentials(api_actor: Actor):
    """Tengo credenciales vacías de usuario."""
    credentials = {
        "username": "",
        "password": ""
    }
    api_actor.remember("user_credentials", credentials)


@given("tengo credenciales con nombre de usuario faltante")
def have_credentials_missing_username(api_actor: Actor):
    """Tengo credenciales con nombre de usuario faltante."""
    credentials = {
        "password": "CeprodAdmin2025"
    }
    api_actor.remember("user_credentials", credentials)


@given("tengo credenciales con contraseña faltante")
def have_credentials_missing_password(api_actor: Actor):
    """Tengo credenciales con contraseña faltante."""
    credentials = {
        "username": "ceprod"
    }
    api_actor.remember("user_credentials", credentials)


# When steps
@when(parsers.parse('envío una petición POST a "{endpoint}" con las credenciales'))
def send_post_request_with_credentials(endpoint: str, api_actor: Actor):
    """Envío una petición POST con las credenciales."""
    credentials = api_actor.recall("user_credentials")
    headers = api_actor.recall("api_headers")
    
    response = api_actor.attempts_to(MakePostRequest(endpoint, json_data=credentials, headers=headers))
    api_actor.remember("last_response", response)


@when(parsers.parse('envío una petición POST a "{endpoint}" con credenciales inválidas'))
def send_post_request_with_invalid_credentials(endpoint: str, api_actor: Actor):
    """Envío una petición POST con credenciales inválidas."""
    credentials = api_actor.recall("user_credentials")
    headers = api_actor.recall("api_headers")
    
    response = api_actor.attempts_to(MakePostRequest(endpoint, json_data=credentials, headers=headers))
    api_actor.remember("last_response", response)


@when(parsers.parse('envío una petición POST a "{endpoint}" con credenciales vacías'))
def send_post_request_with_empty_credentials(endpoint: str, api_actor: Actor):
    """Envío una petición POST con credenciales vacías."""
    credentials = api_actor.recall("user_credentials")
    headers = api_actor.recall("api_headers")
    
    response = api_actor.attempts_to(MakePostRequest(endpoint, json_data=credentials, headers=headers))
    api_actor.remember("last_response", response)


@when(parsers.parse('envío una petición POST a "{endpoint}" con credenciales incompletas'))
def send_post_request_with_incomplete_credentials(endpoint: str, api_actor: Actor):
    """Envío una petición POST con credenciales incompletas."""
    credentials = api_actor.recall("user_credentials")
    headers = api_actor.recall("api_headers")
    
    response = api_actor.attempts_to(MakePostRequest(endpoint, json_data=credentials, headers=headers))
    api_actor.remember("last_response", response)


# Then steps
@then(parsers.parse('el estado de respuesta debe ser {status_code:d}'))
def response_status_should_be(status_code: int, api_actor: Actor):
    """El estado de respuesta debe ser el código especificado."""
    response = api_actor.recall("last_response")
    actual_status = api_actor.asks_for(ResponseStatus(response))
    assert actual_status == status_code, f"Expected status {status_code}, got {actual_status}"


@then("la respuesta debe contener un token de acceso")
def response_should_contain_access_token(api_actor: Actor):
    """La respuesta debe contener un token de acceso."""
    response = api_actor.recall("last_response")
    
    # Check for common token field names
    token_fields = ["accessToken"]
    response_json = api_actor.asks_for(ResponseJson(response))
    
    has_token = any(field in response_json for field in token_fields)
    assert has_token, f"Response should contain an access token. Available fields: {list(response_json.keys())}"


@then("la respuesta debe contener información del usuario")
def response_should_contain_user_info(api_actor: Actor):
    """La respuesta debe contener información del usuario."""
    response = api_actor.recall("last_response")
    response_json = api_actor.asks_for(ResponseJson(response))
    
    # Check for common user information fields
    user_fields = ["user", "user_id", "username", "email", "name", "id"]
    has_user_info = any(field in response_json for field in user_fields)
    assert has_user_info, f"Response should contain user information. Available fields: {list(response_json.keys())}"


@then("la respuesta debe contener un mensaje de error")
def response_should_contain_error_message(api_actor: Actor):
    """La respuesta debe contener un mensaje de error."""
    response = api_actor.recall("last_response")
    response_json = api_actor.asks_for(ResponseJson(response))
    
    # Check for common error field names
    error_fields = ["error", "message", "error_message", "errors", "detail"]
    has_error = any(field in response_json for field in error_fields)
    assert has_error, f"Response should contain an error message. Available fields: {list(response_json.keys())}"


@then("la respuesta debe contener errores de validación")
def response_should_contain_validation_errors(api_actor: Actor):
    """La respuesta debe contener errores de validación."""
    response = api_actor.recall("last_response")
    response_json = api_actor.asks_for(ResponseJson(response))
    
    # Check for validation error indicators
    validation_indicators = ["validation_errors", "field_errors", "errors", "details"]
    has_validation_errors = any(indicator in response_json for indicator in validation_indicators)
    
    # Also check if the response contains field-specific errors
    field_errors = any("username" in str(response_json).lower() or "password" in str(response_json).lower() 
                      for field in response_json.values() if isinstance(field, (str, dict)))
    
    assert has_validation_errors or field_errors, f"Response should contain validation errors. Available fields: {list(response_json.keys())}"


@then(parsers.parse('el mensaje de error debe ser "{expected_message}"'))
def error_message_should_be(expected_message: str, api_actor: Actor):
    """Valida que el mensaje de error sea exactamente el esperado."""
    response = api_actor.recall("last_response")
    try:
        response_json = api_actor.asks_for(ResponseJson(response))
        actual_message = str(response_json.get("message", "")).strip()
    except Exception:
        actual_message = api_actor.asks_for(ResponseText(response)).strip()
    assert actual_message == expected_message, f"Expected error message '{expected_message}', got '{actual_message}'"


# Steps de GET movidos a tests/step_definitions/bussines_units_steps.py
