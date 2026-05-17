from sqlalchemy import Column, Integer, String, DateTime, Float, ForeignKey, UniqueConstraint
from sqlalchemy.sql import func
from app.core.database import Base

class CurrentPricing(Base):
    __tablename__ = "current_pricing"

    id = Column(Integer, primary_key=True, index=True)
    supplier_id = Column(Integer, ForeignKey("suppliers.id", ondelete="CASCADE"), nullable=False, index=True)
    material_id = Column(Integer, ForeignKey("materials.id", ondelete="CASCADE"), nullable=False, index=True)
    factor_id = Column(Integer, ForeignKey("cost_factors.id", ondelete="CASCADE"), nullable=False, index=True)
    
    value = Column(Float, nullable=False) # Total factor value
    
    # Quantity-aware fields
    unit_price = Column(Float, nullable=True) # Optional base unit price
    currency = Column(String, default="USD", nullable=False)
    minimum_order_quantity = Column(Float, default=1.0, nullable=False)
    unit_type = Column(String, nullable=True) # e.g. kg, ton
    
    effective_date = Column(DateTime(timezone=True), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Ensure one active price per supplier/material/factor combination
    __table_args__ = (
        UniqueConstraint('supplier_id', 'material_id', 'factor_id', name='uix_supplier_material_factor'),
    )
