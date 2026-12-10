from copy import deepcopy

import pytest
from fastapi.testclient import TestClient

from src.app import activities as activity_data
from src.app import app


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def activities():
    return activity_data


@pytest.fixture(autouse=True)
def restore_activities():
    original_activities = deepcopy(activity_data)
    yield
    activity_data.clear()
    activity_data.update(original_activities)
