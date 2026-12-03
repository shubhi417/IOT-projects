import streamlit as st

st.set_page_config(layout="wide")

st.markdown("""
<style>

.stApp {
    background-color: #0E1117;
}

/* Card container */
.card {
    background-color: #111827;
    padding: 25px;
    border-radius: 15px;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.4);
    text-align: center;

    /* Animation settings */
    transition: all 0.3s ease;
}

/* Hover effect */
.card:hover {
    transform: translateY(-10px);
    box-shadow: 0px 8px 25px rgba(0,255,255,0.4);
}

/* Card title */
.card-title {
    font-size: 18px;
    color: cyan;
    margin-bottom: 10px;
}

/* Card value */
.card-value {
    font-size: 36px;
    font-weight: bold;
    color: white;
}

</style>
""", unsafe_allow_html=True)

st.title("Animated Dashboard Cards")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="card">
        <div class="card-title">CPU Usage</div>
        <div class="card-value">45%</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
        <div class="card-title">RAM Usage</div>
        <div class="card-value">60%</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="card">
        <div class="card-title">Disk Usage</div>
        <div class="card-value">72%</div>
    </div>
    """, unsafe_allow_html=True)