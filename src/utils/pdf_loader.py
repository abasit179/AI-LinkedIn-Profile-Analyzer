from pypdf import PdfReader
import io

def load_pdf_text(file_obj):
    """
    Extracts raw text from a PDF file object.
    """
    try:
        reader = PdfReader(file_obj)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text
    except Exception as e:
        return f"Error reading PDF: {str(e)}"
