# test_rbac.py
def test_admin_only_endpoint_success(client):
    # 1. Register dan Login sebagai Admin
    client.post("/auth/register", json={"username": "adminuser", "password": "adminpassword", "role": "admin"})
    login_res = client.post("/auth/login", data={"username": "adminuser", "password": "adminpassword"})
    token = login_res.json()["access_token"]
    
    # 2. Akses endpoint admin
    headers = {"Authorization": f"Bearer {token}"}
    response = client.delete("/admin/system-logs", headers=headers)
    assert response.status_code == 200 # Asumsi sukses mengembalikan 200

def test_admin_only_endpoint_access_denied(client):
    # 1. Register dan Login sebagai User biasa
    client.post("/auth/register", json={"username": "normaluser", "password": "userpassword", "role": "user"})
    login_res = client.post("/auth/login", data={"username": "normaluser", "password": "userpassword"})
    token = login_res.json()["access_token"]
    
    # 2. Coba akses endpoint admin
    headers = {"Authorization": f"Bearer {token}"}
    response = client.delete("/admin/system-logs", headers=headers)
    assert response.status_code == 403 # Harus ditolak dengan 403 Forbidden [cite: 96]

def test_unauthenticated_access_denied(client):
    # Coba akses tanpa header authorization
    response = client.delete("/admin/system-logs")
    assert response.status_code == 401 # Ditolak karena tidak ada token [cite: 103]