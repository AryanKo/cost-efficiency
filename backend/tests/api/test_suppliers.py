def test_create_supplier(client):
    response = client.post(
        "/api/v1/suppliers/",
        json={"name": "Supplier A", "location": "New York", "notes": "Test"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Supplier A"
    assert "id" in data

def test_read_suppliers(client):
    client.post("/api/v1/suppliers/", json={"name": "Supplier B"})
    response = client.get("/api/v1/suppliers/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 1
    assert any(s["name"] == "Supplier B" for s in data)

def test_update_supplier(client):
    resp = client.post("/api/v1/suppliers/", json={"name": "Supplier C"})
    supplier_id = resp.json()["id"]
    
    update_resp = client.put(f"/api/v1/suppliers/{supplier_id}", json={"name": "Supplier C Updated"})
    assert update_resp.status_code == 200
    assert update_resp.json()["name"] == "Supplier C Updated"

def test_delete_supplier(client):
    resp = client.post("/api/v1/suppliers/", json={"name": "Supplier D"})
    supplier_id = resp.json()["id"]
    
    del_resp = client.delete(f"/api/v1/suppliers/{supplier_id}")
    assert del_resp.status_code == 200
    
    get_resp = client.get(f"/api/v1/suppliers/{supplier_id}")
    assert get_resp.status_code == 404
