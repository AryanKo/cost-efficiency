import streamlit as st
from datetime import datetime
from api_client import api_client

st.set_page_config(page_title="Pricing Management", page_icon="💰", layout="wide")
st.title("Pricing Management")

st.markdown("Enter and manage pricing values for supplier/material/factor combinations.")

# --- Load dependencies for dropdowns ---
try:
    suppliers = api_client.get_suppliers()
    materials = api_client.get_materials()
    factors = api_client.get_cost_factors()
except Exception as e:
    st.error(f"Failed to load data from backend: {e}")
    st.stop()

if not suppliers or not materials or not factors:
    st.warning("You must create at least one Supplier, one Material, and one Cost Factor before entering pricing.")
    st.stop()

supplier_options = {s["name"]: s["id"] for s in suppliers}
material_options = {m["name"]: m["id"] for m in materials}
factor_options = {f["name"]: f["id"] for f in factors}

# --- Pricing Input Form ---
st.subheader("Set Pricing")
with st.form("pricing_form", clear_on_submit=True):
    col1, col2, col3 = st.columns(3)
    with col1:
        selected_supplier = st.selectbox("Supplier*", list(supplier_options.keys()))
    with col2:
        selected_material = st.selectbox("Material*", list(material_options.keys()))
    with col3:
        selected_factor = st.selectbox("Cost Factor*", list(factor_options.keys()))

    col4, col5 = st.columns(2)
    with col4:
        value = st.number_input("Factor Value*", min_value=0.0, step=0.01, format="%.2f")
    with col5:
        unit_price = st.number_input("Unit Price (optional)", min_value=0.0, step=0.01, value=0.0, format="%.2f")

    col6, col7, col8 = st.columns(3)
    with col6:
        currency = st.selectbox("Currency", ["USD", "EUR", "GBP", "INR", "JPY", "CNY"])
    with col7:
        moq = st.number_input("Minimum Order Qty", min_value=0.01, value=1.0, step=0.01)
    with col8:
        unit_type = st.selectbox("Unit Type", ["kg", "ton", "liter", "meter", "sheet", "piece", ""])

    effective_date = st.date_input("Effective Date", value=datetime.now().date())
    is_historical = st.checkbox("Historical Update (preserve old value in history)")

    submitted = st.form_submit_button("Submit Pricing")
    if submitted:
        if value <= 0:
            st.error("Factor Value must be greater than 0.")
        else:
            try:
                result = api_client.set_pricing({
                    "supplier_id": supplier_options[selected_supplier],
                    "material_id": material_options[selected_material],
                    "factor_id": factor_options[selected_factor],
                    "value": value,
                    "unit_price": unit_price if unit_price > 0 else None,
                    "currency": currency,
                    "minimum_order_quantity": moq,
                    "unit_type": unit_type if unit_type else None,
                    "effective_date": datetime.combine(effective_date, datetime.min.time()).isoformat(),
                    "is_historical_update": is_historical
                })
                st.success("Pricing submitted successfully!")
                st.rerun()
            except Exception as e:
                st.error(f"Failed to submit pricing: {e}")

# --- Current Pricing Table ---
st.subheader("Current Active Pricing")
try:
    current_pricing = api_client.get_current_pricing()
    if current_pricing:
        st.dataframe(current_pricing, use_container_width=True)
    else:
        st.info("No pricing records yet.")
except Exception as e:
    st.error(f"Failed to load current pricing: {e}")

# --- History Table ---
st.subheader("Pricing History (Audit Log)")
try:
    history = api_client.get_pricing_history()
    if history:
        st.dataframe(history, use_container_width=True)
    else:
        st.info("No historical pricing records.")
except Exception as e:
    st.error(f"Failed to load pricing history: {e}")
