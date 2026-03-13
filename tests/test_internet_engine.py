import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from tools.internet.search_engine import search_internet
from tools.internet.web_scraper import scrape_page
from tools.internet.research_agent import research_topic
from core.brain import VintroBrain

def test_internet_engine():
    print("--- Testing Search Engine ---")
    results = search_internet("latest AI news")
    print(f"Found {len(results)} results.")
    for r in results[:2]:
        print(f"Title: {r['title']}")
        print(f"Link: {r['link']}\n")

    if results:
        print("--- Testing Web Scraper ---")
        content = scrape_page(results[0]["link"])
        print(f"Scraped content length: {len(content)} characters.")
        print(f"Preview: {content[:200]}...\n")

    print("--- Testing Research Agent ---")
    docs = research_topic("latest AI news")
    print(f"Gathered {len(docs)} research documents.\n")

    print("--- Testing VintroBrain with Internet Research ---")
    brain = VintroBrain()
    response = brain.process_query("What is the latest AI news today?")
    print(f"\nResponse: {response[:500]}...")

if __name__ == "__main__":
    test_internet_engine()
