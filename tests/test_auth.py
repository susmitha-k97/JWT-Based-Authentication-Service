def register_user(client):
    return client.post("/auth/register", json={
        "username": "test_user",
        "email": "test@example.com",
        "password": "StrongPass123!"
    })

def test_register_user(client):
    response = register_user(client)
    assert response.status_code == 201
    body = response.json()
    assert body["username"] == "test_user"
    assert "hashed_password" not in body
    assert "password" not in body

def test_duplicate_registration_rejected(client):
    assert register_user(client).status_code == 201
    response = client.post("/auth/register", json={
        "username": "test_user",
        "email": "another@example.com",
        "password": "StrongPass123!"
    })
    assert response.status_code == 409

def test_login_and_access_protected_route(client):
    assert register_user(client).status_code == 201
    response = client.post("/auth/login", data={
        "username": "test_user",
        "password": "StrongPass123!"
    })
    assert response.status_code == 200
    token = response.json()["access_token"]

    me = client.get("/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert me.status_code == 200
    assert me.json()["email"] == "test@example.com"

def test_wrong_password_rejected(client):
    assert register_user(client).status_code == 201
    response = client.post("/auth/login", data={
        "username": "test_user",
        "password": "WrongPassword!"
    })
    assert response.status_code == 401

def test_protected_route_rejects_missing_token(client):
    response = client.get("/auth/me")
    assert response.status_code == 401
