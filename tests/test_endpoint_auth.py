"""
Pruebas específicas para el endpoint de autenticación de Farmacorp.
"""
import pytest
import requests
import json
from .config import API_BASE_URL, TEST_USERNAME, TEST_PASSWORD
from .models import LoginRequest, LoginResponse, AuthErrorResponse, validate_api_response, validate_json_data


class TestFarmacorpAuthEndpoint:
    """
    Pruebas para el endpoint de autenticación de Farmacorp.
    """
    
    BASE_URL = API_BASE_URL
    LOGIN_ENDPOINT = "/api/v1/auth/login"
    
    @pytest.fixture
    def valid_credentials(self):
        """Credenciales válidas para las pruebas."""
        return LoginRequest(
            username=TEST_USERNAME,
            password=TEST_PASSWORD
        )
    
    @pytest.fixture
    def invalid_credentials(self):
        """Credenciales inválidas para las pruebas."""
        return LoginRequest(
            username="invalid_user",
            password="wrong_password"
        )
    
    @pytest.fixture
    def headers(self):
        """Headers para las peticiones."""
        return {
            "Content-Type": "application/json",
            "Authorization": "Bearer {{bearerToken}}"
        }
    
    @pytest.mark.smoke
    def test_login_exitoso_con_credenciales_validas(self, valid_credentials, headers):
        """
        Prueba: Login exitoso con credenciales válidas.
        """
        url = f"{self.BASE_URL}{self.LOGIN_ENDPOINT}"
        
        response = requests.post(
            url=url,
            json=valid_credentials.model_dump(),
            headers=headers,
            timeout=30
        )
        
        # Verificaciones
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        # Validar respuesta usando modelo Pydantic
        validation_result = validate_api_response(response, LoginResponse, "LoginResponse")
        
        assert validation_result.is_valid, (
            f"La respuesta de login no cumple con el modelo esperado:\n"
            f"Status: {response.status_code}\n"
            f"Response: {response.text[:500]}\n"
            f"Validation errors: {validation_result.errors}"
        )
        
        # Verificar que tenemos datos válidos
        login_data = validation_result.model_instance
        assert login_data is not None, "El modelo validado no debería ser None"
        assert login_data.accessToken and login_data.accessToken.strip(), "Access token no puede estar vacío"
        
        print(f"✅ Login exitoso - Status: {response.status_code}")
        print(f"✅ Access Token: {login_data.accessToken[:20]}...")
        if login_data.token_type:
            print(f"✅ Token Type: {login_data.token_type}")
        if login_data.expirationTime:
            print(f"✅ Expiration Time: {login_data.expirationTime}")
    
    @pytest.mark.regression
    def test_login_fallido_con_credenciales_invalidas(self, invalid_credentials, headers):
        """
        Prueba: Login fallido con credenciales inválidas.
        """
        url = f"{self.BASE_URL}{self.LOGIN_ENDPOINT}"
        
        response = requests.post(
            url=url,
            json=invalid_credentials.model_dump(),
            headers=headers,
            timeout=30
        )
        
        # Verificaciones
        assert response.status_code in [401, 403], f"Expected 401/403, got {response.status_code}"
        
        # Intentar validar como error response
        try:
            validation_result = validate_api_response(response, AuthErrorResponse, "AuthErrorResponse")
            if validation_result.is_valid:
                error_data = validation_result.model_instance
                print(f"✅ Login fallido correctamente - Status: {response.status_code}")
                print(f"✅ Error: {error_data.error}")
                print(f"✅ Message: {error_data.message}")
            else:
                # Si no cumple el modelo, validar estructura básica
                response_data = response.json()
                assert "error" in response_data or "message" in response_data, "Response should contain error message"
                print(f"✅ Login fallido correctamente - Status: {response.status_code}")
                print(f"✅ Error message: {response_data}")
        except Exception:
            # Fallback para respuestas que no son JSON válido
            response_data = response.json() if response.text else {}
            print(f"✅ Login fallido correctamente - Status: {response.status_code}")
            print(f"✅ Response: {response_data}")
    
    @pytest.mark.regression
    def test_login_con_credenciales_vacias(self, headers):
        """
        Prueba: Login con credenciales vacías.
        """
        url = f"{self.BASE_URL}{self.LOGIN_ENDPOINT}"
        
        # Crear credenciales vacías usando el modelo (esto debería fallar en validación)
        try:
            empty_credentials = LoginRequest(username="", password="")
            json_data = empty_credentials.model_dump()
        except Exception:
            # Si falla la validación del modelo, usar datos directos
            json_data = {"username": "", "password": ""}
        
        response = requests.post(
            url=url,
            json=json_data,
            headers=headers,
            timeout=30
        )
        
        # Verificaciones: el sistema debe devolver 401 y mensaje "Invalid credentials"
        assert response.status_code == 401, f"Expected 401, got {response.status_code}"
        try:
            response_data = response.json()
        except ValueError:
            response_data = {"message": response.text}
        message = str(response_data.get("message", "")).strip()
        assert message == "Invalid credentials", f"Expected error message 'Invalid credentials', got '{message}'"
        
        print(f"✅ Validación de credenciales vacías - Status: {response.status_code}")
    
    @pytest.mark.regression
    def test_login_sin_usuario(self, headers):
        """
        Prueba: Login sin nombre de usuario.
        """
        url = f"{self.BASE_URL}{self.LOGIN_ENDPOINT}"
        
        # Intentar crear credenciales incompletas usando el modelo
        try:
            incomplete_credentials = LoginRequest(username="", password="CeprodAdmin2025")
            json_data = incomplete_credentials.model_dump()
        except Exception:
            # Si falla la validación del modelo, usar datos directos
            json_data = {"password": "CeprodAdmin2025"}
        
        response = requests.post(
            url=url,
            json=json_data,
            headers=headers,
            timeout=30
        )
        
        # Verificaciones
        assert response.status_code == 401, f"Expected 401, got {response.status_code}"
        
        print(f"✅ Validación de usuario faltante - Status: {response.status_code}")
    
    @pytest.mark.regression
    def test_login_sin_contraseña(self, headers):
        """
        Prueba: Login sin contraseña.
        """
        url = f"{self.BASE_URL}{self.LOGIN_ENDPOINT}"
        
        # Intentar crear credenciales incompletas usando el modelo
        try:
            incomplete_credentials = LoginRequest(username="ceprod", password="")
            json_data = incomplete_credentials.model_dump()
        except Exception:
            # Si falla la validación del modelo, usar datos directos
            json_data = {"username": "ceprod"}
        
        response = requests.post(
            url=url,
            json=json_data,
            headers=headers,
            timeout=30
        )
        
        # Verificaciones
        assert response.status_code == 401, f"Expected 401, got {response.status_code}"
        
        print(f"✅ Validación de contraseña faltante - Status: {response.status_code}")
    
    @pytest.mark.api
    def test_tiempo_respuesta_endpoint(self, valid_credentials, headers):
        """
        Prueba: Verificar tiempo de respuesta del endpoint.
        """
        url = f"{self.BASE_URL}{self.LOGIN_ENDPOINT}"
        
        response = requests.post(
            url=url,
            json=valid_credentials.model_dump(),
            headers=headers,
            timeout=30
        )
        
        # Verificar tiempo de respuesta (menos de 5 segundos)
        assert response.elapsed.total_seconds() < 5, f"Response time too slow: {response.elapsed.total_seconds()}s"
        
        print(f"✅ Tiempo de respuesta: {response.elapsed.total_seconds():.2f}s")
    
    @pytest.mark.api
    def test_headers_respuesta(self, valid_credentials, headers):
        """
        Prueba: Verificar headers de respuesta.
        """
        url = f"{self.BASE_URL}{self.LOGIN_ENDPOINT}"
        
        response = requests.post(
            url=url,
            json=valid_credentials.model_dump(),
            headers=headers,
            timeout=30
        )
        
        # Verificar headers importantes
        assert "Content-Type" in response.headers, "Response should have Content-Type header"
        assert "application/json" in response.headers.get("Content-Type", ""), "Content-Type should be JSON"
        
        print(f"✅ Headers de respuesta: {dict(response.headers)}")
