import pytest
from datetime import datetime
from app.schemas.pricing import PricingInput

def test_set_pricing_overwrite(client):
    # Setup dependencies
    supp_resp = client.post("/api/v1/suppliers/", json={"name": "Supplier X"})
    supp_id = supp_resp.json()["id"]
    
    mat_resp = client.post("/api/v1/materials/", json={"name": "Steel", "category": "Metals", "unit": "kg"})
    mat_id = mat_resp.json()["id"]
    
    fac_resp = client.post("/api/v1/cost-factors/", json={"name": "Logistics"})
    fac_id = fac_resp.json()["id"]
    
    # Set initial pricing (not historical)
    pricing_data = {
        "supplier_id": supp_id,
        "material_id": mat_id,
        "factor_id": fac_id,
        "value": 100.5,
        "unit_price": 10.0,
        "effective_date": datetime.now().isoformat(),
        "is_historical_update": False
    }
    
    resp1 = client.post("/api/v1/pricing/", json=pricing_data)
    assert resp1.status_code == 200
    assert resp1.json()["value"] == 100.5
    
    # Get history, should be empty (since is_historical_update is False)
    hist_resp1 = client.get("/api/v1/pricing/history")
    assert len(hist_resp1.json()) == 0
    
    # Overwrite pricing
    pricing_data["value"] = 120.0
    resp2 = client.post("/api/v1/pricing/", json=pricing_data)
    assert resp2.status_code == 200
    assert resp2.json()["value"] == 120.0
    
    # Get history, should STILL be empty
    hist_resp2 = client.get("/api/v1/pricing/history")
    assert len(hist_resp2.json()) == 0
    
    # Historical update
    pricing_data["value"] = 150.0
    pricing_data["is_historical_update"] = True
    resp3 = client.post("/api/v1/pricing/", json=pricing_data)
    assert resp3.status_code == 200
    
    # Get history, should now have 1 record logging the transition 120 -> 150
    hist_resp3 = client.get("/api/v1/pricing/history")
    history_data = hist_resp3.json()
    assert len(history_data) == 1
    assert history_data[0]["old_value"] == 120.0
    assert history_data[0]["new_value"] == 150.0
