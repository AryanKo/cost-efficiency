from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.optimization import OptimizationRequest, OptimizationResponse
from app.services.optimization.engine import run_optimization

router = APIRouter()

@router.post("/", response_model=OptimizationResponse)
def optimize_materials(request: OptimizationRequest, db: Session = Depends(get_db)):
    return run_optimization(db=db, request=request)
