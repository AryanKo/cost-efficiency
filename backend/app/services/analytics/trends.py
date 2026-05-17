from typing import List, Optional, Dict, Any
from datetime import datetime
from sqlalchemy.orm import Session
from sqlalchemy import func as sa_func

from app.models.history import PricingHistory
from app.models.pricing import CurrentPricing
from app.models.supplier import Supplier
from app.models.material import Material
from app.models.cost_factor import CostFactor


def get_price_trends(
    db: Session,
    supplier_id: Optional[int] = None,
    material_id: Optional[int] = None,
    factor_id: Optional[int] = None,
    date_from: Optional[datetime] = None,
    date_to: Optional[datetime] = None,
) -> List[Dict[str, Any]]:
    """
    Retrieve historical pricing trends from the pricing_history table.
    Returns a list of dicts with supplier_name, material_name, factor_name, changed_at, new_value.
    """
    query = (
        db.query(
            PricingHistory.changed_at,
            PricingHistory.new_value,
            PricingHistory.old_value,
            Supplier.name.label("supplier_name"),
            Material.name.label("material_name"),
            CostFactor.name.label("factor_name"),
        )
        .join(Supplier, Supplier.id == PricingHistory.supplier_id)
        .join(Material, Material.id == PricingHistory.material_id)
        .join(CostFactor, CostFactor.id == PricingHistory.factor_id)
    )

    if supplier_id:
        query = query.filter(PricingHistory.supplier_id == supplier_id)
    if material_id:
        query = query.filter(PricingHistory.material_id == material_id)
    if factor_id:
        query = query.filter(PricingHistory.factor_id == factor_id)
    if date_from:
        query = query.filter(PricingHistory.changed_at >= date_from)
    if date_to:
        query = query.filter(PricingHistory.changed_at <= date_to)

    query = query.order_by(PricingHistory.changed_at.asc())
    results = query.all()

    return [
        {
            "changed_at": str(r.changed_at),
            "value": r.new_value,
            "old_value": r.old_value,
            "supplier_name": r.supplier_name,
            "material_name": r.material_name,
            "factor_name": r.factor_name,
        }
        for r in results
    ]


def get_supplier_comparison(
    db: Session,
    material_id: Optional[int] = None,
) -> List[Dict[str, Any]]:
    """
    Compare suppliers by total factor cost for each material using current_pricing.
    Groups by supplier and material, sums factor values.
    """
    query = (
        db.query(
            CurrentPricing.supplier_id,
            Supplier.name.label("supplier_name"),
            CurrentPricing.material_id,
            Material.name.label("material_name"),
            sa_func.sum(CurrentPricing.value).label("total_factor_cost"),
            sa_func.count(CurrentPricing.factor_id).label("factor_count"),
        )
        .join(Supplier, Supplier.id == CurrentPricing.supplier_id)
        .join(Material, Material.id == CurrentPricing.material_id)
    )

    if material_id:
        query = query.filter(CurrentPricing.material_id == material_id)

    query = query.group_by(
        CurrentPricing.supplier_id,
        Supplier.name,
        CurrentPricing.material_id,
        Material.name,
    )

    results = query.all()

    return [
        {
            "supplier_id": r.supplier_id,
            "supplier_name": r.supplier_name,
            "material_id": r.material_id,
            "material_name": r.material_name,
            "total_factor_cost": float(r.total_factor_cost),
            "factor_count": r.factor_count,
        }
        for r in results
    ]
