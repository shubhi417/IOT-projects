import streamlit as st

st.set_page_config(
    page_title="System Monitor Dashboard",
    page_icon="💻",
    layout="wide"
)

st.title("💻 System Monitor Dashboard")

st.sidebar.title("Navigation")

page = st.sidebar.selectbox(
    "Go to",
    (
        "Home",
        "Overview",
        "CPU Monitor",
        "RAM Monitor",
        "Disk Monitor"
    )
)

if page == "Home":
    st.header("🏠 Home")
    st.write("Welcome to Professional Monitoring Dashboard")
    st.info("Available monitors:")
    st.write("Cpu monitors")
    st.write("RAM monitors")
    st.write("Disk monitors")

elif page == "Overview":
    import overview

elif page == "CPU Monitor":
    import cpu

elif page == "RAM Monitor":
    import ram

elif page == "Disk Monitor":
    import disk