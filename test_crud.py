# test_crud.py
import pytest

@pytest.fixture
def auth_token(client):
    # Fixture otomatis untuk mendapatkan token 
    client.post("/auth/register", json={"username": "cruduser", "password": "password", "role": "user"})
    response = client.post("/auth/login", data={"username": "cruduser", "password": "password"})
    return response.json()["access_token"]

def test_create_item(client, auth_token):
    headers = {"Authorization": f"Bearer {auth_token}"}
    response = client.post("/items/", json={"name": "Laptop", "description": "Gaming", "price": 1500.0}, headers=headers)
    assert response.status_code == 200
    assert response.json()["name"] == "Laptop"

def test_read_items(client, auth_token):
    headers = {"Authorization": f"Bearer {auth_token}"}
    client.post("/items/", json={"name": "Laptop", "price": 1500.0}, headers=headers)
    response = client.get("/items/", headers=headers)
    assert response.status_code == 200
    assert len(response.json()) > 0

# Tambahkan fungsi serupa untuk test_update_item dan test_delete_item