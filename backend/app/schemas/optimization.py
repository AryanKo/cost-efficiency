from typing import List, Dict, Optional
from pydantic import BaseModel

class MaterialRequirement(BaseModel):
    material_id: int
    quantity: float

class OptimizationRequest(BaseModel):
    requirements: List[MaterialRequirement]

class SupplierSelection(BaseModel):
    material_id: int
    supplier_id: int
    unit_price: Optional[float]
    quantity: float
    total_material_cost: float
    factors_breakdown: Dict[str, float]

class OptimizationResponse(BaseModel):
    success: bool
    message: str
    total_aggregated_cost: float
    selections: List[SupplierSelection]
    missing_constraints: Optional[List[str]] = None
