import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key or api_key == "your_api_key_here":
    sys.exit("Missing GEMINI_API_KEY in .env")

client = genai.Client(api_key=api_key)

config = types.GenerateContentConfig(
    system_instruction="You are a concise, helpful CloudSwift assistant. Keep answers short and clear.",
    temperature=0.7,
)

chat = client.chats.create(model="gemini-2.5-flash", config=config)

print("CloudSwift Chat (type 'exit' or 'quit' to stop)\n")

while True:
    user_input = input("You: ").strip()
    if not user_input:
        continue
    if user_input.lower() in {"exit", "quit"}:
        print("Goodbye!")
        break

    response = chat.send_message(user_input)
    print(f"AI: {response.text}\n")
