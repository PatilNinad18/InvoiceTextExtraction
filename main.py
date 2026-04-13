import pandas as pd
from src.cleaner import clean_text
from src.extractor import *
import json

# Load your dataset
df = pd.read_csv("data/invoice_text_dataset_v2.csv")

final_output = []

for _, row in df.iterrows():
    raw_text = row["raw_text"]
    cleaned = clean_text(raw_text)
    
    data = {
        "invoice_no": extract_invoice_no(cleaned),
        "total": extract_total(cleaned),
        "gst": extract_gst(cleaned),
        "date": extract_date(cleaned),
        "vendor": extract_vendor(raw_text)  # use raw for vendor
    }
    
    final_output.append(data)


print("RAW TEXT:\n", raw_text)
print("CLEANED TEXT:\n", cleaned)
# print(json.dumps(final_output, indent=2))


with open("output/results.json", "w") as f:
    json.dump(final_output,f, indent=2)

print("JSON saved to results.json")