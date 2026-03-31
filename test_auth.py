# test_auth.py
def test_register_user_success(client):
    response = client.post("/auth/register", json={"username": "testuser", "password": "testpassword", "role": "user"})
    assert response.status_code == 200 # Atau 201 tergantung implementasimu

def test_register_duplicate_user(client):
    client.post("/auth/register", json={"username": "testuser", "password": "testpassword", "role": "user"})
    response = client.post("/auth/register", json={"username": "testuser", "password": "testpassword", "role": "user"})
    assert response.status_code == 400 # Biasanya mengembalikan 400 Bad Request untuk duplikat

def test_login_success(client):
    client.post("/auth/register", json={"username": "testuser", "password": "testpassword", "role": "user"})
    response = client.post("/auth/login", data={"username": "testuser", "password": "testpassword"})
    assert response.status_code == 200
    assert "access_token" in response.json()

def test_login_invalid_credentials(client):
    response = client.post("/auth/login", data={"username": "wronguser", "password": "wrongpassword"})
    assert response.status_code == 401