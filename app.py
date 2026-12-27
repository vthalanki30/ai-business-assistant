import streamlit as st

st.title("My First AI Application")

st.write("Welcome to Python AI Development!")

name = st.text_input("Enter your name")

if name:
    st.success(f"Welcome, {name}!")
