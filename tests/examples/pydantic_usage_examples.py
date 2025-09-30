"""
Ejemplos de uso de los modelos Pydantic implementados.
"""
import json
from requests import Response
from tests.models import (
    LoginRequest, LoginResponse, BusinessUnitsResponse, BusinessUnit,
    validate_api_response, validate_json_data, ValidationResult
)


def example_validate_login_request():
    """
    Ejemplo de validación de datos de login antes de enviar.
    """
    print("=== Ejemplo: Validación de Login Request ===")
    
    # Datos de entrada válidos
    valid_credentials = {
        "username": "ceprod",
        "password": "CeprodAdmin2025",
        "remember_me": True
    }
    
    # Validar usando Pydantic
    try:
        login_request = LoginRequest.model_validate(valid_credentials)
        print(f"✓ Login request válido: {login_request.model_dump()}")
        
        # Convertir a JSON para enviar
        json_data = login_request.model_dump_json()
        print(f"✓ JSON para enviar: {json_data}")
        
    except Exception as e:
        print(f"✗ Error de validación: {e}")
    
    # Datos de entrada inválidos
    invalid_credentials = {
        "username": "",  # Username vacío
        "password": "CeprodAdmin2025"
    }
    
    try:
        login_request = LoginRequest.model_validate(invalid_credentials)
        print(f"✓ Login request válido: {login_request.model_dump()}")
    except Exception as e:
        print(f"✗ Error esperado de validación: {e}")


def example_validate_business_units_response():
    """
    Ejemplo de validación de respuesta de business units.
    """
    print("\n=== Ejemplo: Validación de Business Units Response ===")
    
    # Simular respuesta de API
    api_response_data = {
        "bussinesUnits": [
            {
                "id": 1,
                "name": "Amarket",
                "code": "AMKT",
                "description": "Unidad de negocio Amarket",
                "is_active": True
            },
            {
                "id": 2,
                "name": "Brands",
                "code": "BRND",
                "description": "Unidad de negocio Brands",
                "is_active": True
            }
        ]
    }
    
    # Validar usando Pydantic
    validation_result = validate_json_data(api_response_data, BusinessUnitsResponse)
    
    if validation_result.is_valid:
        print("✓ Respuesta válida")
        business_units = validation_result.model_instance
        
        print(f"✓ Número de business units: {len(business_units.bussinesUnits)}")
        
        for unit in business_units.bussinesUnits:
            print(f"  - ID: {unit.id}, Name: {unit.name}, Code: {unit.code}")
    else:
        print(f"✗ Respuesta inválida: {validation_result.errors}")


def example_validate_error_response():
    """
    Ejemplo de validación de respuesta de error.
    """
    print("\n=== Ejemplo: Validación de Error Response ===")
    
    # Simular respuesta de error
    error_response_data = {
        "error": "InvalidCredentials",
        "message": "Credenciales inválidas",
        "error_code": "AUTH_001"
    }
    
    # Validar usando Pydantic
    validation_result = validate_json_data(error_response_data, AuthErrorResponse)
    
    if validation_result.is_valid:
        print("✓ Error response válido")
        error_data = validation_result.model_instance
        print(f"  - Error: {error_data.error}")
        print(f"  - Message: {error_data.message}")
        print(f"  - Code: {error_data.error_code}")
    else:
        print(f"✗ Error response inválido: {validation_result.errors}")


def example_working_with_models():
    """
    Ejemplo de trabajo directo con los modelos.
    """
    print("\n=== Ejemplo: Trabajo Directo con Modelos ===")
    
    # Crear un BusinessUnit manualmente
    business_unit = BusinessUnit(
        id=3,
        name="Nueva Unidad",
        code="NEWU",
        description="Una nueva unidad de negocio",
        is_active=True
    )
    
    print(f"✓ BusinessUnit creado: {business_unit.model_dump()}")
    
    # Convertir a JSON
    json_output = business_unit.model_dump_json(indent=2)
    print(f"✓ JSON output:\n{json_output}")
    
    # Crear BusinessUnitsResponse
    business_units_response = BusinessUnitsResponse(
        bussinesUnits=[business_unit]
    )
    
    print(f"✓ BusinessUnitsResponse creado con {len(business_units_response.bussinesUnits)} unidades")


def example_field_validation():
    """
    Ejemplo de validación de campos específicos.
    """
    print("\n=== Ejemplo: Validación de Campos Específicos ===")
    
    # Probar validaciones de campos
    test_cases = [
        {"id": 0, "name": "Test"},  # ID debe ser > 0
        {"id": 1, "name": ""},      # Name no puede estar vacío
        {"id": 1, "name": "   "},   # Name no puede ser solo espacios
        {"id": 1, "name": "Valid Name"},  # Válido
    ]
    
    for i, test_data in enumerate(test_cases, 1):
        print(f"\nTest case {i}: {test_data}")
        try:
            business_unit = BusinessUnit.model_validate(test_data)
            print(f"  ✓ Válido: {business_unit.model_dump()}")
        except Exception as e:
            print(f"  ✗ Inválido: {e}")


if __name__ == "__main__":
    """
    Ejecutar todos los ejemplos.
    """
    print("Ejemplos de uso de modelos Pydantic para API Testing")
    print("=" * 60)
    
    example_validate_login_request()
    example_validate_business_units_response()
    example_validate_error_response()
    example_working_with_models()
    example_field_validation()
    
    print("\n" + "=" * 60)
    print("Ejemplos completados!")
