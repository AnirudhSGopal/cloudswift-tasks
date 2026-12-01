# Hello Gemini

First Gemini API call in Python using the `google-genai` SDK.

## Setup

1. Get a free API key: https://aistudio.google.com/apikey
2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. Create your `.env` file:
   ```bash
   cp .env.example .env          # Windows: copy .env.example .env
   ```
   Then open `.env` and replace `your_api_key_here` with your real key.
4. Run:
   ```bash
   python main.py
   ```

`.env` is listed in `.gitignore`, so your key is never pushed to GitHub.
