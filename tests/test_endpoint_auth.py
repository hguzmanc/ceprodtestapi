"""
Pruebas específicas para el endpoint de autenticación de Farmacorp.
"""
import pytest
import requests
import json


class TestFarmacorpAuthEndpoint:
    """
    Pruebas para el endpoint de autenticación de Farmacorp.
    """
    
    BASE_URL = "https://solirisws-develop.farmacorp.com"
    LOGIN_ENDPOINT = "/api/v1/auth/login"
    
    @pytest.fixture
    def valid_credentials(self):
        """Credenciales válidas para las pruebas."""
        return {
            "username": "ceprod",
            "password": "CeprodAdmin2025"
        }
    
    @pytest.fixture
    def invalid_credentials(self):
        """Credenciales inválidas para las pruebas."""
        return {
            "username": "invalid_user",
            "password": "wrong_password"
        }
    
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
            json=valid_credentials,
            headers=headers,
            timeout=30
        )
        
        # Verificaciones
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        response_data = response.json()
        assert "token" in response_data or "access_token" in response_data, "Response should contain token"
        
        print(f"✅ Login exitoso - Status: {response.status_code}")
        print(f"✅ Response: {json.dumps(response_data, indent=2)}")
    
    @pytest.mark.regression
    def test_login_fallido_con_credenciales_invalidas(self, invalid_credentials, headers):
        """
        Prueba: Login fallido con credenciales inválidas.
        """
        url = f"{self.BASE_URL}{self.LOGIN_ENDPOINT}"
        
        response = requests.post(
            url=url,
            json=invalid_credentials,
            headers=headers,
            timeout=30
        )
        
        # Verificaciones
        assert response.status_code in [401, 403], f"Expected 401/403, got {response.status_code}"
        
        response_data = response.json()
        assert "error" in response_data or "message" in response_data, "Response should contain error message"
        
        print(f"✅ Login fallido correctamente - Status: {response.status_code}")
        print(f"✅ Error message: {response_data}")
    
    @pytest.mark.regression
    def test_login_con_credenciales_vacias(self, headers):
        """
        Prueba: Login con credenciales vacías.
        """
        url = f"{self.BASE_URL}{self.LOGIN_ENDPOINT}"
        empty_credentials = {"username": "", "password": ""}
        
        response = requests.post(
            url=url,
            json=empty_credentials,
            headers=headers,
            timeout=30
        )
        
        # Verificaciones
        assert response.status_code in [400, 422], f"Expected 400/422, got {response.status_code}"
        
        print(f"✅ Validación de campos vacíos - Status: {response.status_code}")
    
    @pytest.mark.regression
    def test_login_sin_usuario(self, headers):
        """
        Prueba: Login sin nombre de usuario.
        """
        url = f"{self.BASE_URL}{self.LOGIN_ENDPOINT}"
        incomplete_credentials = {"password": "CeprodAdmin2025"}
        
        response = requests.post(
            url=url,
            json=incomplete_credentials,
            headers=headers,
            timeout=30
        )
        
        # Verificaciones
        assert response.status_code in [400, 422], f"Expected 400/422, got {response.status_code}"
        
        print(f"✅ Validación de usuario faltante - Status: {response.status_code}")
    
    @pytest.mark.regression
    def test_login_sin_contraseña(self, headers):
        """
        Prueba: Login sin contraseña.
        """
        url = f"{self.BASE_URL}{self.LOGIN_ENDPOINT}"
        incomplete_credentials = {"username": "ceprod"}
        
        response = requests.post(
            url=url,
            json=incomplete_credentials,
            headers=headers,
            timeout=30
        )
        
        # Verificaciones
        assert response.status_code in [400, 422], f"Expected 400/422, got {response.status_code}"
        
        print(f"✅ Validación de contraseña faltante - Status: {response.status_code}")
    
    @pytest.mark.api
    def test_tiempo_respuesta_endpoint(self, valid_credentials, headers):
        """
        Prueba: Verificar tiempo de respuesta del endpoint.
        """
        url = f"{self.BASE_URL}{self.LOGIN_ENDPOINT}"
        
        response = requests.post(
            url=url,
            json=valid_credentials,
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
            json=valid_credentials,
            headers=headers,
            timeout=30
        )
        
        # Verificar headers importantes
        assert "Content-Type" in response.headers, "Response should have Content-Type header"
        assert "application/json" in response.headers.get("Content-Type", ""), "Content-Type should be JSON"
        
        print(f"✅ Headers de respuesta: {dict(response.headers)}")
