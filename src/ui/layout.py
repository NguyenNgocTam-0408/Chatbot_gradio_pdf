import gradio as gr
from src.Services.api_service import process_pdf_files, chat_with_pdfs

def process_files(api_key, pdf_files):
    """Xử lý PDFs"""
    if not pdf_files:
        return "⚠️ Vui lòng upload ít nhất 1 PDF."
    process_pdf_files(pdf_files)
    return "✅ PDFs processed successfully!"


def chat_stream(message, api_key, history):
    """Streaming từng token giống ChatGPT"""
    full_reply = ""
    for token in chat_with_pdfs(message, api_key, stream=True):
        full_reply += token
        yield history + [
            {"role": "user", "content": message},
            {"role": "assistant", "content": full_reply}
        ]



def launch_chat_ui():
    """Giao diện chatbot dạng dọc"""
    with gr.Blocks(theme="soft") as demo:
        gr.Markdown("<h1 style='text-align:center'>Trợ lý TomTiz (RAG)</h1>")

        api_key = gr.Textbox(label="🔑 Google API Key", placeholder="Nhập API key...", type="password")
        pdfs = gr.File(label="📄 Upload PDF(s)", file_count="multiple", file_types=[".pdf"])
        process_btn = gr.Button("⚙️ Process PDFs")
        status = gr.Markdown("")

        process_btn.click(process_files, inputs=[api_key, pdfs], outputs=status)

        chatbot = gr.Chatbot(label="💬 Chat với PDF", height=500, type="messages", render_markdown=True)

        msg = gr.Textbox(placeholder="Nhập câu hỏi về nội dung PDF...", label="Câu hỏi")
        send_btn = gr.Button("Gửi")
        
        clear_btn = gr.Button("Xóa đoạn chat")
        send_btn.click(
            chat_stream,
            inputs=[msg, api_key, chatbot],
            outputs=chatbot,
            queue=True
        )
        clear_btn.click(lambda: None, None, chatbot, queue=False)

    demo.queue()
    return demo
