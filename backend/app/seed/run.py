"""
Seed runner: populates database with realistic engineering data.

Usage:
  cd backend
  python -m app.seed.run
"""
from datetime import datetime, timedelta
from sqlalchemy.orm import Session

from app.core.database import SessionLocal, engine, Base
from app.models.supplier import Supplier
from app.models.material import Material
from app.models.cost_factor import CostFactor
from app.models.pricing import CurrentPricing
from app.models.history import PricingHistory
from app.seed.suppliers import SUPPLIERS
from app.seed.materials import MATERIALS
from app.seed.pricing import COST_FACTORS, PRICING


def seed_database():
    db: Session = SessionLocal()
    try:
        # Check if already seeded
        if db.query(Supplier).count() > 0:
            print("Database already has data. Skipping seed.")
            return

        print("Seeding suppliers...")
        supplier_ids = []
        now = datetime.now()
        for s in SUPPLIERS:
            obj = Supplier(created_at=now, **s)
            db.add(obj)
            db.flush()
            supplier_ids.append(obj.id)

        print("Seeding materials...")
        material_ids = []
        for m in MATERIALS:
            obj = Material(created_at=now, **m)
            db.add(obj)
            db.flush()
            material_ids.append(obj.id)

        print("Seeding cost factors...")
        factor_ids = []
        for f in COST_FACTORS:
            obj = CostFactor(created_at=now, **f)
            db.add(obj)
            db.flush()
            factor_ids.append(obj.id)

        print("Seeding pricing...")
        base_date = datetime.now() - timedelta(days=30)
        for supp_idx, mat_idx, fac_idx, value, unit_price in PRICING:
            pricing = CurrentPricing(
                supplier_id=supplier_ids[supp_idx],
                material_id=material_ids[mat_idx],
                factor_id=factor_ids[fac_idx],
                value=value,
                unit_price=unit_price,
                currency="USD",
                minimum_order_quantity=1.0,
                effective_date=base_date,
                updated_at=now,
            )
            db.add(pricing)

        # Also create some historical records for analytics testing
        print("Seeding pricing history...")
        for i, (supp_idx, mat_idx, fac_idx, value, unit_price) in enumerate(PRICING[:10]):
            # Simulate a price change 60 days ago
            old_value = value * 0.9  # 10% lower previously
            history = PricingHistory(
                supplier_id=supplier_ids[supp_idx],
                material_id=material_ids[mat_idx],
                factor_id=factor_ids[fac_idx],
                old_value=old_value,
                new_value=value,
                old_unit_price=unit_price * 0.95,
                new_unit_price=unit_price,
                currency="USD",
                minimum_order_quantity=1.0,
                effective_date=base_date - timedelta(days=60),
                changed_at=base_date - timedelta(days=60),
            )
            db.add(history)

        db.commit()
        print(f"Seed complete: {len(SUPPLIERS)} suppliers, {len(MATERIALS)} materials, "
              f"{len(COST_FACTORS)} factors, {len(PRICING)} pricing records.")

    except Exception as e:
        db.rollback()
        print(f"Seed failed: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()
