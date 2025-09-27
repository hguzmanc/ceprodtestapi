# Proyecto de Pruebas Automatizadas - API Farmacorp

Este proyecto implementa pruebas automatizadas para la API de Farmacorp utilizando el patrón Screenplay y Gherkin (BDD).

## 🏗️ Estructura del Proyecto

```
pythonProject/
├── requirements.txt                    # Dependencias del proyecto
├── pytest.ini                        # Configuración de pytest
├── env.example                        # Variables de entorno de ejemplo
├── tests/                             # Directorio principal de pruebas
│   ├── features/                      # Archivos .feature de Gherkin
│   │   └── auth_login.feature         # Feature de autenticación
│   ├── step_definitions/              # Step definitions
│   │   └── auth_steps.py              # Pasos para autenticación
│   ├── screenplay/                    # Patrón Screenplay
│   │   ├── actors/                    # Actores
│   │   ├── tasks/                     # Tareas
│   │   ├── questions/                 # Preguntas
│   │   └── abilities/                 # Habilidades
│   ├── data/                          # Datos de prueba
│   │   └── test_data/                 # Datos específicos
│   ├── utils/                         # Utilidades
│   ├── fixtures/                      # Fixtures de pytest
│   ├── reports/                       # Reportes
│   └── allure-results/               # Resultados de Allure
└── reports/                           # Reportes globales
```

## 🚀 Configuración Inicial

### 1. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 2. Configurar variables de entorno

Copia el archivo `env.example` a `.env` y configura las variables:

```bash
cp env.example .env
```

Edita el archivo `.env` con tus valores:

```env
# Environment Configuration
ENVIRONMENT=dev
API_BASE_URL=https://solirisws-develop.farmacorp.com
API_TIMEOUT=30
BEARER_TOKEN=tu_token_aqui
TEST_USERNAME=ceprod
TEST_PASSWORD=CeprodAdmin2025
```

## 🧪 Ejecutar Pruebas

### Ejecutar todas las pruebas

```bash
pytest
```

### Ejecutar pruebas específicas

```bash
# Solo pruebas de autenticación
pytest tests/features/auth_login.feature

# Solo pruebas marcadas como smoke
pytest -m smoke

# Solo pruebas de API
pytest -m api
```

### Ejecutar con reportes

```bash
# Con reporte HTML
pytest --html=reports/report.html

# Con Allure
pytest --alluredir=allure-results
allure serve allure-results
```

## 📋 Escenarios de Prueba

### Autenticación API

El proyecto incluye los siguientes escenarios de prueba para el endpoint de login:

1. **Login exitoso con credenciales válidas** (`@smoke`)
   - Usuario: `ceprod`
   - Contraseña: `CeprodAdmin2025`
   - Esperado: Status 200, token de acceso

2. **Login fallido con credenciales inválidas** (`@regression`)
   - Credenciales incorrectas
   - Esperado: Status 401, mensaje de error

3. **Login con credenciales vacías** (`@regression`)
   - Campos vacíos
   - Esperado: Status 400, errores de validación

4. **Login con nombre de usuario faltante** (`@regression`)
   - Solo contraseña
   - Esperado: Status 400, errores de validación

5. **Login con contraseña faltante** (`@regression`)
   - Solo usuario
   - Esperado: Status 400, errores de validación

## 🎭 Patrón Screenplay

### Actores (Actors)
Representan usuarios o sistemas que pueden realizar acciones:

```python
actor = Actor("Usuario de Prueba")
actor.can(BrowseTheWeb())
actor.can(MakeApiRequests())
```

### Tareas (Tasks)
Acciones que puede realizar un actor:

```python
actor.attempts_to(MakePostRequest("/api/v1/auth/login", json_data=credentials))
```

### Preguntas (Questions)
Verificaciones y assertions:

```python
status = actor.asks_for(ResponseStatus(response))
assert status == 200
```

### Habilidades (Abilities)
Capacidades que tiene un actor:

```python
actor.can(MakeApiRequests(base_url="https://api.example.com"))
```

## 🔧 Configuración Avanzada

### Marcadores de Prueba

- `@smoke`: Pruebas críticas que deben pasar siempre
- `@regression`: Pruebas de regresión
- `@api`: Pruebas de API
- `@ui`: Pruebas de interfaz de usuario
- `@slow`: Pruebas que tardan mucho en ejecutarse

### Variables de Entorno

| Variable | Descripción | Valor por defecto |
|----------|-------------|-------------------|
| `ENVIRONMENT` | Entorno de pruebas | `dev` |
| `API_BASE_URL` | URL base de la API | `https://solirisws-develop.farmacorp.com` |
| `API_TIMEOUT` | Timeout de requests | `30` |
| `BEARER_TOKEN` | Token de autorización | - |
| `TEST_USERNAME` | Usuario de prueba | `ceprod` |
| `TEST_PASSWORD` | Contraseña de prueba | `CeprodAdmin2025` |

## 📊 Reportes

### Reporte HTML
```bash
pytest --html=reports/report.html --self-contained-html
```

### Reporte Allure
```bash
pytest --alluredir=allure-results
allure serve allure-results
```

## 🛠️ Desarrollo

### Agregar nuevos escenarios

1. Edita el archivo `.feature` correspondiente
2. Implementa los step definitions en `step_definitions/`
3. Crea las tareas y preguntas necesarias en `screenplay/`

### Agregar nuevas APIs

1. Crea un nuevo archivo `.feature`
2. Implementa los step definitions
3. Agrega las tareas específicas en `screenplay/tasks/`
4. Agrega las preguntas en `screenplay/questions/`

## 📝 Notas Importantes

- Las pruebas están configuradas para el endpoint: `https://solirisws-develop.farmacorp.com/api/v1/auth/login`
- Las credenciales por defecto son: `ceprod` / `CeprodAdmin2025`
- El proyecto usa el patrón Screenplay para mantener el código limpio y mantenible
- Los escenarios están escritos en español para facilitar la comprensión del equipo

