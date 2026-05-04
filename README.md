# 🚀 Multi-Source Content Scraper & Trust Scoring System

## 📌 Overview
An end-to-end data pipeline that scrapes structured content from Blogs, YouTube, and PubMed, assigning a credibility score using a custom Trust Algorithm[cite: 1].

---

## 🛠️ Trust Score Algorithm (Task 2)
The system calculates reliability based on:
- **Domain Authority:** Government and academic domains (.gov, .edu, PubMed) receive higher weights[cite: 1].
- **Recency:** Significant penalties applied to content older than 5 years[cite: 1].
- **Author Credibility:** Penalizes anonymous or missing author metadata[cite: 1].
- **Medical Validation:** Specifically checks for medical disclaimers on health-related content[cite: 1].

---

## 📂 Project Structure
- `scraper/`: Specialized scripts for Blog, YT, and PubMed[cite: 1].
- `scoring/`: The Trust Score engine logic[cite: 1].
- `utils/`: Text chunking and dynamic topic tagging[cite: 1].
- `output/`: Final structured `scraped_data.json`[cite: 1].

---

## 🚦 How to Run
1. Install dependencies: `pip install -r requirements.txt`
2. Execute: `python main.py`
3. View results in `output/scraped_data.json`