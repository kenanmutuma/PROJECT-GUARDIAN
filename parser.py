from PyPDF2 import PdfReader
from docx import Document

def extract_text(uploaded_file):

    file_name = uploaded_file.name

    # TXT FILES
    if file_name.endswith(".txt"):

        return uploaded_file.read().decode("utf-8")

    # PDF FILES
    elif file_name.endswith(".pdf"):

        pdf = PdfReader(uploaded_file)

        text = ""

        for page in pdf.pages:

            extracted = page.extract_text()

            if extracted:
                text += extracted

        return text

    # DOCX FILES
    elif file_name.endswith(".docx"):

        doc = Document(uploaded_file)

        text = ""

        for paragraph in doc.paragraphs:

            text += paragraph.text + "\n"

        return text

    return ""