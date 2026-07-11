import pdfplumber

def extract_text(pdf_path):
    """
    Extract raw text elements from a target PDF document.
    """
    text = ""
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    # Newline character preserves terminal sentence boundaries
                    text += page_text + "\n"
        return text
    except Exception as e:
        print("PDF Processing Error:", e)
        return ""