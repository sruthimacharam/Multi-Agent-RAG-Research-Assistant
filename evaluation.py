
import re

def evaluate_answer(answer, sources):
    """
    Evaluate answer generation, source availability,
    and valid page citations.
    """

    if not answer or not answer.strip():
        return {
            "status": "Failed",
            "score": "0/3",
            "source_count": len(sources),
            "checks": {
                "answer_generated": False,
                "sources_available": bool(sources),
                "page_citations_present": False
            }
        }

    # Get valid page numbers from retrieved sources
    available_pages = {
        str(source.get("page_number"))
        for source in sources
        if source.get("page_number") not in (None, "", "Unknown")
    }

    # Find citations such as [Page 3] or Page 3
    cited_pages = set(
        re.findall(
            r"\[?\bpage\s+(\d+)\]?",
            answer,
            flags=re.IGNORECASE
        )
    )

    # Citation must match a retrieved page
    citation_present = bool(cited_pages & available_pages)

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
        "cited_pages": sorted(cited_pages),
        "available_pages": sorted(available_pages),
        "checks": checks
    }
