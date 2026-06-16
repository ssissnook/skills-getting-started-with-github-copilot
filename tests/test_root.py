import pytest
from urllib.parse import quote


@pytest.mark.asyncio
async def test_get_activities(async_client):
    # Arrange: none (autouse fixture ensures clean state)

    # Act
    response = await async_client.get("/activities")

    # Assert
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    assert "Chess Club" in data


@pytest.mark.asyncio
async def test_signup_and_unregister(async_client):
    # Arrange
    activity = "Chess Club"
    email = "test-signup@example.com"

    # Act: sign up
    signup_url = f"/activities/{quote(activity)}/signup?email={quote(email)}"
    resp = await async_client.post(signup_url)

    # Assert signup succeeded and participant added
    assert resp.status_code == 200
    assert "Signed up" in resp.json().get("message", "")

    activities_resp = await async_client.get("/activities")
    assert email in activities_resp.json()[activity]["participants"]

    # Act: unregister
    del_url = f"/activities/{quote(activity)}/participants/{quote(email)}"
    del_resp = await async_client.delete(del_url)

    # Assert removal succeeded and participant removed
    assert del_resp.status_code == 200
    activities_resp2 = await async_client.get("/activities")
    assert email not in activities_resp2.json()[activity]["participants"]
