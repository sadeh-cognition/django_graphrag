import pytest
from ninja.testing import TestClient

from tests.test_project.urls import api


@pytest.fixture
def api_client() -> TestClient:
    return TestClient(api)
