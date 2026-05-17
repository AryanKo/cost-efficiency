from typing import List, Optional
from datetime import datetime
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services.analytics.trends import get_price_trends, get_supplier_comparison

router = APIRouter()


@router.get("/trends")
def read_price_trends(
    supplier_id: Optional[int] = Query(None),
    material_id: Optional[int] = Query(None),
    factor_id: Optional[int] = Query(None),
    date_from: Optional[datetime] = Query(None),
    date_to: Optional[datetime] = Query(None),
    db: Session = Depends(get_db),
):
    """
    Retrieve historical pricing trends with optional filtering.
    """
    return get_price_trends(
        db,
        supplier_id=supplier_id,
        material_id=material_id,
        factor_id=factor_id,
        date_from=date_from,
        date_to=date_to,
    )


@router.get("/supplier-comparison")
def read_supplier_comparison(
    material_id: Optional[int] = Query(None),
    db: Session = Depends(get_db),
):
    """
    Compare suppliers by total factor cost, optionally filtered by material.
    """
    return get_supplier_comparison(db, material_id=material_id)
