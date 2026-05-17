"""
Seed data for cost factors and sample pricing.
"""

COST_FACTORS = [
    {"name": "Transport", "description": "Logistics and freight cost"},
    {"name": "Labour", "description": "Processing labour cost"},
    {"name": "Energy", "description": "Energy consumption cost for processing"},
    {"name": "Storage", "description": "Warehousing and inventory holding cost"},
    {"name": "Customs Duty", "description": "Import/export tariff cost"},
]

# Pricing seed: maps (supplier_index, material_index) -> list of (factor_index, value, unit_price)
# Indexes are 0-based into the SUPPLIERS, MATERIALS, COST_FACTORS lists above.
# This creates a realistic spread where not all suppliers supply all materials.
PRICING = [
    # ArcelorMittal (0) -> Carbon Steel Q235 (0)
    (0, 0, 0, 150.0, 620.0),   # Transport=150, unit_price=620/ton
    (0, 0, 1, 80.0, 620.0),    # Labour=80
    (0, 0, 2, 45.0, 620.0),    # Energy=45
    (0, 0, 3, 30.0, 620.0),    # Storage=30
    (0, 0, 4, 25.0, 620.0),    # Customs=25

    # ArcelorMittal (0) -> Stainless Steel 304 (1)
    (0, 1, 0, 200.0, 2800.0),
    (0, 1, 1, 120.0, 2800.0),
    (0, 1, 2, 65.0, 2800.0),
    (0, 1, 3, 40.0, 2800.0),
    (0, 1, 4, 35.0, 2800.0),

    # Tata Steel (1) -> Carbon Steel Q235 (0)
    (1, 0, 0, 180.0, 590.0),
    (1, 0, 1, 60.0, 590.0),
    (1, 0, 2, 50.0, 590.0),
    (1, 0, 3, 25.0, 590.0),
    (1, 0, 4, 40.0, 590.0),

    # Tata Steel (1) -> Stainless Steel 304 (1)
    (1, 1, 0, 210.0, 2750.0),
    (1, 1, 1, 100.0, 2750.0),
    (1, 1, 2, 70.0, 2750.0),
    (1, 1, 3, 35.0, 2750.0),
    (1, 1, 4, 45.0, 2750.0),

    # BASF Chemicals (2) -> Epoxy Resin ER-340 (4)
    (2, 4, 0, 50.0, 12.5),
    (2, 4, 1, 30.0, 12.5),
    (2, 4, 2, 20.0, 12.5),
    (2, 4, 3, 15.0, 12.5),
    (2, 4, 4, 10.0, 12.5),

    # Covestro Polymers (3) -> HDPE (3)
    (3, 3, 0, 40.0, 1.8),
    (3, 3, 1, 20.0, 1.8),
    (3, 3, 2, 15.0, 1.8),
    (3, 3, 3, 10.0, 1.8),
    (3, 3, 4, 5.0, 1.8),

    # Covestro Polymers (3) -> PVC Compound (7)
    (3, 7, 0, 35.0, 1.5),
    (3, 7, 1, 18.0, 1.5),
    (3, 7, 2, 12.0, 1.5),
    (3, 7, 3, 8.0, 1.5),
    (3, 7, 4, 4.0, 1.5),

    # Rio Tinto (4) -> Aluminium 6061-T6 (2)
    (4, 2, 0, 60.0, 3.2),
    (4, 2, 1, 40.0, 3.2),
    (4, 2, 2, 35.0, 3.2),
    (4, 2, 3, 20.0, 3.2),
    (4, 2, 4, 15.0, 3.2),

    # Rio Tinto (4) -> Copper Cathode (6)
    (4, 6, 0, 250.0, 8500.0),
    (4, 6, 1, 100.0, 8500.0),
    (4, 6, 2, 80.0, 8500.0),
    (4, 6, 3, 50.0, 8500.0),
    (4, 6, 4, 60.0, 8500.0),

    # Nippon Steel (5) -> Stainless Steel 304 (1)
    (5, 1, 0, 280.0, 2900.0),
    (5, 1, 1, 90.0, 2900.0),
    (5, 1, 2, 55.0, 2900.0),
    (5, 1, 3, 45.0, 2900.0),
    (5, 1, 4, 50.0, 2900.0),

    # Dow Materials (6) -> HDPE (3)
    (6, 3, 0, 45.0, 1.9),
    (6, 3, 1, 25.0, 1.9),
    (6, 3, 2, 18.0, 1.9),
    (6, 3, 3, 12.0, 1.9),
    (6, 3, 4, 8.0, 1.9),

    # Dow Materials (6) -> Epoxy Resin (4)
    (6, 4, 0, 55.0, 13.0),
    (6, 4, 1, 35.0, 13.0),
    (6, 4, 2, 22.0, 13.0),
    (6, 4, 3, 18.0, 13.0),
    (6, 4, 4, 12.0, 13.0),

    # Saint-Gobain (7) -> Silicon Carbide (5)
    (7, 5, 0, 70.0, 8.5),
    (7, 5, 1, 50.0, 8.5),
    (7, 5, 2, 40.0, 8.5),
    (7, 5, 3, 25.0, 8.5),
    (7, 5, 4, 20.0, 8.5),
]
