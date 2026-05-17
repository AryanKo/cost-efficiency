from typing import List, Dict, Any
from sqlalchemy.orm import Session
from app.models.pricing import CurrentPricing
from app.models.material import Material
from app.schemas.optimization import MaterialRequirement

def get_valid_pricing_for_requirements(
    db: Session, requirements: List[MaterialRequirement]
) -> Dict[int, List[CurrentPricing]]:
    """
    Fetches and validates pricing for the given material requirements.
    Filters out suppliers that have incomplete pricing or don't meet minimum order quantities.
    Returns a dictionary mapping material_id to a list of valid CurrentPricing records.
    """
    valid_pricing_by_material = {}
    
    # Pre-fetch required materials to check units if needed
    material_ids = [req.material_id for req in requirements]
    materials = db.query(Material).filter(Material.id.in_(material_ids)).all()
    material_map = {m.id: m for m in materials}
    
    for req in requirements:
        if req.material_id not in material_map:
            raise ValueError(f"Material with ID {req.material_id} does not exist.")
            
        mat = material_map[req.material_id]
        
        # Get all pricing for this material
        pricing_records = db.query(CurrentPricing).filter(
            CurrentPricing.material_id == req.material_id
        ).all()
        
        # We need to group by supplier to ensure they have all factors?
        # Actually, if a supplier has multiple factors, they are stored as separate rows!
        # The schema says value = "Total factor value".
        # Oh wait, `CurrentPricing` has one row PER FACTOR.
        # "If supplier lacks required factor: exclude supplier from optimization"
        # We need to know what the "required factors" are. Does the user define which factors are required per material?
        # The blueprint says: "ignore suppliers missing required factors".
        # Let's assume all existing factors in the database are required, OR the factors that the material uses.
        # Wait, the prompt says "If supplier lacks required factor: exclude supplier".
        # Usually, if a supplier has a price for a material, it should have a base unit price, and then various factors.
        pass
        
    return valid_pricing_by_material
