"""
Pytest configuration and fixtures for the test suite.
"""
import pytest
import os
import sys
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

try:
    from dotenv import load_dotenv
    # Load environment variables
    load_dotenv()
except ImportError:
    print("Warning: python-dotenv not installed. Environment variables will use defaults.")

try:
    from tests.screenplay.actors.actor import Actor
    from tests.screenplay.abilities.make_api_requests import MakeApiRequests
except ImportError as e:
    print(f"Warning: Could not import Screenplay components: {e}")
    # Create dummy classes to prevent import errors
    class Actor:
        def __init__(self, name):
            self.name = name
        def can(self, ability):
            return self
        def attempts_to(self, task):
            return None
        def asks_for(self, question):
            return None
        def remember(self, key, value):
            return self
        def recall(self, key):
            return None
    
    class MakeApiRequests:
        def __init__(self, base_url="", timeout=30):
            self.base_url = base_url
            self.timeout = timeout
        def add_header(self, key, value):
            return self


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


@pytest.fixture
def actor(environment):
    """
    Create an actor with basic abilities.
    """
    actor = Actor("Test User")
    yield actor


@pytest.fixture
def api_actor(environment):
    """
    Create an actor with API request ability.
    """
    actor = Actor("API User")
    api_ability = MakeApiRequests(
        base_url=environment['api_base_url'],
        timeout=environment['api_timeout']
    )
    actor.can(api_ability)
    yield actor


@pytest.fixture
def farmacorp_api_actor(environment):
    """
    Create an actor specifically for Farmacorp API testing.
    """
    actor = Actor("Farmacorp API User")
    api_ability = MakeApiRequests(
        base_url=environment['api_base_url'],
        timeout=environment['api_timeout']
    )
    actor.can(api_ability)
    
    # Set up default headers for Farmacorp API
    api_ability.add_header("Content-Type", "application/json")
    if environment['bearer_token']:
        api_ability.add_header("Authorization", f"Bearer {environment['bearer_token']}")
    
    yield actor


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


def pytest_collection_modifyitems(config, items):
    """
    Modify test collection to add markers based on test names.
    """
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