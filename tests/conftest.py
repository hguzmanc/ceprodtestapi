"""
Robust pytest configuration with error handling.
"""
import pytest
import os
import sys


@pytest.fixture(scope="session")
def environment():
    """
    Environment configuration fixture with error handling.
    """
    try:
        return {
            'environment': os.getenv('ENVIRONMENT', 'dev'),
            'api_base_url': os.getenv('API_BASE_URL', 'https://solirisws-develop.farmacorp.com'),
            'api_timeout': int(os.getenv('API_TIMEOUT', '30')),
            'api_retries': int(os.getenv('API_RETRIES', '3')),
            'bearer_token': os.getenv('BEARER_TOKEN', ''),
            'test_username': os.getenv('TEST_USERNAME', 'ceprod'),
            'test_password': os.getenv('TEST_PASSWORD', 'CeprodAdmin2025')
        }
    except (ValueError, TypeError) as e:
        print(f"Warning: Error parsing environment variables: {e}")
        return {
            'environment': 'dev',
            'api_base_url': 'https://solirisws-develop.farmacorp.com',
            'api_timeout': 30,
            'api_retries': 3,
            'bearer_token': '',
            'test_username': 'ceprod',
            'test_password': 'CeprodAdmin2025'
        }


@pytest.fixture(autouse=True)
def setup_test_environment():
    """
    Setup test environment with error handling.
    """
    try:
        # Create reports directory if it doesn't exist
        os.makedirs('reports', exist_ok=True)
        os.makedirs('allure-results', exist_ok=True)
    except (OSError, PermissionError) as e:
        print(f"Warning: Could not create directories: {e}")
    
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
    Configure pytest with custom markers and error handling.
    """
    if config is None:
        print("Warning: config is None, skipping marker configuration")
        return
    
    try:
        config.addinivalue_line("markers", "smoke: Smoke tests")
        config.addinivalue_line("markers", "regression: Regression tests")
        config.addinivalue_line("markers", "api: API tests")
        config.addinivalue_line("markers", "ui: UI tests")
        config.addinivalue_line("markers", "slow: Slow running tests")
    except Exception as e:
        print(f"Warning: Error configuring markers: {e}")


def pytest_collection_modifyitems(config, items):
    """
    Modify test collection with error handling.
    """
    if not items:
        return
    
    try:
        for item in items:
            # Add smoke marker to tests with 'smoke' in the name
            if 'smoke' in item.name.lower():
                item.add_marker(pytest.mark.smoke)
            
            # Add regression marker to tests with 'regression' in the name
            if 'regression' in item.name.lower():
                item.add_marker(pytest.mark.regression)
            
            # Add api marker to tests with 'api' in the name
            if 'api' in item.name.lower():
                item.add_marker(pytest.mark.api)
            
            # Add ui marker to tests with 'ui' in the name
            if 'ui' in item.name.lower():
                item.add_marker(pytest.mark.ui)
            
            # Add slow marker to tests with 'slow' in the name
            if 'slow' in item.name.lower():
                item.add_marker(pytest.mark.slow)
    except Exception as e:
        print(f"Warning: Error modifying test items: {e}")
