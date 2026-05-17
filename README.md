# Materials Procurement Optimization MVP

## Project Overview
An engineering decision-support system for supplier and material procurement optimization. Computes deterministic optimal supplier combinations for required engineering materials based on dynamic cost factors, minimum order quantities, and historical pricing trends.

**Not**: ecommerce, ERP, AI/LLM platform, forecasting, or multi-user SaaS.

## Architecture
- **Backend**: FastAPI + SQLAlchemy + Pydantic (Python 3.12)
- **Database**: PostgreSQL via Alembic migrations
- **Frontend**: Streamlit (7 pages, multipage architecture)
- **Infrastructure**: Docker & Docker Compose
- **CI/CD**: GitHub Actions (lint → test → Docker build)

## Development Status
All 8 phases are **COMPLETE**:

| Phase | Status | Details |
|-------|--------|---------|
| 1. Database & Infrastructure | ✅ | SQLAlchemy models, Alembic migrations, Docker Compose with persistent volumes |
| 2. CRUD & API Routes | ✅ | Versioned REST API at `/api/v1/*`, Pydantic validation |
| 3. Pricing System | ✅ | Current/historical pricing separation, overwrite vs append logic |
| 4. Optimization Engine | ✅ | Deterministic supplier selection, MOQ filtering, incomplete supplier exclusion |
| 5. Streamlit UI | ✅ | 7 pages: Dashboard, Suppliers, Materials, Cost Factors, Pricing, Optimization, Analytics |
| 6. Analytics | ✅ | Price trend retrieval, supplier comparison aggregation, Plotly charts |
| 7. Seed Data | ✅ | 8 suppliers, 8 materials, 5 cost factors, 65 pricing records |
| 8. CI/CD | ✅ | GitHub Actions: ruff + black lint, pytest, Docker build verification |

## Architectural Constraints (DO NOT VIOLATE)
1. **Deterministic Optimization**: No AI, ML, or probabilistic models. Only mathematical aggregation + combinatorial comparison.
2. **UI Isolation**: Streamlit frontend **NEVER** accesses PostgreSQL directly. All interactions go through `api_client.py` → FastAPI backend.
3. **Pricing/History Separation**: `current_pricing` table = active values for optimization. `pricing_history` table = immutable audit log.
4. **Quantity-Aware Logic**: MOQ and unit prices enforced. Optimization drops suppliers if requirement < MOQ.
5. **Incomplete Supplier Exclusion**: Optimization drops suppliers missing any required cost factor.

## Project Structure
```
Materials/
├── .env.example
├── .gitignore
├── docker-compose.yml
├── README.md
├── project-blueprint.md
├── .github/workflows/ci.yml
├── backend/
│   ├── .env
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── pytest.ini
│   ├── alembic.ini
│   ├── alembic/
│   │   ├── env.py
│   │   └── versions/
│   ├── app/
│   │   ├── main.py
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   ├── database.py
│   │   │   ├── logging.py
│   │   │   └── security.py
│   │   ├── models/
│   │   │   ├── supplier.py
│   │   │   ├── material.py
│   │   │   ├── cost_factor.py
│   │   │   ├── pricing.py        # CurrentPricing
│   │   │   └── history.py        # PricingHistory
│   │   ├── schemas/
│   │   │   ├── supplier.py
│   │   │   ├── material.py
│   │   │   ├── cost_factor.py
│   │   │   ├── pricing.py
│   │   │   ├── optimization.py
│   │   │   └── analytics.py
│   │   ├── crud/
│   │   │   ├── supplier.py
│   │   │   ├── material.py
│   │   │   ├── cost_factor.py
│   │   │   └── pricing.py
│   │   ├── api/v1/
│   │   │   ├── api.py             # Router aggregator
│   │   │   └── routes/
│   │   │       ├── suppliers.py
│   │   │       ├── materials.py
│   │   │       ├── cost_factors.py
│   │   │       ├── pricing.py
│   │   │       ├── optimization.py
│   │   │       └── analytics.py
│   │   ├── services/
│   │   │   ├── optimization/
│   │   │   │   ├── engine.py       # Orchestration
│   │   │   │   ├── combinatorics.py # Supplier-material comparison
│   │   │   │   └── validators.py
│   │   │   └── analytics/
│   │   │       └── trends.py
│   │   └── seed/
│   │       ├── suppliers.py
│   │       ├── materials.py
│   │       ├── pricing.py
│   │       └── run.py
│   └── tests/
│       ├── conftest.py
│       ├── api/
│       │   ├── test_suppliers.py
│       │   └── test_pricing.py
│       └── services/
│           └── test_optimization.py
└── frontend/
    ├── Dockerfile
    ├── requirements.txt
    ├── api_client.py
    ├── app.py
    └── pages/
        ├── 0_Dashboard.py
        ├── 1_Suppliers.py
        ├── 2_Materials.py
        ├── 3_Cost_Factors.py
        ├── 4_Pricing.py
        ├── 5_Optimization.py
        └── 6_Analytics.py
```

## API Endpoints
All routes under `/api/v1/`:

| Endpoint | Methods | Description |
|----------|---------|-------------|
| `/suppliers/` | GET, POST | List/create suppliers |
| `/suppliers/{id}` | GET, PUT, DELETE | Read/update/delete supplier |
| `/materials/` | GET, POST | List/create materials |
| `/materials/{id}` | GET, PUT, DELETE | Read/update/delete material |
| `/cost-factors/` | GET, POST | List/create cost factors |
| `/cost-factors/{id}` | GET, PUT, DELETE | Read/update/delete factor |
| `/pricing/` | POST | Set pricing (with `is_historical_update` flag) |
| `/pricing/current` | GET | List current active pricing |
| `/pricing/history` | GET | List historical pricing records |
| `/optimization/` | POST | Run deterministic optimization |
| `/analytics/trends` | GET | Historical price trends (filterable) |
| `/analytics/supplier-comparison` | GET | Supplier cost comparison |
| `/health` | GET | Health check |

## How to Run

### Using Docker (Recommended)
```bash
docker-compose up --build
```
- Frontend: http://localhost:8501
- Backend API docs: http://localhost:8000/docs

### Local Development (Without Docker)
1. Start PostgreSQL (or use SQLite for dev: set `DATABASE_URL=sqlite:///./test.db` in `backend/.env`)
2. Backend:
   ```bash
   cd backend
   python -m venv venv
   venv\Scripts\activate        # Windows
   pip install -r requirements.txt
   alembic upgrade head
   python -m app.seed.run       # Optional: load sample data
   uvicorn app.main:app --reload
   ```
3. Frontend:
   ```bash
   cd frontend
   pip install -r requirements.txt
   streamlit run app.py
   ```

## Testing
```bash
cd backend
pytest tests/ -v
```
6 tests covering: supplier CRUD, pricing overwrite/history logic, and optimization engine determinism (MOQ filtering, incomplete supplier exclusion, cost minimization).

## Database Schema
- **suppliers**: id, name, location, notes, created_at
- **materials**: id, name, category, unit, description, created_at
- **cost_factors**: id, name (unique), description, created_at
- **current_pricing**: id, supplier_id (FK), material_id (FK), factor_id (FK), value, unit_price, currency, minimum_order_quantity, unit_type, effective_date, updated_at. Unique constraint on (supplier_id, material_id, factor_id).
- **pricing_history**: id, supplier_id (FK), material_id (FK), factor_id (FK), old_value, new_value, old_unit_price, new_unit_price, currency, minimum_order_quantity, unit_type, effective_date, changed_at
