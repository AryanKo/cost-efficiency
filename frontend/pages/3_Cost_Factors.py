import streamlit as st
from api_client import api_client

st.set_page_config(page_title="Cost Factors", page_icon="💲", layout="wide")
st.title("Cost Factors Management")

st.markdown("Define custom dynamic cost variables such as transport, labour, energy, or processing costs.")

st.subheader("Existing Cost Factors")
try:
    factors = api_client.get_cost_factors()
    if factors:
        st.dataframe(factors, use_container_width=True)
    else:
        st.info("No cost factors defined. Add one below.")
except Exception as e:
    st.error(f"Failed to load cost factors: {e}")

st.subheader("Add New Cost Factor")
with st.form("add_factor_form", clear_on_submit=True):
    name = st.text_input("Factor Name* (e.g., Logistics, Customs Duty)")
    description = st.text_area("Description")
    
    submitted = st.form_submit_button("Add Cost Factor")
    if submitted:
        if not name:
            st.error("Factor Name is required.")
        else:
            try:
                 api_client.create_cost_factor({
                     "name": name,
                     "description": description if description else None
                 })
                 st.success("Cost Factor added successfully!")
                 st.rerun()
            except Exception as e:
                 st.error(f"Failed to create cost factor: {e}. Note: Factor names must be unique.")
