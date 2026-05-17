import streamlit as st
import pandas as pd
import plotly.express as px
from api_client import api_client

st.set_page_config(page_title="Dashboard", page_icon="📊", layout="wide")
st.title("Dashboard")

st.markdown("Overview of suppliers, materials, pricing, and supplier comparison.")

# --- Summary Metrics ---
try:
    suppliers = api_client.get_suppliers()
    materials = api_client.get_materials()
    factors = api_client.get_cost_factors()
    current_pricing = api_client.get_current_pricing()
except Exception as e:
    st.error(f"Failed to load data from backend: {e}")
    st.stop()

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Suppliers", len(suppliers))
with col2:
    st.metric("Materials", len(materials))
with col3:
    st.metric("Cost Factors", len(factors))
with col4:
    st.metric("Pricing Records", len(current_pricing))

# --- Supplier Comparison Chart ---
st.subheader("Supplier Comparison by Total Factor Cost")

material_filter = None
if materials:
    mat_names = ["All"] + [m["name"] for m in materials]
    selected_mat = st.selectbox("Filter by Material", mat_names, key="dash_mat_filter")
    if selected_mat != "All":
        mat_id = next(m["id"] for m in materials if m["name"] == selected_mat)
        material_filter = mat_id

try:
    comparison = api_client.get_supplier_comparison(material_id=material_filter)
    if comparison:
        df_comp = pd.DataFrame(comparison)
        fig = px.bar(
            df_comp,
            x="supplier_name",
            y="total_factor_cost",
            color="material_name",
            barmode="group",
            labels={
                "supplier_name": "Supplier",
                "total_factor_cost": "Total Factor Cost ($)",
                "material_name": "Material"
            },
            title="Supplier Factor Cost Comparison"
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No pricing data available for comparison.")
except Exception as e:
    st.error(f"Failed to load supplier comparison: {e}")

# --- Recent Pricing Table ---
st.subheader("Current Active Pricing")
if current_pricing:
    df_pricing = pd.DataFrame(current_pricing)
    st.dataframe(df_pricing, use_container_width=True)
else:
    st.info("No pricing records yet. Go to Pricing Management to add some.")
