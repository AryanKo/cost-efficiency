from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict

class CostFactorBase(BaseModel):
    name: str
    description: Optional[str] = None

class CostFactorCreate(CostFactorBase):
    pass

class CostFactorUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None

class CostFactor(CostFactorBase):
    id: int
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)
