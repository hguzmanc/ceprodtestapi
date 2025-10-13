Feature: Validación del endpoint de categorías
  Como usuario autorizado
  Quiero validar el funcionamiento del endpoint /categories
  Para asegurarme que responde correctamente a las solicitudes

  Scenario: Obtener todas las categorías exitosamente
    Given que tengo un token de autorización válido
    And el endpoint "https://solirisws-develop.farmacorp.com/ceprod-backend/api/v1/categories" está disponible
    When envío una solicitud GET con el header Authorization
    Then la respuesta debe tener un código de estado 200
    And el cuerpo de la respuesta debe contener una lista de categorías

  Scenario: Obtener categorías sin autorización
    Given que no tengo un token de autorización válido
    When envío una solicitud GET al endpoint de categorías
    Then la respuesta debe tener un código de estado 401
    And el cuerpo de la respuesta debe indicar error de autorización