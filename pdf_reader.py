
from pypdf import PdfReader

# Load PDF
reader = PdfReader("papers/sample.pdf")

# Store extracted text
all_text = ""

# Read every page
for page_number, page in enumerate(reader.pages, start=1):
    text = page.extract_text() or ""
    all_text += text + "\n"

# Save extracted text
with open("extracted_text.txt", "w", encoding="utf-8") as file:
    file.write(all_text)

print("PDF text extracted successfully!")
print("Total pages:", len(reader.pages))
print("Text saved in extracted_text.txt")
