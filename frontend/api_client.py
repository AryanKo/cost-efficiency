import os
import requests
from typing import Dict, List, Any, Optional

BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000/api/v1")

class APIClient:
    def __init__(self):
        self.base_url = BACKEND_URL

    def _get(self, endpoint: str) -> Any:
        response = requests.get(f"{self.base_url}{endpoint}")
        response.raise_for_status()
        return response.json()

    def _post(self, endpoint: str, data: Dict) -> Any:
        response = requests.post(f"{self.base_url}{endpoint}", json=data)
        response.raise_for_status()
        return response.json()

    def _put(self, endpoint: str, data: Dict) -> Any:
        response = requests.put(f"{self.base_url}{endpoint}", json=data)
        response.raise_for_status()
        return response.json()

    def _delete(self, endpoint: str) -> Any:
        response = requests.delete(f"{self.base_url}{endpoint}")
        response.raise_for_status()
        return response.json()

    # --- Suppliers ---
    def get_suppliers(self) -> List[Dict]:
        return self._get("/suppliers/")

    def create_supplier(self, data: Dict) -> Dict:
        return self._post("/suppliers/", data)

    # --- Materials ---
    def get_materials(self) -> List[Dict]:
        return self._get("/materials/")

    def create_material(self, data: Dict) -> Dict:
        return self._post("/materials/", data)

    # --- Cost Factors ---
    def get_cost_factors(self) -> List[Dict]:
        return self._get("/cost-factors/")

    def create_cost_factor(self, data: Dict) -> Dict:
        return self._post("/cost-factors/", data)

    # --- Pricing ---
    def get_current_pricing(self) -> List[Dict]:
        return self._get("/pricing/current")
        
    def get_pricing_history(self) -> List[Dict]:
        return self._get("/pricing/history")

    def set_pricing(self, data: Dict) -> Dict:
        return self._post("/pricing/", data)

    # --- Optimization ---
    def run_optimization(self, requirements: List[Dict]) -> Dict:
        return self._post("/optimization/", {"requirements": requirements})

    # --- Analytics ---
    def get_price_trends(self, params: Optional[Dict] = None) -> List[Dict]:
        query = ""
        if params:
            filtered = {k: v for k, v in params.items() if v is not None}
            if filtered:
                query = "?" + "&".join(f"{k}={v}" for k, v in filtered.items())
        return self._get(f"/analytics/trends{query}")

    def get_supplier_comparison(self, material_id: Optional[int] = None) -> List[Dict]:
        query = f"?material_id={material_id}" if material_id else ""
        return self._get(f"/analytics/supplier-comparison{query}")

api_client = APIClient()
