import re
from src.utils import normalize_date
import json

def extract_invoice_no(text):
    match = re.search(r"invoice\s*(no|#)\s*[:\-]?\s*(\w+)", text, re.IGNORECASE)
    return match.group(2) if match else None

def extract_total(text):
    match = re.search(r"(total payable|total|grand total)\s*[:\-]?\s*(rs\.?\s*)?(\d+)", text, re.IGNORECASE)
    return match.group(3) if match else None

def extract_gst(text):
    match = re.search(r"gst\s*(amount)?\s*[:\-]?\s*(rs\.?\s*)?(\d+)", text, re.IGNORECASE)
    return match.group(3) if match else None

def extract_date(text):
    match = re.search(r"date\s*[:\-]?\s*([a-zA-Z0-9\s\/\-]+)", text, re.IGNORECASE)
    if match:
        return normalize_date(match.group(1))
    return None

def extract_vendor(raw_text):
    lines = raw_text.strip().split("\n")
    return lines[0].strip() if lines else None

def extract_date(text):
    match = re.search(
        r"date\s*[:\-]?\s*([0-9]{1,2}[\s\/\-][A-Za-z]{3,9}[\s\/\-][0-9]{4}|"
        r"[0-9]{1,2}[\-\/][0-9]{1,2}[\-\/][0-9]{4}|"
        r"[0-9]{4}[\-\/][0-9]{1,2}[\-\/][0-9]{1,2})",
        text,
        re.IGNORECASE
    )
    
    if match:
        return normalize_date(match.group(1))
    
    return None


