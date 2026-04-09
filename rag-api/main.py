import logging
import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pypdf import PdfReader
from rag import process_pdf_text, answer_query
from config import PDF_PATH, FAISS_INDEX_PATH, CHUNKS_PATH

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="RAG API",
    description="Ask questions about the document using RAG + GPT",
    version="1.0.0"
)
#cors added here as of 9/4/26
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class QueryRequest(BaseModel):
    query: str

    model_config = {
        "json_schema_extra": {
            "examples": [{"query": "What is this document about?"}]
        }
    }

def extract_and_index(pdf_path: str):
    with open(pdf_path, "rb") as f:
        reader = PdfReader(f)
        text = ""
        for page in reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted + "\n"
    if not text.strip():
        raise ValueError("Could not extract text from PDF.")
    return process_pdf_text(text)

@app.on_event("startup")
async def startup_index():
    from embeddings import load_index
    index, chunks = load_index()

    if index is not None and len(chunks) > 0:
        logger.info(f"Index already exists with {len(chunks)} chunks. Ready.")
        return

    if not os.path.exists(PDF_PATH):
        logger.error(f"No PDF found at '{PDF_PATH}'. Add it and restart.")
        return

    logger.info(f"Indexing '{PDF_PATH}' for the first time...")
    num_chunks = extract_and_index(PDF_PATH)
    logger.info(f"Done. {num_chunks} chunks indexed.")

@app.post("/query", summary="Ask a question about the document")
async def query_document(request: QueryRequest):
    if not request.query.strip():
        raise HTTPException(status_code=400, detail="Query cannot be empty.")
    try:
        result = answer_query(request.query)
        return result
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        logger.error(f"Query error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/reindex", summary="Force re-index after replacing document.pdf")
async def reindex():
    for f in [FAISS_INDEX_PATH, CHUNKS_PATH]:
        if os.path.exists(f):
            os.remove(f)
    if not os.path.exists(PDF_PATH):
        raise HTTPException(status_code=404, detail=f"No PDF at '{PDF_PATH}'.")
    try:
        num_chunks = extract_and_index(PDF_PATH)
        return {"message": "Re-indexed successfully.", "chunks_created": num_chunks}
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))

@app.get("/health")
def health():
    return {"status": "ok"}