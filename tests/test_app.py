from fastapi.testclient import TestClient

from src.app import app

client = TestClient(app)


def test_get_activities_returns_seeded_activities():
    # Arrange
    expected_activity = "Chess Club"

    # Act
    response = client.get("/activities")

    # Assert
    assert response.status_code == 200
    assert expected_activity in response.json()


def test_signup_rejects_duplicate_registration():
    # Arrange
    activity = "Chess Club"
    email = "michael@mergington.edu"

    # Act
    response = client.post(f"/activities/{activity}/signup", params={"email": email})

    # Assert
    assert response.status_code == 400
    assert response.json()["detail"] == "Student is already signed up"


def test_signup_and_unregister_participant():
    # Arrange
    activity = "Science Club"
    email = "newstudent@mergington.edu"

    # Act
    signup = client.post(f"/activities/{activity}/signup", params={"email": email})
    unregister = client.post(f"/activities/{activity}/unregister", params={"email": email})

    # Assert
    assert signup.status_code == 200
    assert unregister.status_code == 200
    assert email not in client.get("/activities").json()[activity]["participants"]
