from tools.internet.search_engine import search_internet

class AutonomousResearcher:
    """
    Agent capable of autonomous deep-web research on specific topics.
    """
    def research(self, topic):
        print(f"[AutonomousResearcher] Performing deep research on: {topic}")
        results = search_internet(topic)
        collected = []
        for r in results[:5]:
            # Store title and snippet for reasoning context
            collected.append({
                "title": r["title"],
                "url": r.get("link", "N/A"),
                "snippet": r["snippet"]
            })
        
        # Return formatted summary for context
        summary = "\n".join([f"{item['title']} - {item['snippet']}" for item in collected])
        return {
            "summary": summary,
            "sources": collected
        }
