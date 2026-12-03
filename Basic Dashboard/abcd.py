import streamlit as st
import time
import pandas as pd
import random

st.set_page_config(layout="wide")

st.title("IoT Monitoring Dashboard")

# Simulated sensor values
temperature = random.randint(20, 100)
humidity = random.randint(30, 90)
pressure = random.randint(900, 1100)
battery = random.randint(10, 100)
mexico_coca = random.randint(200,300)

def get_status_color(value, warning, critical):
    if value < warning:
        return "#16a34a"  # green
    elif value < critical:
        return "#facc1528"  # yellow
    else:
        return "#ae99b2"  # red

temp_color = get_status_color(temperature, 50, 80)
hum_color = get_status_color(humidity, 60, 80)
press_color = "#8238f8aa"  # pink
battery_color = get_status_color(100 - battery, 40, 70)
mexico_coca_color = get_status_color(mexico_coca, 220, 280)

st.markdown("""
<style>

.stApp {
    [data-testid="stAppViewContainer"] {
    background-image: linear-gradient(to right, #1f4037, #99f2c8);
    background-size: cover;
}

.card {
    background: linear-gradient(to right,#8238f8aa,#0f172a);
    padding: 20px;
    border-radius: 15px;
    text-align: center;
    transition: all 0.3s ease;
}

.card:hover {
    transform: translateY(-6px);
}

.value {
    font-size: 36px;
    color: white;
    font-weight: bold;
}

.label {
    color: palm;
    font-size: 16px;
}

</style>
""", unsafe_allow_html=True)

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.markdown(f"""
    <div class="card">
        <div class="label">Temperature</div>
        <div class="value" style="color:{temp_color};">{temperature}°C</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="card">
        <div class="label">Humidity</div>
        <div class="value" style="color:{hum_color};">{humidity}%</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="card">
        <div class="label">Pressure</div>
        <div class="value" style="color:{press_color};">{pressure} hPa</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="card">
        <div class="label">Battery</div>
        <div class="value" style="color:{battery_color};">{battery}%</div>
    </div>
    """, unsafe_allow_html=True)

with col5:
    st.markdown(f"""
    <div class="card">
        <div class="label">Mexico_coca</div>
        <div class="value" style="color:{mexico_coca_color};">{mexico_coca}%</div>
    </div>
    """, unsafe_allow_html=True)
    
st.set_page_config(layout="wide")

st.title("Sensor Monitoring Dashboard")

# Background styling
st.markdown("""
<style>
.stApp {
    background-color: #0E1117;
}
</style>
""", unsafe_allow_html=True)

# Chart placeholder
chart = st.line_chart()

# Store data
data = []

for i in range(50):

    temperature = random.randint(20, 100)

    data.append(temperature)

    df = pd.DataFrame(data, columns=["Temperature"])

    chart.add_rows(df.tail(1))

    time.sleep(1)