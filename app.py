import streamlit as st
import pickle

# Load the model
with open('model.pkl', 'rb') as f:
    linear = pickle.load(f)  # Load as 'linear'

st.title("Salary Predictor")

experience = st.number_input("Enter Years of Experience:", min_value=0.0, max_value=50.0, value=5.0, step=0.5)

if st.button("Predict Salary"):
    prediction = linear.predict([[experience]])[0]  # Use 'linear' not 'model'
    st.success(f"Predicted Salary: RS {prediction:,.2f}")