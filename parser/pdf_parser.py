import fitz  # PyMuPDF


def extract_text_from_pdf(pdf_path):
    """
    Extract text from a text-based PDF using PyMuPDF.
    """

    text = ""

    try:
        document = fitz.open(pdf_path)

        for page in document:
            text += page.get_text()

        document.close()

        return text

    except Exception as e:
        return f"Error: {e}"