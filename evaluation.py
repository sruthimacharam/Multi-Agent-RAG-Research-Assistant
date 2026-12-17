
def evaluate_answer(answer, sources):
    """
    Basic evaluation of RAG answer grounding.
    Checks whether an answer has supporting retrieved sources.
    """

    if not answer or not answer.strip():
        return {
            "status": "Failed",
            "source_count": len(sources),
            "checks": {
                "answer_generated": False,
                "sources_available": bool(sources),
                "page_citations_present": False
            }
        }

    answer_lower = answer.lower()

    citation_present = "[page" in answer_lower or "page " in answer_lower

    checks = {
        "answer_generated": True,
        "sources_available": bool(sources),
        "page_citations_present": citation_present
    }

    passed = sum(checks.values())

    return {
        "status": "Passed" if passed == 3 else "Needs Improvement",
        "score": f"{passed}/3",
        "source_count": len(sources),
        "checks": checks
    }
