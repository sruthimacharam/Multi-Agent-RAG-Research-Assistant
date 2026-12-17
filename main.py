
import os
from dotenv import load_dotenv
from google import genai

# Load API key from .env file
load_dotenv()

# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found. Check your .env file.")

# Create Gemini client
client = genai.Client(api_key=api_key)

# Get question from user
while True:
    question = input("\nAsk me anything (type exit to stop): ")

    if question.lower() == "exit":
        break

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=question
    )

    print("\nAI Response:")
    print(response.text)
