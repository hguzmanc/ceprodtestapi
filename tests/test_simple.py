"""
Simple test to verify pytest is working.
"""
import pytest
import requests


def test_pytest_is_working():
    """Test that pytest is working correctly."""
    assert True, "Pytest is working!"


def test_requests_import():
    """Test that requests library is available."""
    assert requests is not None, "Requests library is available"


@pytest.mark.smoke
def test_smoke_marker():
    """Test with smoke marker."""
    assert True, "Smoke test is working"


@pytest.mark.api
def test_api_marker():
    """Test with api marker."""
    assert True, "API test is working"

