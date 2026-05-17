from typing import List, Dict, Set
from collections import defaultdict

from sqlalchemy.orm import Session
from app.models.pricing import CurrentPricing
from app.models.cost_factor import CostFactor
from app.schemas.optimization import MaterialRequirement, SupplierSelection

def calculate_cheapest_suppliers(
    db: Session, 
    requirements: List[MaterialRequirement],
    pricing_records: List[CurrentPricing],
    all_factor_ids: Set[int]
) -> Dict[int, SupplierSelection]:
    """
    Finds the cheapest valid supplier for each material requirement.
    """
    # Group by material -> supplier -> factors
    # dict: material_id -> { supplier_id -> [CurrentPricing] }
    mat_supp_prices = defaultdict(lambda: defaultdict(list))
    
    for p in pricing_records:
        mat_supp_prices[p.material_id][p.supplier_id].append(p)
        
    req_map = {r.material_id: r.quantity for r in requirements}
    
    selections = {}
    
    for mat_id, quantity in req_map.items():
        best_supplier = None
        lowest_cost = float('inf')
        best_selection_details = None
        
        suppliers = mat_supp_prices.get(mat_id, {})
        for supp_id, factors in suppliers.items():
            # Check MOQ using the first factor record (since MOQ is stored redundantly on each row)
            if not factors:
                continue
                
            base_record = factors[0]
            if base_record.minimum_order_quantity > quantity:
                continue # Does not meet MOQ
                
            # Check if supplier has all required factors
            supplier_factor_ids = {f.factor_id for f in factors}
            if not all_factor_ids.issubset(supplier_factor_ids):
                continue # Incomplete supplier
                
            # Calculate cost
            unit_price = base_record.unit_price or 0.0
            base_cost = unit_price * quantity
            
            factors_breakdown = {}
            total_factor_cost = 0.0
            for f in factors:
                # Assuming factor value is a fixed additional cost (e.g., transport fee) 
                # If it should be per-unit, it would be f.value * quantity. 
                # The schema comment said "Total factor value", so we assume it's fixed.
                # Actually, in materials engineering, some factors are per unit (like processing cost per kg). 
                # To be safe and purely deterministic, we just sum `f.value` as a total cost.
                factors_breakdown[str(f.factor_id)] = f.value
                total_factor_cost += f.value
                
            total_cost = base_cost + total_factor_cost
            
            if total_cost < lowest_cost:
                lowest_cost = total_cost
                best_supplier = supp_id
                best_selection_details = SupplierSelection(
                    material_id=mat_id,
                    supplier_id=supp_id,
                    unit_price=base_record.unit_price,
                    quantity=quantity,
                    total_material_cost=total_cost,
                    factors_breakdown=factors_breakdown
                )
                
        if best_selection_details:
            selections[mat_id] = best_selection_details
            
    return selections
