import streamlit as st

st.set_page_config(layout="wide")

# Sidebar theme selector
theme = st.sidebar.selectbox(
    "Select Theme",
    ["Dark Pro", "Hacker", "Corporate", "Neon"]
)

# Apply selected theme
if theme == "Dark Pro":
    st.markdown("""
    <style>
    .stApp { background-color: #0E1117; }
    h1 { color: cyan; }
    p { color: white; }
    section[data-testid="stSidebar"] { background-color: #111827; }
    </style>
    """, unsafe_allow_html=True)

elif theme == "Hacker":
    st.markdown("""
    <style>
    .stApp { background-color: black; }
    h1, p { color: lime; }
    section[data-testid="stSidebar"] { background-color: black; }
    </style>
    """, unsafe_allow_html=True)

elif theme == "Corporate":
    st.markdown("""
    <style>
    .stApp { background-color: white; }
    h1 { color: pink; }
    p { color: black; }
    section[data-testid="stSidebar"] { background-color: #F0F2F6; }
    </style>
    """, unsafe_allow_html=True)

elif theme == "Neon":
    st.markdown("""
    <style>
    .stApp { background-color: #0F172A; }
    h1 { color: deepskyblue; }
    p { color: hotpink; }
    </style>
    """, unsafe_allow_html=True)

st.title("Theme Switcher Dashboard")

st.write("Change theme from sidebar")

st.metric("CPU Usage", "45%")