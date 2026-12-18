import os
from werkzeug.security import generate_password_hash

# Test-only credentials
os.environ["SECRET_KEY"] = "test-secret-key"
os.environ["ADMIN_USERNAME"] = "testadmin"
os.environ["ADMIN_PASSWORD_HASH"] = generate_password_hash("test-password")

from app.app import app


def test_homepage_requires_login():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 302
    assert "/login" in response.location


def test_admin_login():
    client = app.test_client()
    response = client.post(
        "/login",
        data={
            "username": "testadmin",
            "password": "test-password"
        },
        follow_redirects=True
    )
    assert response.status_code == 200


def test_health():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "healthy"}
