import logging
from openai import OpenAI
from config import OPENAI_API_KEY, OPENAI_API_BASE, OPENAI_MODEL, CHUNK_SIZE, CHUNK_OVERLAP, TOP_K
from embeddings import build_index, load_index, search

logger = logging.getLogger(__name__)

client = OpenAI(
    api_key=OPENAI_API_KEY,
    base_url=OPENAI_API_BASE,
)

def chunk_text(text: str) -> list[str]:
    words = text.split()
    chunks = []
    start = 0
    while start < len(words):
        end = start + CHUNK_SIZE
        chunk = " ".join(words[start:end])
        chunks.append(chunk)
        start += CHUNK_SIZE - CHUNK_OVERLAP
    return chunks

def process_pdf_text(text: str):
    chunks = chunk_text(text)
    if not chunks:
        raise ValueError("No text extracted from PDF.")
    build_index(chunks)
    logger.info(f"Indexed {len(chunks)} chunks.")
    return len(chunks)

def answer_query(query: str) -> dict:
    index, chunks = load_index()
    if index is None:
        raise ValueError("No document indexed. Place document.pdf and restart.")

    top_chunks = search(query, index, chunks, top_k=TOP_K)
    context = "\n---\n".join(top_chunks)

    prompt = f"""Context: {context}

Question: {query}

Instruction: Answer ONLY using the context. If answer is not present, say "Not in document". Keep answer under 150 words."""

    response = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[{"role": "user", "content": prompt}],
        max_completion_tokens=200, 
        
    )

    answer = response.choices[0].message.content.strip()
    return {"answer": answer, "sources": top_chunks}