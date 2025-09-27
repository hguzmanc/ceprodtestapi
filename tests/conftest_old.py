"""
Simple pytest configuration without complex imports.
"""
import pytest
import os


@pytest.fixture(scope="session")
def environment():
    """
    Environment configuration fixture.
    """
    return {
        'environment': os.getenv('ENVIRONMENT', 'dev'),
        'api_base_url': os.getenv('API_BASE_URL', 'https://solirisws-develop.farmacorp.com'),
        'api_timeout': int(os.getenv('API_TIMEOUT', '30')),
        'api_retries': int(os.getenv('API_RETRIES', '3')),
        'bearer_token': os.getenv('BEARER_TOKEN', ''),
        'test_username': os.getenv('TEST_USERNAME', 'ceprod'),
        'test_password': os.getenv('TEST_PASSWORD', 'CeprodAdmin2025')
    }


@pytest.fixture(autouse=True)
def setup_test_environment():
    """
    Setup test environment before each test.
    """
    # Create reports directory if it doesn't exist
    os.makedirs('reports', exist_ok=True)
    os.makedirs('allure-results', exist_ok=True)
    
    yield
    
    # Cleanup after test
    pass


@pytest.fixture
def test_data():
    """
    Test data fixture for authentication tests.
    """
    return {
        'valid_credentials': {
            'username': 'ceprod',
            'password': 'CeprodAdmin2025'
        },
        'invalid_credentials': {
            'username': 'invalid_user',
            'password': 'wrong_password'
        },
        'api_endpoints': {
            'login': '/api/v1/auth/login'
        }
    }


def pytest_configure(config):
    """
    Configure pytest with custom markers.
    """
    config.addinivalue_line("markers", "smoke: Smoke tests")
    config.addinivalue_line("markers", "regression: Regression tests")
    config.addinivalue_line("markers", "api: API tests")
    config.addinivalue_line("markers", "ui: UI tests")
    config.addinivalue_line("markers", "slow: Slow running tests")
