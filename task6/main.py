from pathlib import Path
import pymupdf

CHUNK_SIZE = 500
CHUNK_OVERLAP = 100


def split_text(text, chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    text = " ".join(text.split())
    if not text:
        return []

    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        if end >= len(text):
            chunks.append(text[start:])
            break

        # Prefer breaking at a sentence boundary, then a space
        cut = max(text.rfind(". ", start, end), text.rfind("? ", start, end), text.rfind("! ", start, end))
        if cut > start + chunk_size // 2:
            end = cut + 1
        else:
            space = text.rfind(" ", start, end)
            if space > start:
                end = space

        chunks.append(text[start:end].strip())
        next_start = max(end - overlap, start + 1)
        space = text.find(" ", next_start)
        start = space + 1 if space != -1 and space < end else next_start

    return chunks


pdf_dir = Path(__file__).parent / "pdfs"
pdf_files = sorted(pdf_dir.glob("*.pdf"))

all_chunks = []
total_pages = 0

print("Chunk Statistics:")
for pdf_path in pdf_files:
    doc = pymupdf.open(pdf_path)
    file_pages = len(doc)
    total_pages += file_pages
    file_chunks = 0

    for page_num, page in enumerate(doc, start=1):
        for chunk_text in split_text(page.get_text()):
            all_chunks.append({
                "filename": pdf_path.name,
                "page_number": page_num,
                "text": chunk_text,
            })
            file_chunks += 1

    print(f"  {pdf_path.name}: {file_pages} pages, {file_chunks} chunks")

avg_len = sum(len(c["text"]) for c in all_chunks) / len(all_chunks) if all_chunks else 0
print(f"\nTotal pages: {total_pages}")
print(f"Total chunks: {len(all_chunks)}")
print(f"Average chunk length: {avg_len:.1f} chars")

print("\nSample Chunks:")
for i, chunk in enumerate(all_chunks[:3], start=1):
    print(f"\n--- Chunk {i} ({chunk['filename']}, page {chunk['page_number']}) ---")
    print(chunk["text"])
