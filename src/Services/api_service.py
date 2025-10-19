from src.modules.document_loader import load_pdfs
from src.modules.text_splitter import split_text
from src.modules.vectorstore_model import create_vector_store, load_vector_store
from src.modules.rag_pipeline import get_qa_chain
from src.utils.helper import add_to_history, format_chat_history

chat_history = []  # lưu toàn cục

# --- Xử lý PDF ---
def process_pdf_files(pdf_docs):
    text = load_pdfs(pdf_docs)
    chunks = split_text(text)
    create_vector_store(chunks)
    return "✅ PDF files processed successfully!"


# --- Chat với PDFs (có streaming) ---
def chat_with_pdfs(message, api_key, stream=False):
    """
    Nếu stream=False: trả toàn bộ tin nhắn một lần
    Nếu stream=True: yield từng phần câu trả lời (dành cho Gradio streaming)
    """
    global chat_history

    # Load vectorstore
    db = load_vector_store()
    if db is None:
        warning_msg = "⚠️ Bạn cần tải và xử lý PDF trước khi chat nhé!"
        return [{"role": "assistant", "content": warning_msg}] if not stream else (yield warning_msg)

    # Tạo chuỗi RAG chain
    chain = get_qa_chain(api_key)
    docs = db.similarity_search(message)

    # Streaming mode
    if stream:
        # Một số LLM (như Gemini hoặc GPT) hỗ trợ stream output
        # Giả định chain.llm có hàm .stream() hoặc generator tương tự
        response_text = ""
        try:
            for chunk in chain.llm.stream({"input_documents": docs, "question": message}):
                token = getattr(chunk, "text", "") or getattr(chunk, "content", "")
                response_text += token
                yield token  # Trả từng token cho UI hiển thị dần
        except Exception as e:
            yield f"[Streaming error: {str(e)}]"
        
        # Lưu lịch sử sau khi stream xong
        chat_history.append({"role": "user", "content": message})
        chat_history.append({"role": "assistant", "content": response_text})

    # Non-stream mode (truyền thống)
    else:
        response = chain({"input_documents": docs, "question": message}, return_only_outputs=True)
        answer = response["output_text"]

        chat_history.append({"role": "user", "content": message})
        chat_history.append({"role": "assistant", "content": answer})

        return chat_history
