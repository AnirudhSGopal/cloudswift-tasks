# Day 04 - Structured Outputs with Pydantic

Extracts structured candidate profiles from resume text into validated JSON using `pydantic` and `google-genai`.

## How to run

```bash
pip install -r requirements.txt
cp .env.example .env
```

Add your Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey) to `.env`, then run:

```bash
python main.py
```
