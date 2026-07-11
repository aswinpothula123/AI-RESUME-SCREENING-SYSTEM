import re

def clean_text(text):
    """
    Clean, normalize, and strip noise out of raw text.
    """
    if not text:
        return ""

    text = text.lower()
    
    # Sanitize dynamic personal link layers to keep criteria matching distinct
    text = re.sub(r"http\S+|www\S+", " ", text)
    text = re.sub(r"\S+@\S+", " ", text)
    text = re.sub(r"\+?\d[\d\s\-]{8,}\d", " ", text)
    
    # Strip special punctuation but preserve text characters
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    
    return text.strip()