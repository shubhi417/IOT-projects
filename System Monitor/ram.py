import streamlit as st
import psutil
import time

st.header("RAM Monitoring")

ram_box = st.empty()
chart = st.line_chart()

run = st.checkbox("Start RAM Monitoring", value=True)

while run:
    ram = psutil.virtual_memory().percent

    ram_box.metric("RAM Usage", f"{ram}%")

    chart.add_rows({
        "RAM %": [ram]
    })

    time.sleep(1)