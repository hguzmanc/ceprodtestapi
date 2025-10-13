Feature: Validación del endpoint de categorías
  Como usuario autorizado
  Quiero validar el funcionamiento del endpoint /categories
  Para asegurarme que responde correctamente a las solicitudes

  Scenario: Crear una nueva categoría exitosamente
    Given que tengo un token de autorización válido
    And el endpoint "https://solirisws-develop.farmacorp.com/ceprod-backend/api/v1/categories" está disponible
    When envío una solicitud POST con el siguiente cuerpo:
      | name      |
      | prueba A  |
    Then la respuesta debe tener un código de estado 201
    And el cuerpo de la respuesta debe contener la categoría creada con el nombre "prueba A"

  Scenario: Crear una categoría sin autorización
    Given que no tengo un token de autorización válido
    When envío una solicitud POST al endpoint de categorías
    Then la respuesta debe tener un código de estado 401
    And el cuerpo de la respuesta debe indicar error de autorización

  Scenario: Crear una categoría con datos inválidos
    Given que tengo un token de autorización válido
    When envío una solicitud POST con el siguiente cuerpo:
      | name |
      |      |
    Then la respuesta debe tener un código de estado 400
    And el cuerpo de la respuesta debe indicar error de validación
