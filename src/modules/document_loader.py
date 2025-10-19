from PyPDF2 import PdfReader

def load_pdfs(pdf_docs):
    text = ""
    for pdf in pdf_docs:
        pdf_reader = PdfReader(pdf.name)
        for page in pdf_reader.pages:
            text += page.extract_text()
    return text
