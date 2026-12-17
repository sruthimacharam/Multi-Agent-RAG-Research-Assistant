
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings


# Load embedding model
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# Connect to ChromaDB
vector_store = Chroma(
    collection_name="research_papers",
    embedding_function=embedding_model,
    persist_directory="./chroma_db"
)


def extract_pdf_text(file_path):

    reader = PdfReader(file_path)

    pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        if text.strip():
            pages.append({
                "page_number": page_number,
                "text": text
            })

    return pages


def split_text(pages):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    all_chunks = []

    for page in pages:

        chunks = splitter.create_documents(
            [page["text"]],
            metadatas=[{
                "page_number": page["page_number"]
            }]
        )

        all_chunks.extend(chunks)

    return all_chunks


def store_in_vector_db(chunks, paper_id):

    for chunk in chunks:
        chunk.metadata["paper_id"] = paper_id

    vector_store.add_documents(chunks)

    return len(chunks)


def process_pdf(file_path, paper_id):

    pages = extract_pdf_text(file_path)

    if not pages:
        raise ValueError("No readable text found in the PDF.")

    chunks = split_text(pages)

    stored_count = store_in_vector_db(
        chunks,
        paper_id
    )

    return {
        "paper_id": paper_id,
        "total_pages": len(PdfReader(file_path).pages),
        "total_chunks": stored_count,
        "message": "PDF uploaded and processed successfully!"
    }
