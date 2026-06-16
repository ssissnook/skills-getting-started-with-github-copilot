import copy
import pytest
from httpx import AsyncClient, ASGITransport
from src.app import app, activities as activities_db


@pytest.fixture
async def async_client():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac


@pytest.fixture(autouse=True)
def reset_activities():
    """Snapshot and restore the in-memory activities DB around each test."""
    original = copy.deepcopy(activities_db)
    yield
    activities_db.clear()
    activities_db.update(original)
