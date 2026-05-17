import streamlit as st
import pandas as pd
from api_client import api_client

st.set_page_config(page_title="Optimization Engine", page_icon="🔧", layout="wide")
st.title("Optimization Engine")

st.markdown("""
Select required materials and quantities. The engine will deterministically compute
the cheapest valid supplier combination using **current active pricing** only.

**Rules applied:**
- Supplier mixing is allowed (different materials can come from different suppliers)
- Suppliers missing any required cost factor are excluded
- Suppliers whose minimum order quantity exceeds the required quantity are excluded
""")

# --- Load materials ---
try:
    materials = api_client.get_materials()
except Exception as e:
    st.error(f"Failed to load materials: {e}")
    st.stop()

if not materials:
    st.warning("No materials found. Add materials before running optimization.")
    st.stop()

material_options = {m["name"]: m["id"] for m in materials}
material_units = {m["name"]: m["unit"] for m in materials}

# --- Build requirements form ---
st.subheader("Material Requirements")

selected_materials = st.multiselect(
    "Select required materials",
    options=list(material_options.keys())
)

if not selected_materials:
    st.info("Select at least one material to run optimization.")
    st.stop()

requirements = []
cols = st.columns(len(selected_materials))
for i, mat_name in enumerate(selected_materials):
    with cols[i]:
        qty = st.number_input(
            f"{mat_name} ({material_units[mat_name]})",
            min_value=0.01,
            value=100.0,
            step=1.0,
            key=f"qty_{mat_name}"
        )
        requirements.append({
            "material_id": material_options[mat_name],
            "quantity": qty
        })

# --- Run optimization ---
if st.button("Run Optimization", type="primary"):
    with st.spinner("Computing optimal supplier combination..."):
        try:
            result = api_client.run_optimization(requirements)
        except Exception as e:
            st.error(f"Optimization request failed: {e}")
            st.stop()

    if result.get("success"):
        st.success(result["message"])

        # --- Summary metrics ---
        st.subheader("Results Summary")
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Total Aggregated Cost", f"${result['total_aggregated_cost']:,.2f}")
        with col2:
            st.metric("Materials Fulfilled", f"{len(result['selections'])} / {len(requirements)}")

        # --- Detailed selections ---
        st.subheader("Supplier Selections (per material)")

        # Build a readable table
        try:
            suppliers = api_client.get_suppliers()
            supplier_map = {s["id"]: s["name"] for s in suppliers}
            mat_map = {m["id"]: m["name"] for m in materials}
        except Exception:
            supplier_map = {}
            mat_map = {}

        rows = []
        for sel in result["selections"]:
            rows.append({
                "Material": mat_map.get(sel["material_id"], f"ID {sel['material_id']}"),
                "Supplier": supplier_map.get(sel["supplier_id"], f"ID {sel['supplier_id']}"),
                "Unit Price": sel.get("unit_price"),
                "Quantity": sel["quantity"],
                "Total Cost": f"${sel['total_material_cost']:,.2f}",
                "Factors Breakdown": sel["factors_breakdown"]
            })

        df = pd.DataFrame(rows)
        st.dataframe(df, use_container_width=True)

        # --- Factor breakdown detail ---
        st.subheader("Factor-wise Breakdown")
        try:
            factors = api_client.get_cost_factors()
            factor_map = {str(f["id"]): f["name"] for f in factors}
        except Exception:
            factor_map = {}

        for sel in result["selections"]:
            mat_name = mat_map.get(sel["material_id"], f"ID {sel['material_id']}")
            supp_name = supplier_map.get(sel["supplier_id"], f"ID {sel['supplier_id']}")
            with st.expander(f"{mat_name} → {supp_name}"):
                for fid, fval in sel["factors_breakdown"].items():
                    fname = factor_map.get(fid, f"Factor {fid}")
                    st.write(f"- **{fname}**: ${fval:,.2f}")
                st.write(f"- **Unit Price**: ${sel.get('unit_price', 0) or 0:,.2f}")
                st.write(f"- **Quantity**: {sel['quantity']}")
                st.write(f"- **Total Material Cost**: ${sel['total_material_cost']:,.2f}")
    else:
        st.error(result["message"])
        if result.get("missing_constraints"):
            st.subheader("Missing Constraints")
            for constraint in result["missing_constraints"]:
                st.warning(constraint)
