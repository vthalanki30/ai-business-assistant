
# Import the Gemini SDK
from google import genai

# Import the Gemini API key from config.py
from config import GEMINI_API_KEY

# Create the Gemini client
client = genai.Client(api_key=GEMINI_API_KEY)


# Function to send a question to Gemini and get a response
def ask_ai(question):

    # Send the question to the Gemini model
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=question
    )

    # Return the AI-generated response
    return response.text
