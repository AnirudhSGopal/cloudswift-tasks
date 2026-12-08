# Day 05 - Text Embeddings & Semantic Search

Embeds 20 CloudSwift IT/cloud FAQs using `gemini-embedding-001` and finds the top-3 closest matches for any user question via cosine similarity.

## How to run

```bash
pip install -r requirements.txt
cp .env.example .env
```

Add your Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey) to `.env`, then run:

```bash
python main.py
```
