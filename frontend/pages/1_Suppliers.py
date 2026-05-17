import streamlit as st
from api_client import api_client

st.set_page_config(page_title="Suppliers", page_icon="🏢", layout="wide")
st.title("Supplier Management")

st.markdown("Manage approved vendors and suppliers.")

# Display existing suppliers
st.subheader("Existing Suppliers")
try:
    suppliers = api_client.get_suppliers()
    if suppliers:
        st.dataframe(suppliers, use_container_width=True)
    else:
        st.info("No suppliers found. Add one below.")
except Exception as e:
    st.error(f"Failed to load suppliers: {e}")

# Add new supplier form
st.subheader("Add New Supplier")
with st.form("add_supplier_form", clear_on_submit=True):
    name = st.text_input("Supplier Name*")
    location = st.text_input("Location")
    notes = st.text_area("Notes")
    
    submitted = st.form_submit_button("Add Supplier")
    if submitted:
        if not name:
            st.error("Supplier Name is required.")
        else:
            try:
                api_client.create_supplier({
                    "name": name,
                    "location": location if location else None,
                    "notes": notes if notes else None
                })
                st.success("Supplier added successfully!")
                st.rerun()
            except Exception as e:
                st.error(f"Failed to create supplier: {e}")
