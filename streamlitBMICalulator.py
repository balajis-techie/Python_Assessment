import streamlit as st

st.title("BMI Caluclator")
st.number_input("Enter your weight in kg:", min_value=1.0, key="weight_input")
st.number_input("Enter your height in meters:", min_value=0.1, key="height_input")

def calculate_bmi():
    weight = st.session_state.weight_input
    height = st.session_state.height_input
    bmi = weight / (height ** 2)
    return bmi   

if st.button("Calculate BMI"):
    bmi = calculate_bmi()
    st.write(f"Your BMI is: {bmi:.2f}")
    if bmi < 18.5:
        st.write("You are underweight.")
    elif 18.5 <= bmi < 24.9:
        st.write("You have a normal weight.")
    elif 25 <= bmi < 29.9:
        st.write("You are overweight.")
    else:
        st.write("You are obese.")

