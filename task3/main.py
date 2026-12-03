import os
import sys
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key or api_key == "your_api_key_here":
    sys.exit("Missing GEMINI_API_KEY in .env")

client = genai.Client(api_key=api_key)

prompt_template = """Classify the support ticket into:
- Category: Billing, Technical, Access/Account, or General
- Priority: Low, Medium, or High

Think through the issue briefly first, then give the final Category and Priority.

Example 1:
Ticket: "I was charged twice for my monthly plan this morning."
Reason: Duplicate charge is a payment issue and needs quick resolution.
Category: Billing
Priority: High

Example 2:
Ticket: "I forgot my password and the reset email isn't arriving."
Reason: User cannot log into their account, blocking access.
Category: Access/Account
Priority: High

Example 3:
Ticket: "The export button on the reports page spins forever and times out."
Reason: A product feature is broken, though the user can still access the app.
Category: Technical
Priority: Medium

Example 4:
Ticket: "Do you offer a student discount on annual plans?"
Reason: Pre-sales question with no urgency or broken functionality.
Category: General
Priority: Low

Now classify this ticket:
Ticket: "{ticket}"
"""

sample_tickets = [
    "My card was declined even though it works everywhere else, can you check my invoice?",
    "I'm locked out of my account after enabling 2FA and I have a client demo in 20 minutes!",
    "This app is completely useless!! Nothing works and I'm losing my mind, fix it NOW!!",
    "I can't log in to my dashboard, and also my last receipt shows the wrong company name.",
    "Where can I find your API rate limits documentation?",
]


def classify(ticket):
    res = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt_template.format(ticket=ticket),
    )
    print(f"\nTicket: {ticket}")
    print(res.text.strip())
    print("-" * 40)


print("Sample Issues:")
for i, t in enumerate(sample_tickets, 1):
    print(f"  {i}. {t}")
print("\nPick a number (1-5), type your own ticket, or type 'exit' to quit.\n")

while True:
    choice = input("Enter choice or ticket: ").strip()
    if not choice:
        continue
    if choice.lower() in {"exit", "quit"}:
        break
    if choice.isdigit() and 1 <= int(choice) <= len(sample_tickets):
        classify(sample_tickets[int(choice) - 1])
    else:
        classify(choice)
