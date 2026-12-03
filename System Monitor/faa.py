# dashboard.py

import streamlit as st
import serial
import pandas as pd

st.set_page_config(layout="wide")

st.title("ESP32 Live Dashboard")

esp = serial.Serial("COM4", 115200)

temp_placeholder = st.empty()
hum_placeholder = st.empty()

chart = st.line_chart()

data = []

while True:

    line = esp.readline().decode().strip()

    try:

        temp, hum = map(float, line.split(","))

        temp_placeholder.metric(
            "Temperature",
            f"{temp} °C"
        )

        hum_placeholder.metric(
            "Humidity",
            f"{hum} %"
        )

        data.append({
            "Temperature": temp,
            "Humidity": hum
        })

        df = pd.DataFrame(data)

        chart.add_rows(df.tail(1))

    except:
        pass