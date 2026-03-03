from services.arxiv_service import fetch_papers


def literature_search(topic: str):
    """
    Literature Search Agent
    ONLY responsible for fetching papers.
    """
    return fetch_papers(topic, max_results=5)
