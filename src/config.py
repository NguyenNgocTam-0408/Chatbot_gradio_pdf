import os
from dotenv import load_dotenv

load_dotenv()

FAISS_INDEX_PATH = "faiss_index"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
GEMINI_MODEL = "gemini-2.0-flash"
response_mime_type="application/json"
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200
MAX_HISTORY = 10
