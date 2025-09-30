Feature: Unidades de Negocio API
  Como usuario autenticado
  Quiero consultar las unidades de negocio
  Para visualizar los registros disponibles

  Background:
    Given la API de Farmacorp está ejecutándose
    And tengo credenciales válidas de API

  @api @smoke
  Scenario: Obtener unidades de negocio con token válido
    Given tengo credenciales válidas de usuario para "ceprod"
    And envío una petición POST a "/api/v1/auth/login" con las credenciales
    Then el estado de respuesta debe ser 200
    And la respuesta debe contener un token de acceso
    When envío una petición GET a "/api/v1/bussines-units" con el token de acceso
    Then el estado de respuesta debe ser 200
    And la respuesta debe ser una lista JSON de unidades de negocio

  @api
  Scenario: Obtener unidades de negocio sin token
    When envío una petición GET a "/api/v1/bussines-units" sin autenticación
    Then el estado de respuesta debe ser 401
    And el mensaje de error debe ser "Invalid credentials"

