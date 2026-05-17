from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.core.database import get_db
from app.schemas.cost_factor import CostFactor, CostFactorCreate, CostFactorUpdate
from app.crud import cost_factor as crud_cost_factor

router = APIRouter()

@router.post("/", response_model=CostFactor)
def create_cost_factor(factor: CostFactorCreate, db: Session = Depends(get_db)):
    try:
        return crud_cost_factor.create_cost_factor(db=db, factor=factor)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Cost factor with this name already exists")

@router.get("/", response_model=List[CostFactor])
def read_cost_factors(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_cost_factor.get_cost_factors(db, skip=skip, limit=limit)

@router.get("/{factor_id}", response_model=CostFactor)
def read_cost_factor(factor_id: int, db: Session = Depends(get_db)):
    db_factor = crud_cost_factor.get_cost_factor(db, factor_id=factor_id)
    if db_factor is None:
        raise HTTPException(status_code=404, detail="Cost factor not found")
    return db_factor

@router.put("/{factor_id}", response_model=CostFactor)
def update_cost_factor(factor_id: int, factor: CostFactorUpdate, db: Session = Depends(get_db)):
    try:
        db_factor = crud_cost_factor.update_cost_factor(db, factor_id=factor_id, factor=factor)
        if db_factor is None:
            raise HTTPException(status_code=404, detail="Cost factor not found")
        return db_factor
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Cost factor with this name already exists")

@router.delete("/{factor_id}", response_model=CostFactor)
def delete_cost_factor(factor_id: int, db: Session = Depends(get_db)):
    db_factor = crud_cost_factor.delete_cost_factor(db, factor_id=factor_id)
    if db_factor is None:
        raise HTTPException(status_code=404, detail="Cost factor not found")
    return db_factor
