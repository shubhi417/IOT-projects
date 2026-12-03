import streamlit as st
import random

st.set_page_config(layout="wide")

temperature = random.randint(20, 100)

# Status logic
if temperature < 50:
    status_color = "#ac4ab7"
elif temperature < 80:
    status_color = "#065535"
else:
    status_color = "#dc2626"

st.markdown(f"""
<style>

.stApp {{
    background-color: #0E1117;
}}

.card {{
    background: linear-gradient(135deg, #1e293b, #0f172a);
    padding: 25px;
    border-radius: 15px;
    text-align: center;
    transition: all 0.3s ease;
    box-shadow: 0px 4px 20px rgba(0,0,0,0.4);
}}

.card:hover {{
    transform: translateY(-6px);
    box-shadow: 0px 8px 30px rgba(0,255,255,0.2);
}}

.value {{
    font-size: 42px;
    color: white;
    font-weight: bold;
}}

.status {{
    font-size: 18px;
    color: {status_color};
    margin-top: 10px;
}}

.dot {{
    height: 12px;
    width: 12px;
    background-color: {status_color};
    border-radius: 50%;
    display: inline-block;
    margin-right: 8px;
}}

</style>
""", unsafe_allow_html=True)

st.title("IoT Status Card")

st.markdown(f"""
<div class="card">
    <div class="value">{temperature}°C</div>
    <div class="status">
        <span class="dot"></span>Status
    </div>
</div>
""", unsafe_allow_html=True)