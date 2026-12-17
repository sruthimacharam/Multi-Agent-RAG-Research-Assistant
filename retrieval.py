
from langchain_ollama import ChatOllama
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

from evaluation import evaluate_answer


# -----------------------------
# 1. EMBEDDING MODEL
# -----------------------------

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# -----------------------------
# 2. VECTOR DATABASE
# -----------------------------

vector_store = Chroma(
    collection_name="research_papers",
    embedding_function=embedding_model,
    persist_directory="./chroma_db"
)


# -----------------------------
# 3. LOCAL LLM
# -----------------------------

llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0,
    num_predict=250,
    keep_alive="10m"
)


# -----------------------------
# HELPER: FORMAT SOURCES
# -----------------------------

def format_sources(results):
    sources = []

    for i, doc in enumerate(results):
        sources.append({
            "chunk": i + 1,
            "page_number": doc.metadata.get(
                "page_number", "Unknown"
            ),
            "content": doc.page_content
        })

    return sources


def build_context(results):
    return "\n\n".join(
        [
            f"[Page {doc.metadata.get('page_number', 'Unknown')}]\n"
            f"{doc.page_content}"
            for doc in results
        ]
    )


# -----------------------------
# 4. NORMAL QUESTION ANSWERING
# -----------------------------

def analyze_question(query, paper_id):

    results = vector_store.similarity_search(
        query,
        k=3,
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

    context = build_context(results)

    print("\n========== RETRIEVED CONTEXT ==========")
    print(context)
    print("=======================================\n")

   
    prompt = f"""
You are an academic research paper assistant.

Answer the question using ONLY the supplied context.

IMPORTANT INSTRUCTIONS:
1. Read all the context carefully before answering.
2. If the context contains relevant information, answer using it.
3. Add a page citation to every factual point.
4. Use the exact citation format: [Page 3].
5. Only use page numbers shown in the context.
6. Do not say information is missing if relevant evidence
   is present in the context.
7. If the context genuinely does not contain the answer,
   say: Not mentioned in the provided context.
8. Never invent information.

CONTEXT:
{context}

QUESTION:
{query}

Write a clear, concise answer with page citations.

ANSWER:
"""


    response = llm.invoke(prompt)

    answer = response.content

    sources = format_sources(results)

    evaluation = evaluate_answer(
        answer,
        sources
    )

    return {
        "question": query,
        "paper_id": paper_id,
        "answer": answer,
        "retrieved_chunks": len(results),
        "sources": sources,
        "agent_analysis": "",
        "evaluation": evaluation
    }


# -----------------------------
# 5. RESEARCH PAPER COMPARISON
# -----------------------------

def compare_papers(paper_id_1, paper_id_2):

    query = (
        "research objective methodology dataset "
        "experiments results limitations conclusion"
    )

    results_1 = vector_store.similarity_search(
        query,
        k=4,
        filter={"paper_id": paper_id_1}
    )

    results_2 = vector_store.similarity_search(
        query,
        k=4,
        filter={"paper_id": paper_id_2}
    )

    if not results_1 or not results_2:
        return {
            "comparison_report":
            "Unable to compare papers. Please ensure both papers "
            "are uploaded and contain readable text."
        }

    context_1 = build_context(results_1)
    context_2 = build_context(results_2)

    prompt = f"""
You are an expert academic research analyst.

Compare the following two research papers using ONLY
the supplied information.

PAPER 1:
{context_1}

PAPER 2:
{context_2}

Prepare a structured comparison covering:

1. Research objectives
2. Problem statements
3. Methodologies
4. Datasets
5. Techniques and algorithms
6. Experimental results
7. Strengths
8. Limitations
9. Future research opportunities

Rules:
- Do not invent information.
- Clearly distinguish the two papers.
- Mention page numbers when available.
- If information is unavailable, state that.
- Keep the report within 800 words.

COMPARISON REPORT:
"""

    response = llm.invoke(prompt)

    return {
        "comparison_report": response.content
    }


# -----------------------------
# 6. RESEARCH GAP DETECTION
# -----------------------------

def detect_research_gaps(paper_id_1, paper_id_2):

    query = (
        "research limitations challenges future work "
        "unanswered questions unresolved problems"
    )

    results_1 = vector_store.similarity_search(
        query,
        k=5,
        filter={"paper_id": paper_id_1}
    )

    results_2 = vector_store.similarity_search(
        query,
        k=5,
        filter={"paper_id": paper_id_2}
    )

    if not results_1 or not results_2:
        return {
            "research_gaps":
            "Unable to detect research gaps. Please ensure both "
            "papers are uploaded and contain readable text."
        }

    context_1 = build_context(results_1)
    context_2 = build_context(results_2)

    prompt = f"""
You are an academic research gap analysis assistant.

Analyze the following two research papers and identify
potential research gaps using ONLY the supplied context.

PAPER 1:
{context_1}

PAPER 2:
{context_2}

Analyze:

1. Limitations explicitly mentioned by the authors.
2. Research areas not adequately addressed.
3. Differences in research scope.
4. Unanswered research questions.
5. Potential future research directions.

Rules:
1. Do not invent facts.
2. Every factual claim must include an inline citation
   using this exact format: [Page 3].
3. Only cite page numbers provided in the context.
4. If information is unavailable, say:
   Not mentioned in the provided context.
5. Keep the answer clear and concise.
6. Do not use outside knowledge.

RESEARCH GAP ANALYSIS:
"""

    response = llm.invoke(prompt)

    return {
        "research_gaps": response.content
    }
