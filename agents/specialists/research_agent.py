from tools.internet.research_agent import research_topic

class ResearchAgent:
    """
    Specialized agent for collecting information using internet research.
    """
    def run(self, query):
        print(f"[ResearchAgent] Searching for: {query}")
        docs = research_topic(query)
        return docs
