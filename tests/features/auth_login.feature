Feature: Autenticación API de Login
  Como usuario del sistema
  Quiero autenticarme con la API de Farmacorp
  Para poder acceder a recursos protegidos

  Background:
    Given la API de Farmacorp está ejecutándose
    And tengo credenciales válidas de API

  @api @smoke
  Scenario: Login exitoso con credenciales válidas
    Given tengo credenciales válidas de usuario para "ceprod"
    When envío una petición POST a "/api/v1/auth/login" con las credenciales
    Then el estado de respuesta debe ser 200
    And la respuesta debe contener un token de acceso
    And la respuesta debe contener información del usuario

  @api @regression
  Scenario: Login fallido con credenciales inválidas
    Given tengo credenciales inválidas de usuario
    When envío una petición POST a "/api/v1/auth/login" con credenciales inválidas
    Then el estado de respuesta debe ser 401
    And el mensaje de error debe ser "Invalid credentials"

  @api @regression
  Scenario: Login con credenciales vacías
    Given tengo credenciales vacías de usuario
    When envío una petición POST a "/api/v1/auth/login" con credenciales vacías
    Then el estado de respuesta debe ser 401
    And el mensaje de error debe ser "Invalid credentials"

  @api @regression
  Scenario: Login con nombre de usuario faltante
    Given tengo credenciales con nombre de usuario faltante
    When envío una petición POST a "/api/v1/auth/login" con credenciales incompletas
    Then el estado de respuesta debe ser 401
    And el mensaje de error debe ser "Invalid credentials"

  @api @regression
  Scenario: Login con contraseña faltante
    Given tengo credenciales con contraseña faltante
    When envío una petición POST a "/api/v1/auth/login" con credenciales incompletas
    Then el estado de respuesta debe ser 401
    And el mensaje de error debe ser "Invalid credentials"
