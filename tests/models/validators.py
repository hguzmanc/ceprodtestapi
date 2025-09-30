"""
Utilidades para validación automática con Pydantic.
"""
import json
from typing import Any, Dict, Type, Union, Optional
from pydantic import BaseModel, ValidationError as PydanticValidationError
from requests import Response


class ValidationResult:
    """
    Resultado de una validación con Pydantic.
    """
    def __init__(self, is_valid: bool, model_instance: Optional[BaseModel] = None, errors: Optional[Dict[str, Any]] = None):
        self.is_valid = is_valid
        self.model_instance = model_instance
        self.errors = errors or {}
    
    def __bool__(self):
        return self.is_valid


class APIModelValidator:
    """
    Validador de respuestas de API usando modelos Pydantic.
    """
    
    @staticmethod
    def validate_response(response: Response, model_class: Type[BaseModel]) -> ValidationResult:
        """
        Valida una respuesta HTTP contra un modelo Pydantic.
        
        Args:
            response: Respuesta HTTP de requests
            model_class: Clase del modelo Pydantic a usar para validación
            
        Returns:
            ValidationResult: Resultado de la validación
        """
        try:
            # Intentar parsear JSON
            response_data = response.json()
            
            # Validar contra el modelo
            model_instance = model_class.model_validate(response_data)
            
            return ValidationResult(
                is_valid=True,
                model_instance=model_instance,
                errors={}
            )
            
        except json.JSONDecodeError as e:
            return ValidationResult(
                is_valid=False,
                model_instance=None,
                errors={
                    "json_error": f"Error parsing JSON: {str(e)}",
                    "response_text": response.text[:500]
                }
            )
            
        except PydanticValidationError as e:
            return ValidationResult(
                is_valid=False,
                model_instance=None,
                errors={
                    "validation_error": "Validation failed",
                    "pydantic_errors": e.errors(),
                    "response_data": response_data if 'response_data' in locals() else None
                }
            )
            
        except Exception as e:
            return ValidationResult(
                is_valid=False,
                model_instance=None,
                errors={
                    "unexpected_error": f"Unexpected error: {str(e)}",
                    "error_type": type(e).__name__
                }
            )
    
    @staticmethod
    def validate_json_data(data: Dict[str, Any], model_class: Type[BaseModel]) -> ValidationResult:
        """
        Valida datos JSON contra un modelo Pydantic.
        
        Args:
            data: Datos JSON a validar
            model_class: Clase del modelo Pydantic a usar para validación
            
        Returns:
            ValidationResult: Resultado de la validación
        """
        try:
            model_instance = model_class.model_validate(data)
            return ValidationResult(
                is_valid=True,
                model_instance=model_instance,
                errors={}
            )
            
        except PydanticValidationError as e:
            return ValidationResult(
                is_valid=False,
                model_instance=None,
                errors={
                    "validation_error": "Validation failed",
                    "pydantic_errors": e.errors(),
                    "input_data": data
                }
            )
            
        except Exception as e:
            return ValidationResult(
                is_valid=False,
                model_instance=None,
                errors={
                    "unexpected_error": f"Unexpected error: {str(e)}",
                    "error_type": type(e).__name__
                }
            )
    
    @staticmethod
    def create_validation_assertion_message(result: ValidationResult, model_name: str) -> str:
        """
        Crea un mensaje de assertion detallado para fallos de validación.
        
        Args:
            result: Resultado de la validación
            model_name: Nombre del modelo que se estaba validando
            
        Returns:
            str: Mensaje detallado del error
        """
        if result.is_valid:
            return f"Validación exitosa para {model_name}"
        
        error_parts = [f"Validación falló para {model_name}:"]
        
        if "json_error" in result.errors:
            error_parts.append(f"Error JSON: {result.errors['json_error']}")
            if "response_text" in result.errors:
                error_parts.append(f"Respuesta: {result.errors['response_text']}")
        
        elif "validation_error" in result.errors:
            error_parts.append("Errores de validación:")
            for error in result.errors.get("pydantic_errors", []):
                field = " -> ".join(str(loc) for loc in error["loc"])
                error_parts.append(f"  - {field}: {error['msg']}")
        
        elif "unexpected_error" in result.errors:
            error_parts.append(f"Error inesperado: {result.errors['unexpected_error']}")
        
        return "\n".join(error_parts)


def validate_api_response(response: Response, model_class: Type[BaseModel], model_name: str = None) -> ValidationResult:
    """
    Función de conveniencia para validar respuestas de API.
    
    Args:
        response: Respuesta HTTP
        model_class: Modelo Pydantic a usar
        model_name: Nombre del modelo para mensajes de error
        
    Returns:
        ValidationResult: Resultado de la validación
    """
    model_name = model_name or model_class.__name__
    return APIModelValidator.validate_response(response, model_class)


def validate_json_data(data: Dict[str, Any], model_class: Type[BaseModel], model_name: str = None) -> ValidationResult:
    """
    Función de conveniencia para validar datos JSON.
    
    Args:
        data: Datos a validar
        model_class: Modelo Pydantic a usar
        model_name: Nombre del modelo para mensajes de error
        
    Returns:
        ValidationResult: Resultado de la validación
    """
    model_name = model_name or model_class.__name__
    return APIModelValidator.validate_json_data(data, model_class)
