import pytest


@pytest.fixture(scope="session")
def base_url() -> str:
    return "https://jsonplaceholder.typicode.com/users"
