# Modelos Pydantic para API Testing

Este directorio contiene modelos Pydantic optimizados para validación de datos de API en el proyecto de pruebas automatizadas.

## 📁 Estructura

```
tests/models/
├── __init__.py              # Exports principales
├── base_models.py           # Modelos base y comunes
├── auth_models.py           # Modelos para autenticación
├── business_models.py       # Modelos para Business Units
├── validators.py            # Utilidades de validación
└── README.md               # Este archivo
```

## 🚀 Uso Rápido

### Validación de Respuestas de API

```python
from tests.models import BusinessUnitsResponse, validate_api_response

# En tus tests
response = requests.get("/api/v1/bussines-units")
validation_result = validate_api_response(response, BusinessUnitsResponse)

assert validation_result.is_valid, f"Validation failed: {validation_result.errors}"
```

### Validación de Datos de Entrada

```python
from tests.models import LoginRequest

# Validar datos antes de enviar
credentials = {"username": "ceprod", "password": "CeprodAdmin2025"}
login_request = LoginRequest.model_validate(credentials)
json_data = login_request.model_dump_json()
```

## 📋 Modelos Disponibles

### Autenticación (`auth_models.py`)

- **`LoginRequest`**: Datos de entrada para login
- **`LoginResponse`**: Respuesta exitosa de login
- **`AuthErrorResponse`**: Respuesta de error de autenticación
- **`UserInfo`**: Información del usuario autenticado

### Business Units (`business_models.py`)

- **`BusinessUnit`**: Modelo de una unidad de negocio
- **`BusinessUnitsResponse`**: Respuesta con lista de business units
- **`BusinessUnitRequest`**: Datos para crear/actualizar business units

### Modelos Base (`base_models.py`)

- **`BaseAPIResponse`**: Respuesta base para todas las APIs
- **`APIError`**: Modelo para errores de API
- **`ValidationError`**: Errores de validación específicos
- **`PaginationInfo`**: Información de paginación

## 🔧 Utilidades de Validación (`validators.py`)

### `validate_api_response(response, model_class, model_name=None)`

Valida una respuesta HTTP contra un modelo Pydantic.

```python
from tests.models import validate_api_response, BusinessUnitsResponse

validation_result = validate_api_response(response, BusinessUnitsResponse)
if validation_result.is_valid:
    data = validation_result.model_instance
    print(f"Business units: {len(data.bussinesUnits)}")
else:
    print(f"Errors: {validation_result.errors}")
```

### `validate_json_data(data, model_class, model_name=None)`

Valida datos JSON contra un modelo Pydantic.

```python
from tests.models import validate_json_data, LoginRequest

data = {"username": "test", "password": "test"}
validation_result = validate_json_data(data, LoginRequest)
```

## ✅ Beneficios

### 1. **Validación Automática**
- Los modelos validan automáticamente tipos, formatos y restricciones
- Mensajes de error claros cuando la API cambia

### 2. **Type Safety**
- Type hints completos para mejor IDE support
- Detección temprana de errores

### 3. **Documentación Automática**
- Los modelos sirven como documentación viva de la API
- Ejemplos incluidos en cada modelo

### 4. **Mantenibilidad**
- Cambios en la API se detectan inmediatamente en las pruebas
- Código más limpio y fácil de mantener

## 🎯 Ejemplos de Uso en Tests

### Test con Validación Automática

```python
def test_business_units_endpoint():
    response = requests.get("/api/v1/bussines-units")
    
    # Validación automática con mensajes claros
    validation_result = validate_api_response(response, BusinessUnitsResponse)
    
    assert validation_result.is_valid, (
        f"API response doesn't match expected model:\n"
        f"Status: {response.status_code}\n"
        f"Response: {response.text[:500]}\n"
        f"Errors: {validation_result.errors}"
    )
    
    # Trabajar con datos validados
    business_units = validation_result.model_instance
    assert len(business_units.bussinesUnits) > 0
```

### Step Definition con Validación

```python
@then("la respuesta debe ser una lista JSON de unidades de negocio")
def response_should_be_json_list_of_business_units(api_actor: Actor):
    response = api_actor.recall("last_response")
    
    validation_result = validate_api_response(response, BusinessUnitsResponse)
    
    assert validation_result.is_valid, (
        f"Response validation failed: {validation_result.errors}"
    )
```

## 🔍 Validaciones Incluidas

### LoginRequest
- Username no vacío
- Password no vacío
- Campos opcionales con valores por defecto

### BusinessUnit
- ID mayor que 0
- Name no vacío ni solo espacios
- Code opcional, convertido a mayúsculas
- Campos de fecha opcionales

### BusinessUnitsResponse
- Lista de BusinessUnit válida
- Manejo de listas vacías

## 📝 Notas Importantes

1. **Campos Adicionales**: Los modelos usan `extra = "forbid"` para detectar cambios no deseados en la API
2. **Validación Estricta**: Los validadores son estrictos por diseño para detectar problemas temprano
3. **Mensajes Claros**: Los errores de validación incluyen contexto detallado
4. **Compatibilidad**: Los modelos son compatibles con Pydantic v2

## 🚀 Próximos Pasos

Para agregar nuevos modelos:

1. Crear el modelo en el archivo correspondiente
2. Agregar imports en `__init__.py`
3. Actualizar este README
4. Crear tests para el nuevo modelo

## 📚 Referencias

- [Pydantic v2 Documentation](https://docs.pydantic.dev/2.0/)
- [Pydantic Validators](https://docs.pydantic.dev/2.0/concepts/validators/)
- [Type Hints en Python](https://docs.python.org/3/library/typing.html)
