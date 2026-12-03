import streamlit as st
import psutil
import time
import plotly.graph_objects as go

st.header("Overview")
gauge_place_holder1 = st.empty()
gauge_place_holder2 = st.empty()
gauge_place_holder3 = st.empty()

run = st.checkbox("Start Overview", value=True)

col1,col2,col3 = st.columns(3)

cpu_display = col1.empty()
ram_display = col2.empty()
disk_display = col3.empty()

refresh_rate = st.sidebar.slider(
    "Refresh rate (seconds)",
    min_value=0,
    max_value=5,
    value=1
)

chart= st.line_chart()

while run:

     cpu = psutil.cpu_percent()
     ram = psutil.virtual_memory().percent
     disk = psutil.disk_usage('/').percent

     if cpu <18 :
          cpu_display.metric("Low consumption of cpu", f"{cpu}%")
     else :
          cpu_display.metric("High Consumption of cpu", f"{cpu}%")

     if ram <58.5 :
          ram_display.metric("RAM -> Nice", f"{ram}%")
     else :
          ram_display.metric("RAM -> Not nice", f"{ram}%")

     if disk <50 :
          disk_display.metric("DISK -> Lovely", f"{disk}%")
     else :
          disk_display.metric("DISK -> Not lovely", f"{disk}%")

     chart.add_rows ({
          "CPU" :[cpu],
          "RAM" :[ram],
          "disk" :[disk]
     })   

     cpu = psutil.cpu_percent(interval=1)

     fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=cpu,
        title={'text': "CPU Usage %"},
        gauge={
            'axis': {'range': [0, 60]},
            'bar': {'color': "cyan"},
            'steps': [
                {'range': [0, 20], 'color': "green"},
                {'range': [20, 40], 'color': "yellow"},
                {'range': [40, 60], 'color': "red"}
            ],
        }
    ))
     gauge_place_holder1.plotly_chart(fig, use_container_width=True, key="cpu_gauge")

     ram = psutil.virtual_memory().percent

     fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=ram,
        title={'text': "RAM Usage %"},
        gauge={
            'axis': {'range': [0, 40]},
            'bar': {'color': "cyan"},
            'steps': [
                {'range': [0, 10], 'color': "green"},
                {'range': [10, 30], 'color': "yellow"},
                {'range': [30, 40], 'color': "red"}
            ],
        }
    ))
     gauge_place_holder2.plotly_chart(fig, use_container_width=True, key="ram_gauge")   

     disk = psutil.disk_usage('/').percent

     fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=disk,
        title={'text': "DISK Usage %"},
        gauge={
            'axis': {'range': [0, 60]},
            'bar': {'color': "cyan"},
            'steps': [
                {'range': [0, 20], 'color': "green"},
                {'range': [20, 40], 'color': "yellow"},
                {'range': [40, 60], 'color': "red"}
            ],
        }
    ))
     gauge_place_holder3.plotly_chart(fig, use_container_width=True)

     time.sleep(refresh_rate)                 
