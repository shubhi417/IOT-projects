import streamlit as st
import psutil
import time

st.header("Disk Monitoring")

disk_box = st.empty()
chart = st.line_chart()

run = st.checkbox("Start Disk Monitoring", value=True)

while run:
    disk = psutil.disk_usage('/').percent

    disk_box.metric("Disk Usage", f"{disk}%")

    chart.add_rows({
        "Disk%":[disk]
    })

    time.sleep(1)
