import pytest
from datetime import datetime
from app.schemas.optimization import OptimizationRequest, MaterialRequirement
from app.services.optimization.engine import run_optimization

def test_optimization_engine(client, db_session):
    # Setup dependencies
    supp1 = client.post("/api/v1/suppliers/", json={"name": "Supplier Cheap"}).json()["id"]
    supp2 = client.post("/api/v1/suppliers/", json={"name": "Supplier Expensive"}).json()["id"]
    supp3 = client.post("/api/v1/suppliers/", json={"name": "Supplier Incomplete"}).json()["id"]
    
    mat1 = client.post("/api/v1/materials/", json={"name": "Steel", "category": "Metals", "unit": "kg"}).json()["id"]
    
    fac1 = client.post("/api/v1/cost-factors/", json={"name": "Transport"}).json()["id"]
    fac2 = client.post("/api/v1/cost-factors/", json={"name": "Processing"}).json()["id"]
    
    # Supplier Cheap: Both factors, 10 + 20 + base 5.0
    client.post("/api/v1/pricing/", json={
        "supplier_id": supp1, "material_id": mat1, "factor_id": fac1, "value": 10.0, "unit_price": 5.0, "effective_date": datetime.now().isoformat()
    })
    client.post("/api/v1/pricing/", json={
        "supplier_id": supp1, "material_id": mat1, "factor_id": fac2, "value": 20.0, "unit_price": 5.0, "effective_date": datetime.now().isoformat()
    })
    
    # Supplier Expensive: Both factors, 30 + 40 + base 8.0
    client.post("/api/v1/pricing/", json={
        "supplier_id": supp2, "material_id": mat1, "factor_id": fac1, "value": 30.0, "unit_price": 8.0, "effective_date": datetime.now().isoformat()
    })
    client.post("/api/v1/pricing/", json={
        "supplier_id": supp2, "material_id": mat1, "factor_id": fac2, "value": 40.0, "unit_price": 8.0, "effective_date": datetime.now().isoformat()
    })
    
    # Supplier Incomplete: Only one factor
    client.post("/api/v1/pricing/", json={
        "supplier_id": supp3, "material_id": mat1, "factor_id": fac1, "value": 5.0, "unit_price": 2.0, "effective_date": datetime.now().isoformat()
    })
    
    # Test Optimization
    req = OptimizationRequest(requirements=[MaterialRequirement(material_id=mat1, quantity=100.0)])
    resp = run_optimization(db_session, req)
    
    assert resp.success is True
    assert len(resp.selections) == 1
    sel = resp.selections[0]
    
    # Supplier Cheap should be chosen
    assert sel.supplier_id == supp1
    # Total cost = 100 * 5.0 (base) + 10.0 (fac1) + 20.0 (fac2) = 500 + 30 = 530
    assert sel.total_material_cost == 530.0
    assert resp.total_aggregated_cost == 530.0
    
    # Test MOQ exclusion
    client.post("/api/v1/pricing/", json={
        "supplier_id": supp1, "material_id": mat1, "factor_id": fac1, "value": 10.0, "unit_price": 5.0, "minimum_order_quantity": 200.0, "effective_date": datetime.now().isoformat()
    })
    client.post("/api/v1/pricing/", json={
        "supplier_id": supp1, "material_id": mat1, "factor_id": fac2, "value": 20.0, "unit_price": 5.0, "minimum_order_quantity": 200.0, "effective_date": datetime.now().isoformat()
    })
    
    resp_moq = run_optimization(db_session, req)
    # Now Supplier Cheap is excluded due to MOQ > 100
    # Supplier Incomplete is excluded due to missing factor
    # Supplier Expensive is chosen
    assert resp_moq.success is True
    assert resp_moq.selections[0].supplier_id == supp2
