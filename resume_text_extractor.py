
# Resume Keyword Extractor
# Resume Parsing Module

from PyPDF2 import PdfReader
from docx import Document


# Extract text from PDF resumes
def extract_pdf_text(file_path):

    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    return text


# Extract text from DOCX resumes
def extract_docx_text(file_path):

    document = Document(file_path)

    text = ""

    for paragraph in document.paragraphs:
        text += paragraph.text + "\n"

    return text


# Identify file format and extract text
def extract_resume_text(file_path):

    if file_path.lower().endswith(".pdf"):
        return extract_pdf_text(file_path)

    elif file_path.lower().endswith(".docx"):
        return extract_docx_text(file_path)

    else:
        raise ValueError("Unsupported file format. Please use PDF or DOCX.")


# Test the module
if __name__ == "__main__":

    file_path = input("Enter the full path of your resume: ")

    try:
        resume_text = extract_resume_text(file_path)

        print("\n========== EXTRACTED RESUME TEXT ==========")
        print(resume_text)

    except Exception as error:
        print("Error:", error)
