from tools.internet.search_engine import search_internet
from observability.live_stream.event_bus import publish_event

def research_topic(query):
    """
    Coordinates internet search and returns a summarized context of snippets.
    Triggers Autonomous Research mode for deep scanning if keywords match.
    """
    publish_event({"stage": "internet_search", "query": query, "status": "running"})
    
    query_lower = query.lower()
    if any(kw in query_lower for kw in ["research", "latest", "news", "report"]):
        from agents.research.autonomous_researcher import AutonomousResearcher
        researcher = AutonomousResearcher()
        research_data = researcher.research(query)
        publish_event({"stage": "autonomous_research", "status": "completed"})
        return research_data # Return the dict with summary and sources
    
    search_results = search_internet(query)
    
    # Generic search result processing
    docs = []
    sources = []
    for r in search_results:
        docs.append(r["snippet"])
        sources.append({"title": r["title"], "url": r.get("link", "N/A"), "snippet": r["snippet"]})
            
    publish_event({"stage": "internet_search", "status": "completed"})
    return {
        "summary": " ".join(docs),
        "sources": sources
    }
