import streamlit as st
import requests


"""
# Zoologist front
"""

# Island where the penguin lives
island = st.selectbox("Island", ["Biscoe", "Dream", "Torgersen"])

# Bill length in mm
bill_length_mm = st.number_input("Bill length (mm)", value=51.9)

# Bill depth in mm
bill_depth_mm = st.number_input("Bill depth (mm)", value=19.5)

# Flipper length in mm
flipper_length_mm = st.number_input("Flipper length (mm)", value=206.0)

# Body mass in g
body_mass_g = st.number_input("Body mass (g)", value=3950.0)

# Sex of the penguin
sex = st.selectbox("Sex", ["Male", "Female"])


# URL of the API, read from the Streamlit secrets
url = f"{st.secrets['API_URL']}/predict"


# Parameters to send to the API
params = {
    "island": island,
    "bill_length_mm": bill_length_mm,
    "bill_depth_mm": bill_depth_mm,
    "flipper_length_mm": flipper_length_mm,
    "body_mass_g": body_mass_g,
    "sex": sex,
}

# Only call the API when the user clicks the button
if st.button("Predict"):
    # Call the API with the parameters
    response = requests.get(url, params=params)

    # Extract the prediction from the JSON response
    prediction = response.json()["prediction"]

    # Display the prediction to the user
    st.success(f"The predicted species is: {prediction}")
