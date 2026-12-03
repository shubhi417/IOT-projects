import streamlit as st
import requests

st.title("Weather Dashboard")

city = st.text_input("Enter City Name")

api_key = "ccb69ed8bb2cefec9aab96a6ff4a8256"

if city:

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    response = requests.get(url)
    data = response.json()

    if data["cod"] == 200:

        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        weather = data["weather"][0]["description"]

        st.metric("Temperature (°C)", temp)
        st.metric("Humidity (%)", humidity)
        st.write("Weather Condition:", weather)

    else:
        st.error("City not found")