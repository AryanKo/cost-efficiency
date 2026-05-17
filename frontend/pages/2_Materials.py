import streamlit as st
from api_client import api_client

st.set_page_config(page_title="Materials", page_icon="📦", layout="wide")
st.title("Material Management")

st.markdown("Manage engineering materials and specifications.")

st.subheader("Existing Materials")
try:
    materials = api_client.get_materials()
    if materials:
        st.dataframe(materials, use_container_width=True)
    else:
        st.info("No materials found. Add one below.")
except Exception as e:
    st.error(f"Failed to load materials: {e}")

st.subheader("Add New Material")
with st.form("add_material_form", clear_on_submit=True):
    name = st.text_input("Material Name*")
    category = st.selectbox("Category*", ["Metals", "Polymers", "Composites", "Ceramics", "Chemicals", "Other"])
    unit = st.selectbox("Base Unit*", ["kg", "ton", "liter", "meter", "sheet", "piece"])
    description = st.text_area("Description")
    
    submitted = st.form_submit_button("Add Material")
    if submitted:
        if not name or not category or not unit:
            st.error("Name, Category, and Unit are required.")
        else:
            try:
                api_client.create_material({
                    "name": name,
                    "category": category,
                    "unit": unit,
                    "description": description if description else None
                })
                st.success("Material added successfully!")
                st.rerun()
            except Exception as e:
                st.error(f"Failed to create material: {e}")
