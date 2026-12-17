from langchain_text_splitters import RecursiveCharacterTextSplitter

# Read extracted text
with open("extracted_text.txt", "r", encoding="utf-8") as file:
    text = file.read()

# Create a text splitter
splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

# Split the text
chunks = splitter.split_text(text)

# Display results
print("Total chunks:", len(chunks))

print("\nFirst chunk:\n")
print(chunks[0])