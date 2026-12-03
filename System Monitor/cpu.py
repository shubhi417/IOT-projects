import streamlit as st
import psutil
import plotly.graph_objects as go
import time

st.header("⚙️ CPU Monitor")

gauge_placeholder = st.empty()

run = st.checkbox("Start CPU Monitoring", value=True)

while run:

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

    gauge_placeholder.plotly_chart(fig, use_container_width=True)

    time.sleep(2)
