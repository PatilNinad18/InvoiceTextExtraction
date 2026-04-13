from datetime import datetime

def normalize_date(date_str):
    formats = [
        "%Y-%m-%d",
        "%d-%m-%Y",
        "%d/%m/%Y",
        "%d %B %Y",
        "%d %b %Y"
    ]


    for fmt in formats :
        try:
            return datetime.strptime(date_str.strip(), fmt).strftime("%Y-%m-%d")

        except:
            continue

    return None