from ddgs import DDGS


def duckduckgo_search(query: str) -> dict:
    """Search the web using DuckDuckGo for up-to-date travel information.

    Args:
        query: The search query string.

    Returns:
        A dictionary containing search status and matching results.
    """
    try:
        results = DDGS(timeout=5).text(
            query,
            max_results=5,
            backend="duckduckgo,startpage,yahoo",
        )
        return {"status": "success", "results": results}
    except Exception as exc:
        return {"status": "error", "error_message": str(exc)}
