import streamlit as st

st.title("My First Streamlit App")
st.write("Hello, welcome to my first Streamlit application!")

st.text_input("Enter your name:", key="name_input")
name = st.session_state.name_input
st.write(f"Hello, {name}!")

st.number_input("Enter your age:", min_value=0, max_value=120, key="age_input")
age = st.session_state.age_input
st.write(f"You are {age} years old.")

st.selectbox("Select your favorite color:", ["Red", "Green", "Blue"], key="color_input")
color = st.session_state.color_input
st.write(f"Your favorite color is {color}.")

st.checkbox("Do you like Python?", key="python_checkbox")
likes_python = st.session_state.python_checkbox
st.write(f"Likes Python: {likes_python}")

st.radio("Choose your preferred programming language:", ["Python", "JavaScript", "C++"], key="language_radio")
language = st.session_state.language_radio
st.write(f"Preferred programming language: {language}")

st.slider("Select your skill level:", 0, 10, key="skill_slider")
skill_level = st.session_state.skill_slider
st.write(f"Your skill level is: {skill_level}")

st.text_area("Write a short bio:", key="bio_textarea")
bio = st.session_state.bio_textarea
st.write(f"Your bio: {bio}")

