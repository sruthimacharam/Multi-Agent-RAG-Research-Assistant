# Multi-Agent RAG System for Research Paper Analysis

An AI-powered research assistant that uses Retrieval-Augmented Generation (RAG), multiple specialized analysis agents, and local LLMs to help users understand and compare research papers.

## Overview

The Multi-Agent RAG System for Research Paper Analysis allows users to upload academic research papers, ask questions about their contents, compare multiple papers, and identify potential research gaps.

The system uses local language models through Ollama, vector embeddings, and ChromaDB to retrieve relevant information and generate context-grounded responses.

## Key Features

- **PDF Processing:** Extracts text from uploaded research papers.
- **Document Chunking:** Splits documents into smaller overlapping chunks.
- **Semantic Search:** Retrieves relevant document chunks using vector embeddings.
- **Question Answering:** Answers questions using retrieved research paper content.
- **Multi-Agent Analysis:** Uses specialized agents for summary, methodology, evaluation, and critical analysis.
- **Research Paper Comparison:** Compares objectives, methodologies, datasets, results, and limitations.
- **Research Gap Detection:** Identifies author-stated limitations and potential future research opportunities.
- **Answer Quality Evaluation:** Performs basic structural checks on generated answers.
- **Report Downloads:** Allows users to download comparison and research gap reports.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Backend | FastAPI |
| LLM | Ollama |
| Local Model | Qwen 2.5 3B |
| Embeddings | Sentence Transformers |
| Vector Database | ChromaDB |
| PDF Extraction | PyPDF |
| Text Chunking | LangChain |
| API Communication | REST API |

## System Architecture

1. User uploads research papers through Streamlit.
2. FastAPI receives the PDF files.
3. PyPDF extracts the document text.
4. LangChain splits the extracted text into chunks.
5. Sentence Transformers generates vector embeddings.
6. ChromaDB stores the embeddings and document metadata.
7. User questions are converted into semantic searches.
8. Relevant chunks are retrieved from ChromaDB.
9. Ollama generates context-grounded responses.
10. Specialized agents provide additional research analysis.
11. Evaluation checks and downloadable reports are presented through Streamlit.


![System Architecture](docs/architecture.png)
## Project Structure

```text
AI_Research_Intelligence_Agent/
│
├── agents.py
├── api.py
├── evaluation.py
├── frontend.py
├── paper_library.py
├── retrieval.py
├── upload.py
│
├── papers/
├── uploaded_papers/
├── chroma_db/
│
├── requirements.txt
└── README.md
```

Generated folders and files may vary depending on your local setup.

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI_Research_Intelligence_Agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install and start Ollama

Install Ollama from:

https://ollama.com/

Download the model:

```bash
ollama pull qwen2.5:3b
```

### 5. Start the FastAPI backend

```bash
uvicorn api:app --reload
```

API documentation:

http://127.0.0.1:8000/docs

### 6. Start the Streamlit frontend

Open a second terminal and run:

```bash
streamlit run frontend.py
```

## Usage

1. Open the Streamlit application.
2. Upload one or more research papers in PDF format.
3. View uploaded documents in the Paper Library.
4. Ask questions about an individual paper.
5. Compare two research papers.
6. Detect potential research gaps.
7. Download generated comparison and research gap reports.

## Evaluation

The system includes basic structural evaluation checks for generated answers:

- Answer generation status.
- Availability of retrieved sources.
- Presence of page citation indicators.

These checks do not independently establish factual correctness or citation accuracy.

## Future Improvements

- Advanced retrieval strategies.
- More comprehensive answer evaluation.
- Improved multi-agent orchestration.
- Better citation verification.
- Automated testing and performance optimization.
- Cloud deployment.

## Project Goal

To develop an intelligent, locally runnable research assistant that simplifies academic paper analysis through retrieval-augmented generation and specialized AI agents.
## 📸 Project Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Paper Library
![Paper Library](screenshots/paper-library.png)

### Ask Questions
![Ask Questions](screenshots/ask-questions.png)

### Compare Papers
![Compare Papers](screenshots/compare-papers.png)

### Research Gap Detection
![Research Gap Detection](screenshots/research-gaps.png)
---

**Note:** This project is developed as a portfolio project to demonstrate practical skills in Generative AI, RAG, LLM integration, backend development, and multi-agent systems.
