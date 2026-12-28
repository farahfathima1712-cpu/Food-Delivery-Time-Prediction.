
import streamlit as st

st.set_page_config(page_title="Food Delivery Predictor", page_icon="🍔")

st.title("🍔 Food Delivery Time Prediction")
st.write("Enter your order details to estimate delivery time.")

st.divider()

preparation = st.number_input("Preparation Time (minutes)", 1.0, 120.0, 15.0)
distance = st.number_input("Delivery Distance (km)", 0.1, 50.0, 5.0)
traffic = st.selectbox("Traffic Condition", ["low", "medium", "high"])
weather = st.selectbox("Weather Condition", ["clear", "rain", "windy"])
orders = st.number_input("Active Orders Nearby", 0, 50, 5)
hour = st.slider("Order Hour", 8, 23, 14)

if st.button("Predict Delivery Time"):

    traffic_values = {
        "high": 9.48335051871572,
        "low": -8.71261220520942,
        "medium": -0.7707383135062651
    }

    weather_values = {
        "clear": -2.975816640147298,
        "rain": 6.100557250241505,
        "windy": -3.1247406100942143
    }

    prediction = (
        11.446514592589097
        + 0.9979711262434443 * preparation
        + 2.2012448161001847 * distance
        + 1.130310135648557 * orders
        + 0.0010420167172919825 * hour
        + traffic_values[traffic]
        + weather_values[weather]
    )

    st.success(f"Estimated Delivery Time: {prediction:.1f} minutes")

st.divider()
st.caption("Machine Learning Project | Food Delivery Time Estimation")
