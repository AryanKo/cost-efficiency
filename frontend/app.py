import streamlit as st

st.set_page_config(
    page_title="Materials Optimization Platform",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("Materials Procurement Optimization")

st.markdown("""
### Welcome to the Materials Optimization Platform

This engineering decision-support tool helps you:
- Manage engineering materials and approved suppliers
- Define custom dynamic cost factors
- Track historical pricing changes
- Compute deterministic optimal supplier combinations based on MOQ and cost factors

👈 **Select a page from the sidebar to get started.**
""")

st.info("Ensure the backend API is running and connected.")
