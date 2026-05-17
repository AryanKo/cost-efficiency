from sqlalchemy.orm import Session
from app.models.cost_factor import CostFactor
from app.schemas.cost_factor import CostFactorCreate, CostFactorUpdate

def get_cost_factor(db: Session, factor_id: int):
    return db.query(CostFactor).filter(CostFactor.id == factor_id).first()

def get_cost_factors(db: Session, skip: int = 0, limit: int = 100):
    return db.query(CostFactor).offset(skip).limit(limit).all()

def create_cost_factor(db: Session, factor: CostFactorCreate):
    db_factor = CostFactor(**factor.model_dump())
    db.add(db_factor)
    db.commit()
    db.refresh(db_factor)
    return db_factor

def update_cost_factor(db: Session, factor_id: int, factor: CostFactorUpdate):
    db_factor = get_cost_factor(db, factor_id)
    if db_factor:
        update_data = factor.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_factor, key, value)
        db.commit()
        db.refresh(db_factor)
    return db_factor

def delete_cost_factor(db: Session, factor_id: int):
    db_factor = get_cost_factor(db, factor_id)
    if db_factor:
        db.delete(db_factor)
        db.commit()
    return db_factor
