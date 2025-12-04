import streamlit as st
import pickle
import numpy as np

# ------------------------------
# Load your trained model
# ------------------------------
model_path = "age prediction.pkl"

try:
    with open(model_path, "rb") as file:
        model = pickle.load(file)
except Exception as e:
    st.error(f"Model load error: {e}")
    st.stop()

# ------------------------------
# Streamlit UI
# ------------------------------
st.title("Age Prediction ML App")
st.write("Enter the required input values and the model will predict age.")

# NOTE:
# Replace these input fields based on your model features.
# Example: height, weight, gender, etc.
# For now, I'll assume model needs 3 numerical inputs.

st.header("Enter Features")

feature1 = st.number_input("Feature 1", value=0.0)
feature2 = st.number_input("Feature 2", value=0.0)
feature3 = st.number_input("Feature 3", value=0.0)

# Add more input boxes if your model requires more features.

if st.button("Predict Age"):
    try:
        input_data = np.array([[feature1, feature2, feature3]])
        prediction = model.predict(input_data)

        st.success(f"Predicted Age: {prediction[0]}")
    except Exception as e:
        st.error(f"Prediction error: {e}")
