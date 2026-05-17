from typing import List
from sqlalchemy.orm import Session

from app.models.pricing import CurrentPricing
from app.models.cost_factor import CostFactor
from app.schemas.optimization import OptimizationRequest, OptimizationResponse
from app.services.optimization.combinatorics import calculate_cheapest_suppliers

def run_optimization(db: Session, request: OptimizationRequest) -> OptimizationResponse:
    # 1. Fetch all factor IDs to determine required factors
    all_factors = db.query(CostFactor).all()
    all_factor_ids = {f.id for f in all_factors}
    
    # 2. Fetch all current pricing records for required materials
    material_ids = [req.material_id for req in request.requirements]
    pricing_records = db.query(CurrentPricing).filter(
        CurrentPricing.material_id.in_(material_ids)
    ).all()
    
    # 3. Calculate cheapest suppliers
    selections = calculate_cheapest_suppliers(
        db=db,
        requirements=request.requirements,
        pricing_records=pricing_records,
        all_factor_ids=all_factor_ids
    )
    
    # 4. Check for missing constraints / unfulfilled materials
    missing_materials = []
    for req in request.requirements:
        if req.material_id not in selections:
            missing_materials.append(f"Material ID {req.material_id}")
            
    if missing_materials:
        return OptimizationResponse(
            success=False,
            message="No valid supplier combination exists for all required materials.",
            total_aggregated_cost=0.0,
            selections=[],
            missing_constraints=[
                f"Missing valid suppliers for: {', '.join(missing_materials)}. "
                "Ensure suppliers meet minimum order quantities and provide all required cost factors."
            ]
        )
        
    # 5. Compile final response
    total_cost = sum(sel.total_material_cost for sel in selections.values())
    
    return OptimizationResponse(
        success=True,
        message="Optimal supplier combination found.",
        total_aggregated_cost=total_cost,
        selections=list(selections.values())
    )
