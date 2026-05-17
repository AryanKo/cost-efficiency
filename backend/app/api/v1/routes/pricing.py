from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.core.database import get_db
from app.schemas.pricing import PricingInput, CurrentPricing, PricingHistory
from app.crud import pricing as crud_pricing

router = APIRouter()

@router.post("/", response_model=CurrentPricing)
def set_pricing(pricing: PricingInput, db: Session = Depends(get_db)):
    try:
        return crud_pricing.set_pricing(db=db, pricing=pricing)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Invalid pricing data. Check that supplier, material, and factor IDs exist.")

@router.get("/current", response_model=List[CurrentPricing])
def read_current_pricing(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_pricing.get_current_pricing(db, skip=skip, limit=limit)

@router.get("/history", response_model=List[PricingHistory])
def read_pricing_history(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_pricing.get_pricing_history(db, skip=skip, limit=limit)
