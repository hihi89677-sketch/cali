import streamlit as st
import pickle
import numpy as np

# Load the trained model
with open("model_pickle (2)", "rb") as file:
    model = pickle.load(file)

st.set_page_config(page_title="ML Prediction App", page_icon="🤖")

st.title("🤖 Machine Learning Prediction App")
st.write("Enter the input values below and click **Predict**.")

# Change the number of features according to your model
feature1 = st.number_input("Feature 1")
feature2 = st.number_input("Feature 2")
feature3 = st.number_input("Feature 3")
feature4 = st.number_input("Feature 4")

if st.button("Predict"):
    input_data = np.array([[feature1, feature2, feature3, feature4]])

    prediction = model.predict(input_data)

    st.success(f"Prediction: {prediction[0]}")
