from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict

class MaterialBase(BaseModel):
    name: str
    category: str
    unit: str
    description: Optional[str] = None

class MaterialCreate(MaterialBase):
    pass

class MaterialUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    unit: Optional[str] = None
    description: Optional[str] = None

class Material(MaterialBase):
    id: int
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)
