import re

def extract_experience(resume_text):
    """
    Extracts the total numerical years of experience from raw resume text layers.
    Returns an integer (e.g., 2, 5, 0).
    """
    if not resume_text:
        return 0

    # Comprehensive regex patterns to catch various experience formats
    experience_patterns = [
        r'(\d+)\+?\s*(?:years?|yrs?)\s*(?:of\s*)?(?:work\s*|professional\s*)?experience',
        r'(?:work|professional)\s*experience\s*[:|-]?\s*(\d+)\+?\s*(?:years?|yrs?)',
        r'total\s*experience\s*[:|-]?\s*(\d+)\+?\s*(?:years?|yrs?)'
    ]
    
    detected_years = 0
    
    for pattern in experience_patterns:
        # Search line-by-line or globally across the text block
        matches = re.findall(pattern, resume_text, re.IGNORECASE)
        for match in matches:
            try:
                # Convert the matched string digit to an integer
                years = int(match)
                if years > detected_years:
                    detected_years = years
            except ValueError:
                continue
                
    # Safeguard against extreme outliers/formatting anomalies (e.g., matching a phone number fragment)
    if detected_years > 40:
        return 0

    return detected_years