from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict

class SupplierBase(BaseModel):
    name: str
    location: Optional[str] = None
    notes: Optional[str] = None

class SupplierCreate(SupplierBase):
    pass

class SupplierUpdate(BaseModel):
    name: Optional[str] = None
    location: Optional[str] = None
    notes: Optional[str] = None

class Supplier(SupplierBase):
    id: int
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)
