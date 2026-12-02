import streamlit as st
import requests


"""
# Zoologist front
"""

st.markdown(
    """
Remember that there are several ways to output content into your web page...

Either like the title above by just creating a string (or an f-string) starting. Or like this paragraph using the `st.` function.
"""
)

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

# URL of the local API
url = "http://localhost:8000/predict"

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

"""
## Once we have these, let's call our API in order to retrieve a prediction

See ? No need to load a `model.joblib` file in this app, we do not even need to know anything about Data Science in order to retrieve a prediction...

🤔 How could we call our API ? Of course... The `requests` package 💡

What are the steps to follow in order to call an API ?

1. Which url will you use? Save it in a variable so you can easily change it later...

2. Let's build a dictionary containing the parameters for our API...

3. Let's call our API using the `requests` package...

4. Let's retrieve the prediction from the **JSON** returned by the API...

## Finally, we can display the prediction to the user
"""
