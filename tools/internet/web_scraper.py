import requests
from bs4 import BeautifulSoup

def scrape_page(url):
    """
    Extracts and returns plain text from a given URL.
    """
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        html = response.text
        soup = BeautifulSoup(html, "html.parser")
        
        # Remove script and style elements
        for script in soup(["script", "style"]):
            script.decompose()
            
        paragraphs = soup.find_all("p")
        text = " ".join([p.text for p in paragraphs])
        
        return text[:3000] # Limit content size
    except Exception as e:
        print(f"Scraping error for {url}: {e}")
        return ""
