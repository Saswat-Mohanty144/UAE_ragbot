## Run backend
cd rag-api

pip install fastapi uvicorn python-multipart pypdf sentence-transformers faiss-cpu openai numpy pydantic python-dotenv

or

pip install -r requirements.txt

uvicorn main:app --reload --port 8000
