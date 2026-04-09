import streamlit as st

# Title
st.title("BMI Calculator")

# User inputs
weight = st.number_input("Enter your weight (kg):", min_value=0.0)
height = st.number_input("Enter your height (meters):", min_value=0.0)

# Calculate BMI
if height > 0:
    bmi = weight / (height * height)

    st.write(f"Your BMI is: {bmi:.2f}")

    # Interpretation
    if bmi < 18.5:
        st.write("Category: Underweight")
    elif 18.5 <= bmi < 25:
        st.write("Category: Normal weight")
    elif 25 <= bmi < 30:
        st.write("Category: Overweight")
    else:
        st.write("Category: Obese")
