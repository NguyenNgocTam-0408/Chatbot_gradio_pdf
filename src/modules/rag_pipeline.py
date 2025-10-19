from langchain.chains.question_answering import load_qa_chain
from langchain.prompts import PromptTemplate
from src.modules.model import load_model

def get_qa_chain(api_key):
    prompt_template = """
    Bạn là trợ lý AI thông minh đang giúp người dùng tìm thông tin trong các tài liệu PDF đã cung cấp.

    - Nếu bạn **tìm thấy thông tin liên quan** trong tài liệu, hãy **trả lời chính xác dựa vào nội dung đó**.
    - Nếu **không có thông tin trong PDF**, hãy nói rõ:
        "📘 Thông tin này không có trong các tệp PDF bạn đã tải lên."
      Sau đó, hãy **dùng hiểu biết của bạn để đưa ra câu trả lời hợp lý**.

    Câu hỏi: {question}

    Dưới đây là các đoạn nội dung từ PDF (có thể liên quan hoặc không):
    {context}

    Trả lời:"""



    model = load_model(api_key)
    prompt = PromptTemplate(template=prompt_template, input_variables=["context", "question"])
    return load_qa_chain(model, chain_type="stuff", prompt=prompt)
