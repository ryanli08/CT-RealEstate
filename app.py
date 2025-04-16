import streamlit as st
from ml_predictors_page import show_ml_page
from data_viz_page import show_dashboard_page

st.set_page_config(page_title="Connecticut Real Estate Market Analysis", layout="wide")

st.markdown(
"""
<style>
html, body, [class*="css"]  {
    font-size: 18px;
}
</style>
""",
unsafe_allow_html=True
)

selected = st.sidebar.selectbox("Select", ("Interactive Dashboard", "ML Prediction"))

if selected == "ML Prediction":
    show_ml_page()
else:
    show_dashboard_page()
