import streamlit as st
import psutil

st.title("System Monitor")

cpu = psutil.cpu_percent(interval=1)
ram = psutil.virtual_memory().percent

st.metric("CPU Usage", f"{cpu}%")
st.metric("RAM Usage", f"{ram}%")
