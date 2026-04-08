from dotenv import load_dotenv
import os

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_API_BASE = os.getenv("OPENAI_API_BASE")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-5-nano")
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
PDF_PATH = os.getenv("PDF_PATH", "UAE_lblaw.pdf")

CHUNK_SIZE = 350
CHUNK_OVERLAP = 50

FAISS_INDEX_PATH = "faiss_index.bin"
CHUNKS_PATH = "chunks.json"

TOP_K = 3