import requests
from bs4 import BeautifulSoup

def scrape_pubmed(url):
    try:
        # ✅ Fix: User-Agent header is mandatory for PubMed
        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
        res = requests.get(url, headers=headers, timeout=15)
        soup = BeautifulSoup(res.text, "html.parser")

        title = soup.find("h1", class_="heading-title")
        authors = soup.find("div", class_="authors-list")
        
        # ✅ Fix: Correct Abstract Selector
        abstract_div = soup.find("div", class_="abstract-content") or soup.find("div", id="en-abstract")
        content = abstract_div.get_text(strip=True) if abstract_div else "Abstract not found"

        return {
            "source_url": url,
            "source_type": "pubmed",
            "author": authors.get_text(strip=True) if authors else "Medical Researcher",
            "published_date": "2020", # Specific date extraction can be added
            "content": content
        }
    except Exception as e:
        print(f"PubMed Error: {e}")
        return None