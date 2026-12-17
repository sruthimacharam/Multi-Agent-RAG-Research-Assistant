
from langchain_huggingface import HuggingFaceEmbeddings

# Load the embedding model
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

print("Embedding model loaded successfully!")

# Read extracted text
with open("extracted_text.txt", "r", encoding="utf-8") as file:
    text = file.read()

# Generate chunks
from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks = splitter.split_text(text)

# Convert chunks into embeddings
vectors = embedding_model.embed_documents(chunks)

print("Total chunks:", len(chunks))
print("Total embeddings:", len(vectors))
print("Vector dimensions:", len(vectors[0]))
