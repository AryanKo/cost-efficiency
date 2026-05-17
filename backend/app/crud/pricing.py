from sqlalchemy.orm import Session
from app.models.pricing import CurrentPricing
from app.models.history import PricingHistory
from app.schemas.pricing import PricingInput

def get_current_pricing(db: Session, skip: int = 0, limit: int = 100):
    return db.query(CurrentPricing).offset(skip).limit(limit).all()

def get_pricing_history(db: Session, skip: int = 0, limit: int = 100):
    return db.query(PricingHistory).order_by(PricingHistory.changed_at.desc()).offset(skip).limit(limit).all()

def set_pricing(db: Session, pricing: PricingInput):
    # Check if a current pricing record exists for this combination
    current = db.query(CurrentPricing).filter(
        CurrentPricing.supplier_id == pricing.supplier_id,
        CurrentPricing.material_id == pricing.material_id,
        CurrentPricing.factor_id == pricing.factor_id
    ).first()

    if current:
        if pricing.is_historical_update:
            # Create a history record before updating
            history = PricingHistory(
                supplier_id=pricing.supplier_id,
                material_id=pricing.material_id,
                factor_id=pricing.factor_id,
                old_value=current.value,
                new_value=pricing.value,
                old_unit_price=current.unit_price,
                new_unit_price=pricing.unit_price,
                currency=pricing.currency,
                minimum_order_quantity=pricing.minimum_order_quantity,
                unit_type=pricing.unit_type,
                effective_date=pricing.effective_date
            )
            db.add(history)

        # Overwrite current pricing
        current.value = pricing.value
        current.unit_price = pricing.unit_price
        current.currency = pricing.currency
        current.minimum_order_quantity = pricing.minimum_order_quantity
        current.unit_type = pricing.unit_type
        current.effective_date = pricing.effective_date
        db.commit()
        db.refresh(current)
        return current
    else:
        # No existing record, create new
        new_pricing = CurrentPricing(
            supplier_id=pricing.supplier_id,
            material_id=pricing.material_id,
            factor_id=pricing.factor_id,
            value=pricing.value,
            unit_price=pricing.unit_price,
            currency=pricing.currency,
            minimum_order_quantity=pricing.minimum_order_quantity,
            unit_type=pricing.unit_type,
            effective_date=pricing.effective_date
        )
        db.add(new_pricing)
        
        if pricing.is_historical_update:
            history = PricingHistory(
                supplier_id=pricing.supplier_id,
                material_id=pricing.material_id,
                factor_id=pricing.factor_id,
                old_value=None,
                new_value=pricing.value,
                old_unit_price=None,
                new_unit_price=pricing.unit_price,
                currency=pricing.currency,
                minimum_order_quantity=pricing.minimum_order_quantity,
                unit_type=pricing.unit_type,
                effective_date=pricing.effective_date
            )
            db.add(history)
            
        db.commit()
        db.refresh(new_pricing)
        return new_pricing
