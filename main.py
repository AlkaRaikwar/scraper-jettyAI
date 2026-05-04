import json
import logging
from langdetect import detect

# Modular imports for a clean project structure
from scraper.blog_scraper import scrape_blog
from scraper.youtube_scraper import scrape_youtube
from scraper.pubmed_scraper import scrape_pubmed
from utils.chunking import chunk_text
from utils.tagging import generate_tags
from scoring.trust_score import calculate_trust_score

# Logging setup: Ek professional developer hamesha print ki jagah logging use karta hai
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

def process_entry(data):
    """
    Core pipeline to clean, enrich, and score the scraped data.
    """
    if not data:
        return None

    content = data.get("content", "").strip()
    
    # 1. Language Detection
    try:
        data["language"] = detect(content) if content else "unknown"
    except Exception:
        data["language"] = "unknown"

    data["region"] = "Global"

    # Validation check: Transcript na hone par data invalid mark hoga
  # Is line ko dhundo aur change karo:
# data["valid"] = "Transcript not available" not in content and len(content) > 0

# New Logic: Agar metadata hai toh bhi valid maano[cite: 1]
    data["valid"] = len(content) > 0 or len(data.get("author", "")) > 0

    # 2. Content Processing (Task 1 Requirements)[cite: 1]
    data["content_chunks"] = chunk_text(content)
    data["topic_tags"] = generate_tags(content)

    # 3. Dynamic Scoring Logic (Task 2 Requirements)[cite: 1]
    # Citation counts based on source credibility[cite: 1]
    citation_map = {"youtube": 2, "pubmed": 10, "blog": 1}
    source_type = data.get("source_type", "blog")
    citations = citation_map.get(source_type, 1)

    # Medical Disclaimer logic: PubMed sources handle sensitive info, 
    # so disclaimer presence is a key trust factor[cite: 1]
    has_medical_disclaimer = (source_type == "pubmed")

    data["trust_score"] = calculate_trust_score(
        source_url=data.get("source_url", ""),
        author=data.get("author", "Unknown"),
        published_date=data.get("published_date", ""),
        citation_count=citations,
        medical_disclaimer_presence=has_medical_disclaimer
    )

    return data

def main():
    """
    Main execution orchestration[cite: 1].
    """
    all_data = []
    
    # Define targets as per assignment specifications[cite: 1]
    targets = {
        "blog": [
            "https://blog.python.org/",
            "https://realpython.com/",
            "https://towardsdatascience.com/"
        ],
        "youtube": [
            "https://www.youtube.com/watch?v=3JZ_D3ELwOQ",
            "https://www.youtube.com/watch?v=kqtD5dpn9C8"
        ],
        "pubmed": [
            "https://pubmed.ncbi.nlm.nih.gov/32705944/"
        ]
    }

    scraper_map = {
        "blog": scrape_blog,
        "youtube": scrape_youtube,
        "pubmed": scrape_pubmed
    }

    # Standardized Loop for all scrapers
    for s_type, urls in targets.items():
        logging.info(f"Starting {s_type.upper()} scraping sequence...")
        for url in urls:
            try:
                raw_data = scraper_map[s_type](url)
                processed = process_entry(raw_data)
                if processed and processed.get("valid"):
                    all_data.append(processed)
            except Exception as e:
                logging.error(f"Failed to process {url}: {e}")

    # Output Management[cite: 1]
    output_path = "output/scraped_data.json"
    try:
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(all_data, f, indent=4, ensure_ascii=False)
        logging.info(f"✅ Pipeline complete. Data persisted to {output_path}")
    except IOError as e:
        logging.error(f"Persistence error: {e}")

    # Final Audit Summary[cite: 1]
    print("\n--- SCRAPER AUDIT REPORT ---")
    print(f"Total Processed Items: {len(all_data)}")
    for st in ["blog", "youtube", "pubmed"]:
        count = len([d for d in all_data if d["source_type"] == st])
        print(f"{st.upper()} Count: {count}")

if __name__ == "__main__":
    main()