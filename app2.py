import streamlit as st
from ai_engine import ask_ai

st.title("My AI Business Assistant")

question = st.text_input("Ask your business question")

if st.button("Generate Answer"):

    if question:
        with st.spinner("AI is thinking..."):
            answer = ask_ai(question)

        st.write(answer)
