from langchain_community.vectorstores import FAISS
import os
from src.config import FAISS_INDEX_PATH
from src.modules.embeding_model import get_embeddings

def create_vector_store(chunks):
    embeddings = get_embeddings()
    vector_store = FAISS.from_texts(chunks, embedding=embeddings)
    vector_store.save_local(FAISS_INDEX_PATH)

def load_vector_store():
    embeddings = get_embeddings()
    if not os.path.exists(FAISS_INDEX_PATH):
        return None
    return FAISS.load_local(FAISS_INDEX_PATH, embeddings, allow_dangerous_deserialization=True)
