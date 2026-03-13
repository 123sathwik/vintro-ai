from ddgs import DDGS

def search_internet(query):
    """
    Searches the internet using DuckDuckGo and returns top results.
    """
    results = []
    with DDGS() as ddgs:
        for r in ddgs.text(query, max_results=5):
            results.append({
                "title": r["title"],
                "link": r["href"],
                "snippet": r["body"]
            })
    return results
