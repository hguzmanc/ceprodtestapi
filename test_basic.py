"""
Basic test file in the root directory.
"""
def test_basic():
    """Basic test to verify pytest works."""
    assert True, "Basic test works!"

def test_math():
    """Test basic math operations."""
    assert 2 + 2 == 4, "Math works!"

if __name__ == "__main__":
    test_basic()
    test_math()
    print("All tests passed!")

