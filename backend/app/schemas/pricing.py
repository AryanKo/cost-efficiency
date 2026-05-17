from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict, Field

class PricingBase(BaseModel):
    supplier_id: int
    material_id: int
    factor_id: int
    value: float = Field(..., ge=0, description="Total factor value")
    
    unit_price: Optional[float] = Field(None, ge=0)
    currency: str = "USD"
    minimum_order_quantity: float = Field(1.0, gt=0)
    unit_type: Optional[str] = None
    
    effective_date: datetime

class PricingInput(PricingBase):
    is_historical_update: bool = False

class CurrentPricing(PricingBase):
    id: int
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)

class PricingHistory(BaseModel):
    id: int
    supplier_id: int
    material_id: int
    factor_id: int
    old_value: Optional[float] = None
    new_value: float
    old_unit_price: Optional[float] = None
    new_unit_price: Optional[float] = None
    currency: str = "USD"
    minimum_order_quantity: float = 1.0
    unit_type: Optional[str] = None
    effective_date: datetime
    changed_at: datetime
    
    model_config = ConfigDict(from_attributes=True)
