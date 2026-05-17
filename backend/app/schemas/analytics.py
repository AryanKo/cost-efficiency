from typing import List, Optional
from datetime import datetime
from pydantic import BaseModel

class AnalyticsFilter(BaseModel):
    supplier_id: Optional[int] = None
    material_id: Optional[int] = None
    factor_id: Optional[int] = None
    date_from: Optional[datetime] = None
    date_to: Optional[datetime] = None

class PriceTrendPoint(BaseModel):
    changed_at: str
    value: float
    supplier_name: str
    material_name: str
    factor_name: str

class SupplierComparisonEntry(BaseModel):
    supplier_id: int
    supplier_name: str
    material_id: int
    material_name: str
    total_factor_cost: float
    factor_count: int
