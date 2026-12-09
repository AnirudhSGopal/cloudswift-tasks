# Day 06 - PDF Parsing & Smart Chunking

Extracts text page-by-page from CloudSwift SOP PDFs using `pymupdf`, splits it into overlapping chunks without cutting sentences mid-thought, and attaches `filename` and `page_number` metadata.

## How to run

```bash
pip install pymupdf
python main.py
```
