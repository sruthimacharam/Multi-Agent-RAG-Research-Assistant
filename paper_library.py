
import json
import os

LIBRARY_FILE = "paper_library.json"


def load_papers():
    if not os.path.exists(LIBRARY_FILE):
        return []

    try:
        with open(LIBRARY_FILE, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_paper(paper_id, filename, pages, chunks):
    papers = load_papers()

    # Prevent duplicate paper IDs
    if any(p["paper_id"] == paper_id for p in papers):
        return

    papers.append({
        "paper_id": paper_id,
        "filename": filename,
        "pages": pages,
        "chunks": chunks
    })

    with open(LIBRARY_FILE, "w") as file:
        json.dump(papers, file, indent=4)
