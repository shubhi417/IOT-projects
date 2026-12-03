import streamlit as st
import pandas as pd
import numpy as np

# Set page config
st.set_page_config(
    page_title="Eye-Catchy Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for background and styling
page_bg = """
<style>
[data-testid="stAppViewContainer"] {
    background-image: linear-gradient(to right, #1f4037, #99f2c8);
    background-size: cover;
}
[data-testid="stHeader"] {
    background: rgba(0,0,0,0);
}
[data-testid="stSidebar"] {
    background-color: #2c3e50;
    color: white;
}
</style>
"""
st.markdown(page_bg, unsafe_allow_html=True)

# Title
st.title("✨ Interactive Dashboard ✨")
st.markdown("A modern, eye‑catchy dashboard with multiple features.")

# Create columns
col1, col2, col3 = st.columns(3)

# Column 1: Data summary
with col1:
    st.subheader("📊 Data Overview")
    data = pd.DataFrame({
        "Feature A": np.random.randint(10, 100, 10),
        "Feature B": np.random.rand(10) * 100
    })
    st.dataframe(data)

# Column 2: Chart
with col2:
    st.subheader("📈 Visualization")
    st.line_chart(data)

# Column 3: User interaction
with col3:
    st.subheader("⚙️ Controls")
    option = st.selectbox("Choose a feature:", data.columns)
    st.write(f"You selected: {option}")
    st.bar_chart(data[option])

# Sidebar
st.sidebar.header("Dashboard Settings")
theme = st.sidebar.radio("Theme:", ["Light", "Dark", "Gradient"])
st.sidebar.slider("Adjust Transparency", 0, 100, 50)

st.sidebar.markdown("Made with ❤️ using Streamlit")