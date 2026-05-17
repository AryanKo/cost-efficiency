from fastapi import APIRouter

from app.api.v1.routes import suppliers, materials, cost_factors, pricing, optimization, analytics

api_router = APIRouter()

api_router.include_router(suppliers.router, prefix="/suppliers", tags=["suppliers"])
api_router.include_router(materials.router, prefix="/materials", tags=["materials"])
api_router.include_router(cost_factors.router, prefix="/cost-factors", tags=["cost_factors"])
api_router.include_router(pricing.router, prefix="/pricing", tags=["pricing"])
api_router.include_router(optimization.router, prefix="/optimization", tags=["optimization"])
api_router.include_router(analytics.router, prefix="/analytics", tags=["analytics"])
