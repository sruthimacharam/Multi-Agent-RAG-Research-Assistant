from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

# Load embedding model
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

print("Embedding model loaded!")

# Read extracted text
with open("extracted_text.txt", "r", encoding="utf-8") as file:
    text = file.read()

# Create chunks
from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks = splitter.split_text(text)

# Store chunks in ChromaDB
vector_store = Chroma(
    collection_name="research_papers",
    embedding_function=embedding_model,
    persist_directory="./chroma_db"
)

# Clear old records before inserting fresh chunks
vector_store.reset_collection()

# Add chunks with unique IDs
ids = [f"chunk_{i}" for i in range(len(chunks))]

vector_store.add_texts(
    texts=chunks,
    ids=ids
)

print("Chunks stored successfully!")
print("Stored records:", vector_store._collection.count())
print("Chunks stored successfully in ChromaDB!")
print("Total chunks stored:", len(chunks))

# Verify stored data
results = vector_store.get()

print("Stored records:", len(results["ids"]))
print("Collection count:", vector_store._collection.count())