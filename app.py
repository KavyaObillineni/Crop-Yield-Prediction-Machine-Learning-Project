
import streamlit as st
import joblib
import pandas as pd

# Load trained model
model = joblib.load("crop_yield_model.pkl")

st.title("🌾 Crop Yield Prediction")
st.write("Enter the required crop details to predict the value.")

# Get model feature names
features = model.feature_names_in_

input_data = {}

for feature in features:
    input_data[feature] = st.number_input(
        f"Enter {feature}",
        value=0.0
    )

if st.button("Predict Crop Value"):
    input_df = pd.DataFrame([input_data])

    prediction = model.predict(input_df)

    st.success(f"Predicted Crop Value: {prediction[0]:.2f}")
