import streamlit as st
import psutil
import time

# Page config
st.set_page_config(
    page_title="Advanced System Monitor",
    page_icon="💻",
    layout="wide"
)

# Dark background
st.markdown("""
<style>
.stApp {
    background-color: #0E1117;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.title("Control Panel")
st.sidebar.write("System Monitor Settings")

refresh_rate = st.sidebar.slider(
    "Refresh rate (seconds)",
    min_value=1,
    max_value=5,
    value=1
)

# Main title
st.title("💻 Advanced System Monitor")

st.write("Live system performance dashboard")

# Create columns
col1, col2, col3 = st.columns(3)

cpu_box = col1.empty()
ram_box = col2.empty()
disk_box = col3.empty()

# Chart
chart = st.line_chart()

# Run button
run = st.sidebar.checkbox("Start Monitoring")

# Monitoring loop
while run:

    cpu = psutil.cpu_percent()
    ram = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    # CPU color logic
    if cpu < 50:
        cpu_box.metric("🟢 CPU Usage", f"{cpu}%")
    elif cpu < 80:
        cpu_box.metric("🟡 CPU Usage", f"{cpu}%")
    else:
        cpu_box.metric("🔴 CPU Usage", f"{cpu}%")

    # RAM color logic
    if ram < 50:
        ram_box.metric("🟢 RAM Usage", f"{ram}%")
    elif ram < 80:
        ram_box.metric("🟡 RAM Usage", f"{ram}%")
    else:
        ram_box.metric("🔴 RAM Usage", f"{ram}%")

    # Disk color logic
    if disk < 70:
        disk_box.metric("🟢 Disk Usage", f"{disk}%")
    else:
        disk_box.metric("🔴 Disk Usage", f"{disk}%")

    chart.add_rows({
        "CPU": [cpu],
        "RAM": [ram],
        "Disk": [disk]
    })

    time.sleep(refresh_rate)