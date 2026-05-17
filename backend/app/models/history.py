from sqlalchemy import Column, Integer, String, DateTime, Float, ForeignKey
from sqlalchemy.sql import func
from app.core.database import Base

class PricingHistory(Base):
    __tablename__ = "pricing_history"

    id = Column(Integer, primary_key=True, index=True)
    supplier_id = Column(Integer, ForeignKey("suppliers.id", ondelete="CASCADE"), nullable=False, index=True)
    material_id = Column(Integer, ForeignKey("materials.id", ondelete="CASCADE"), nullable=False, index=True)
    factor_id = Column(Integer, ForeignKey("cost_factors.id", ondelete="CASCADE"), nullable=False, index=True)
    
    old_value = Column(Float, nullable=True)
    new_value = Column(Float, nullable=False)
    
    # Quantity-aware fields for history
    old_unit_price = Column(Float, nullable=True)
    new_unit_price = Column(Float, nullable=True)
    currency = Column(String, default="USD", nullable=False)
    minimum_order_quantity = Column(Float, default=1.0, nullable=False)
    unit_type = Column(String, nullable=True)
    
    effective_date = Column(DateTime(timezone=True), nullable=False)
    changed_at = Column(DateTime(timezone=True), server_default=func.now())
