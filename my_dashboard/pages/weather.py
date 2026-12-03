import streamlit as st

st.title("Weather Page")

city = st.text_input("Enter City Name")

if city:
    st.write(f"Showing weather for {city}")
