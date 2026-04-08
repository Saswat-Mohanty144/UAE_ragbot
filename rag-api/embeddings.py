import faiss
import numpy as np
import json
import os
import logging
from sentence_transformers import SentenceTransformer
from config import EMBEDDING_MODEL, FAISS_INDEX_PATH, CHUNKS_PATH

logger = logging.getLogger(__name__)

model = SentenceTransformer(EMBEDDING_MODEL)

def get_embeddings(texts: list[str]) -> np.ndarray:
    return model.encode(texts, convert_to_numpy=True, normalize_embeddings=True)

def save_index(index, chunks: list[str]):
    faiss.write_index(index, FAISS_INDEX_PATH)
    with open(CHUNKS_PATH, "w") as f:
        json.dump(chunks, f)
    logger.info(f"Saved FAISS index with {len(chunks)} chunks.")

def load_index():
    if os.path.exists(FAISS_INDEX_PATH) and os.path.exists(CHUNKS_PATH):
        index = faiss.read_index(FAISS_INDEX_PATH)
        with open(CHUNKS_PATH, "r") as f:
            chunks = json.load(f)
        logger.info(f"Loaded FAISS index with {len(chunks)} chunks.")
        return index, chunks
    return None, []

def build_index(chunks: list[str]):
    embeddings = get_embeddings(chunks)
    dim = embeddings.shape[1]
    index = faiss.IndexFlatIP(dim)
    index.add(embeddings)
    save_index(index, chunks)
    return index, chunks

def search(query: str, index, chunks: list[str], top_k: int = 3):
    query_vec = get_embeddings([query])
    distances, indices = index.search(query_vec, top_k)
    results = [chunks[i] for i in indices[0] if i < len(chunks)]
    return results