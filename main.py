import os
import sys
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key or api_key == "your_api_key_here":
    sys.exit("Missing GEMINI_API_KEY in .env")

client = genai.Client(api_key=api_key)

prompt = input("Prompt: ").strip()
if not prompt:
    sys.exit("No prompt entered.")

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt,
)
print(f"\n{response.text}")
