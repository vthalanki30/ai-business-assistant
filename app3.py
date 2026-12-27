import os
import time
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import errors

# Load environment variables from your .env file
load_dotenv()

st.set_page_config(
    page_title="AI Business Assistant",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 AI Business Assistant")
st.caption("Your AI-powered business growth partner")

st.divider()

st.subheader("Ask your business question")

question = st.text_area(
    "What would you like help with?",
    placeholder="Example: Create a marketing strategy for my new business..."
)

def generate_with_retry(client, prompt, models=("gemini-3.5-flash-lite", "gemini-2.5-flash-lite", "gemini-2.5-pro")):
    for model_name in models:
        for attempt in range(2):
            try:
                return client.models.generate_content(
                    model=model_name,
                    contents=prompt
                )
            except errors.APIError as e:
                if e.code == 503:
                    time.sleep(2)  # Wait 2 seconds before retrying
                    continue
                elif e.code == 404:
                    break  # Skip unavailable models and move to next fallback
                raise
    raise RuntimeError("All Gemini models are currently experiencing high demand. Please try again in a moment.")

if st.button("Generate Answer", type="primary"):
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        st.error("GEMINI_API_KEY not found. Please add it to your .env file.")
    elif question.strip():
        with st.spinner("Generating your answer..."):
            try:
                client = genai.Client(api_key=api_key)
                response = generate_with_retry(client, question)

                st.subheader("AI Response")
                st.write(response.text)

            except Exception as e:
                st.error(f"Something went wrong: {e}")
    else:
        st.warning("Please enter a question first.")
