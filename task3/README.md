# Day 03 - Support Ticket Classifier

Classifies support tickets into Category (`Billing`, `Technical`, `Access/Account`, `General`) and Priority (`Low`, `Medium`, `High`) using few-shot + chain-of-thought prompting with `google-genai`.

## How to run

```bash
pip install -r requirements.txt
cp .env.example .env
```

Add your Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey) to `.env`, then run:

```bash
python main.py
```
