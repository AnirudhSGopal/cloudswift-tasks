import os
import sys
from dotenv import load_dotenv
from google import genai

# Change this if you get a 404 "model not found" error.
# Check AI Studio for the current model names.
MODEL = "gemini-2.5-flash"

load_dotenv()  # reads GEMINI_API_KEY from the .env file

api_key = os.getenv("GEMINI_API_KEY")
if not api_key or api_key == "your_api_key_here":
    sys.exit("GEMINI_API_KEY not found. Copy .env.example to .env and paste your key.")

client = genai.Client(api_key=api_key)

prompt = "Explain how AI works in simple terms, in 3 sentences."
print(f"Prompt: {prompt}\n")

response = client.models.generate_content(model=MODEL, contents=prompt)
print(response.text)
