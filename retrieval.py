
from langchain_ollama import ChatOllama
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

from agents import run_all_agents
from evaluation import evaluate_answer

from contextlib import redirect_stdout
from io import StringIO


# ---------------- EMBEDDING MODEL ----------------

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# ---------------- VECTOR DATABASE ----------------

vector_store = Chroma(
    collection_name="research_papers",
    embedding_function=embedding_model,
    persist_directory="./chroma_db"
)


# ---------------- LOCAL LLM ----------------

llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0,
    num_predict=600
)


# ---------------- QUESTION ANSWERING ----------------

def analyze_question(query, paper_id):

    results = vector_store.similarity_search(
        query,
        k=5,
        filter={"paper_id": paper_id}
    )

    if not results:
        return {
            "question": query,
            "paper_id": paper_id,
            "answer": "No relevant information found.",
            "retrieved_chunks": 0,
            "sources": [],
            "agent_analysis": "",
            "evaluation": evaluate_answer("", [])
        }

    context = "\n\n".join(
        [
            f"[Page {doc.metadata.get('page_number', 'Unknown')}]\n"
            f"{doc.page_content}"
            for doc in results
        ]
    )

    prompt = f"""
You are an expert research paper assistant.

Answer using ONLY the supplied context.

Rules:
- Do not invent facts.
- Cite page numbers for factual claims.
- If information is unavailable, say:
  Not mentioned in the provided context.
- Be clear and concise.

Context:
{context}

Question:
{query}

Answer:
"""

    response = llm.invoke(prompt)

    # Run analysis agents
    agent_output = StringIO()

    with redirect_stdout(agent_output):
        run_all_agents(context)

    # Prepare source information
    sources = []

    for i, doc in enumerate(results):

        sources.append({
            "chunk": i + 1,
            "page_number": doc.metadata.get(
                "page_number", "Unknown"
            ),
            "content": doc.page_content
        })

    # Evaluate generated answer
    evaluation = evaluate_answer(
        response.content,
        sources
    )

    return {
        "question": query,
        "paper_id": paper_id,
        "answer": response.content,
        "retrieved_chunks": len(results),
        "sources": sources,
        "agent_analysis": agent_output.getvalue(),
        "evaluation": evaluation
    }


# ---------------- PAPER COMPARISON ----------------

def compare_papers(paper_id_1, paper_id_2):

    paper1_results = vector_store.similarity_search(
        "research objective methodology results limitations",
        k=2,
        filter={"paper_id": paper_id_1}
    )

    paper2_results = vector_store.similarity_search(
        "research objective methodology results limitations",
        k=2,
        filter={"paper_id": paper_id_2}
    )

    if not paper1_results or not paper2_results:
        return {
            "error": "One or both papers have no retrievable content."
        }

    paper1_context = "\n\n".join(
        [
            f"[Page {doc.metadata.get('page_number', 'Unknown')}]\n"
            f"{doc.page_content}"
            for doc in paper1_results
        ]
    )

    paper2_context = "\n\n".join(
        [
            f"[Page {doc.metadata.get('page_number', 'Unknown')}]\n"
            f"{doc.page_content}"
            for doc in paper2_results
        ]
    )

    prompt = f"""
You are an academic research comparison assistant.

Compare these two papers using ONLY their contexts.

PAPER 1:
{paper1_context}

PAPER 2:
{paper2_context}

Create a concise report under 400 words.

Include:
1. Research objectives
2. Dataset comparison
3. Methodology comparison
4. Models and algorithms
5. Evaluation metrics
6. Results comparison
7. Limitations
8. Key differences
9. Overall analysis

Rules:
- Clearly distinguish Paper 1 and Paper 2.
- Cite page numbers for factual claims.
- Do not invent information.
- If something is unavailable, say so.
- Use concise bullet points.
"""

    response = llm.invoke(prompt)

    return {
        "paper_1_id": paper_id_1,
        "paper_2_id": paper_id_2,
        "paper_1_chunks_retrieved": len(paper1_results),
        "paper_2_chunks_retrieved": len(paper2_results),
        "comparison_report": response.content
    }


# ---------------- RESEARCH GAP DETECTION ----------------

def detect_research_gaps(paper_id_1, paper_id_2):

    paper1 = vector_store.similarity_search(
        "research limitations challenges future work",
        k=3,
        filter={"paper_id": paper_id_1}
    )

    paper2 = vector_store.similarity_search(
        "research limitations challenges future work",
        k=3,
        filter={"paper_id": paper_id_2}
    )

    if not paper1 or not paper2:
        return {
            "error": "One or both papers have no retrievable content."
        }

    context1 = "\n\n".join(
        [
            f"[Page {doc.metadata.get('page_number', 'Unknown')}]\n"
            f"{doc.page_content}"
            for doc in paper1
        ]
    )

    context2 = "\n\n".join(
        [
            f"[Page {doc.metadata.get('page_number', 'Unknown')}]\n"
            f"{doc.page_content}"
            for doc in paper2
        ]
    )

    prompt = f"""
You are an academic research gap analysis assistant.

PAPER 1:
{context1}

PAPER 2:
{context2}

Identify:

1. Limitations explicitly mentioned by authors.
2. Research areas not addressed by either paper.
3. Differences in research scope.
4. Potential future research opportunities.

Rules:
- Distinguish author-stated limitations from your own suggestions.
- Cite page numbers where possible.
- Do not invent facts.
- Keep the report concise.
- Mention when information is unavailable.
"""

    response = llm.invoke(prompt)

    return {
        "paper_1_id": paper_id_1,
        "paper_2_id": paper_id_2,
        "research_gaps": response.content
    }
