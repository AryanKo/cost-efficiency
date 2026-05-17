import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime, timedelta
from api_client import api_client

st.set_page_config(page_title="Analytics", page_icon="📈", layout="wide")
st.title("Analytics")

st.markdown("Visualize historical pricing trends and factor comparisons with filtering.")

# --- Load filter options ---
try:
    suppliers = api_client.get_suppliers()
    materials = api_client.get_materials()
    factors = api_client.get_cost_factors()
except Exception as e:
    st.error(f"Failed to load data: {e}")
    st.stop()

# --- Filters ---
st.subheader("Filters")
col1, col2, col3 = st.columns(3)

with col1:
    supplier_names = ["All"] + [s["name"] for s in suppliers]
    selected_supplier = st.selectbox("Supplier", supplier_names)
    supplier_id = None
    if selected_supplier != "All":
        supplier_id = next(s["id"] for s in suppliers if s["name"] == selected_supplier)

with col2:
    material_names = ["All"] + [m["name"] for m in materials]
    selected_material = st.selectbox("Material", material_names)
    material_id = None
    if selected_material != "All":
        material_id = next(m["id"] for m in materials if m["name"] == selected_material)

with col3:
    factor_names = ["All"] + [f["name"] for f in factors]
    selected_factor = st.selectbox("Cost Factor", factor_names)
    factor_id = None
    if selected_factor != "All":
        factor_id = next(f["id"] for f in factors if f["name"] == selected_factor)

col4, col5 = st.columns(2)
with col4:
    date_from = st.date_input("Date From", value=datetime.now().date() - timedelta(days=365))
with col5:
    date_to = st.date_input("Date To", value=datetime.now().date())

# --- Fetch trends ---
params = {
    "supplier_id": supplier_id,
    "material_id": material_id,
    "factor_id": factor_id,
    "date_from": datetime.combine(date_from, datetime.min.time()).isoformat() if date_from else None,
    "date_to": datetime.combine(date_to, datetime.max.time()).isoformat() if date_to else None,
}

try:
    trends = api_client.get_price_trends(params)
except Exception as e:
    st.error(f"Failed to load trends: {e}")
    trends = []

# --- Price Trends Chart ---
st.subheader("Historical Price Trends")
if trends:
    df = pd.DataFrame(trends)
    df["changed_at"] = pd.to_datetime(df["changed_at"])

    # Create a label column for grouping
    df["label"] = df["supplier_name"] + " / " + df["material_name"] + " / " + df["factor_name"]

    fig = px.line(
        df,
        x="changed_at",
        y="value",
        color="label",
        markers=True,
        labels={
            "changed_at": "Date",
            "value": "Price Value ($)",
            "label": "Supplier / Material / Factor"
        },
        title="Price Trend Over Time"
    )
    st.plotly_chart(fig, use_container_width=True)

    # --- Data table ---
    st.subheader("Trend Data")
    st.dataframe(df[["changed_at", "supplier_name", "material_name", "factor_name", "old_value", "value"]], use_container_width=True)
else:
    st.info("No historical pricing data found for the selected filters. Use the 'Historical Update' checkbox when setting pricing to generate history records.")

# --- Supplier Comparison ---
st.subheader("Supplier Cost Comparison (Current Pricing)")
try:
    comparison = api_client.get_supplier_comparison(material_id=material_id)
    if comparison:
        df_comp = pd.DataFrame(comparison)
        fig_comp = px.bar(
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
            title="Supplier Comparison by Total Factor Cost"
        )
        st.plotly_chart(fig_comp, use_container_width=True)
    else:
        st.info("No current pricing data available for comparison.")
except Exception as e:
    st.error(f"Failed to load supplier comparison: {e}")
