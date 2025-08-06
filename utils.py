import PyPDF2
import docx

def extract_text(file):
    if file.name.endswith('.pdf'):
        pdf = PyPDF2.PdfReader(file)
        text = ''.join([page.extract_text() for page in pdf.pages if page.extract_text()])
        return text
    elif file.name.endswith('.docx'):
        doc = docx.Document(file)
        text = '\n'.join([para.text for para in doc.paragraphs])
        return text
    elif file.name.endswith('.txt'):
        return file.read().decode("utf-8")
    else:
        return ""